"""Step 2: Create the vendor summary, clean metrics and export dashboard CSVs."""
from contextlib import closing
from datetime import date, timedelta
import json
import logging
import time
from pathlib import Path
import sqlite3

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATABASE = ROOT / "data" / "inventory.db"
OUTPUT = ROOT / "data" / "processed"

# End date is exclusive. Change these only if analysing a different period.
START = "2024-01-01"
END = "2025-01-01"


def safe_divide(a, b):
    """Return a missing value when a positive denominator is unavailable."""
    return a.div(b.where(b > 0))


def create_vendor_summary(conn, sales_available, params):
    # Both transactional sources are aggregated BEFORE the join.
    # With no sales file, use an empty sales result, then remove all sales fields.
    sales_query = """
        SELECT VendorNo AS VendorNumber, Brand, MIN(VendorName) AS VendorName,
               MIN(Description) AS Description, COUNT(*) AS SalesLines,
               SUM(SalesQuantity) AS TotalSalesQuantity,
               SUM(SalesDollars) AS TotalSalesDollars, SUM(ExciseTax) AS TotalExciseTax
        FROM sales WHERE SalesDate >= :start AND SalesDate < :end
        GROUP BY VendorNo, Brand
    """ if sales_available else """
        SELECT VendorNumber, Brand, VendorName, Description, NULL AS SalesLines,
               NULL AS TotalSalesQuantity, NULL AS TotalSalesDollars, NULL AS TotalExciseTax
        FROM purchases WHERE 0
    """
    query = f"""
    WITH PurchaseSummary AS (
        SELECT VendorNumber, Brand, MIN(VendorName) AS VendorName,
               MIN(Description) AS Description,
               SUM(Quantity) AS TotalPurchaseQuantity, SUM(Dollars) AS TotalPurchaseDollars
        FROM purchases WHERE ReceivingDate >= :start AND ReceivingDate < :end
        GROUP BY VendorNumber, Brand
    ),
    SalesSummary AS ({sales_query}),
    OpeningInventory AS (
        SELECT m.VendorNumber, i.Brand, SUM(i.onHand) AS OpeningUnits
        FROM begin_inventory i JOIN purchase_prices m ON i.Brand = m.Brand
        WHERE i.startDate = :start GROUP BY m.VendorNumber, i.Brand
    ),
    ClosingInventory AS (
        SELECT m.VendorNumber, i.Brand, SUM(i.onHand) AS ClosingUnits
        FROM end_inventory i JOIN purchase_prices m ON i.Brand = m.Brand
        WHERE i.endDate = :closing_date GROUP BY m.VendorNumber, i.Brand
    ),
    ProductKeys AS (
        SELECT VendorNumber, Brand FROM PurchaseSummary
        UNION SELECT VendorNumber, Brand FROM SalesSummary
        UNION SELECT VendorNumber, Brand FROM OpeningInventory
        UNION SELECT VendorNumber, Brand FROM ClosingInventory
    )
    SELECT k.VendorNumber, k.Brand,
        COALESCE(m.VendorName, p.VendorName, s.VendorName) AS VendorName,
        COALESCE(m.Description, p.Description, s.Description) AS Description,
        m.PurchasePrice AS PurchasePrice, m.Price AS ActualPrice, m.Volume,
        COALESCE(p.TotalPurchaseQuantity, 0) AS TotalPurchaseQuantity,
        COALESCE(p.TotalPurchaseDollars, 0) AS TotalPurchaseDollars,
        COALESCE(s.SalesLines, 0) AS SalesLines,
        COALESCE(s.TotalSalesQuantity, 0) AS TotalSalesQuantity,
        COALESCE(s.TotalSalesDollars, 0) AS TotalSalesDollars,
        s.TotalExciseTax,
        o.OpeningUnits, c.ClosingUnits
    FROM ProductKeys k
    LEFT JOIN PurchaseSummary p USING (VendorNumber, Brand)
    LEFT JOIN SalesSummary s USING (VendorNumber, Brand)
    LEFT JOIN purchase_prices m USING (VendorNumber, Brand)
    LEFT JOIN OpeningInventory o USING (VendorNumber, Brand)
    LEFT JOIN ClosingInventory c USING (VendorNumber, Brand)
    ORDER BY TotalPurchaseDollars DESC, k.VendorNumber, k.Brand
    """
    return pd.read_sql_query(query, conn, params=params)


def clean_data(df, sales_available, sales_spans_period):
    df["VendorName"] = df["VendorName"].str.strip()
    df["Description"] = df["Description"].str.strip()
    df["Volume"] = pd.to_numeric(df["Volume"], errors="coerce")
    df["AveragePurchasePrice"] = safe_divide(df["TotalPurchaseDollars"], df["TotalPurchaseQuantity"])
    cost = df["PurchasePrice"].where(df["PurchasePrice"] > 0)
    df["EstimatedOpeningInventoryValue"] = df["OpeningUnits"] * cost
    df["EstimatedClosingInventoryValue"] = df["ClosingUnits"] * cost
    if not sales_available:
        return df.drop(columns=["SalesLines", "TotalSalesQuantity", "TotalSalesDollars", "TotalExciseTax"])

    df["AverageSalesPrice"] = safe_divide(df["TotalSalesDollars"], df["TotalSalesQuantity"])
    # Reference-cost estimate of COGS, not the period's total purchase cash spend.
    df["EstimatedCOGS"] = df["TotalSalesQuantity"] * cost
    df.loc[df["SalesLines"] == 0, "EstimatedCOGS"] = 0.0
    df["MissingSalesCost"] = (df["SalesLines"] > 0) & cost.isna()
    df["EstimatedGrossProfit"] = df["TotalSalesDollars"] - df["EstimatedCOGS"]
    df["EstimatedProfitMargin"] = 100 * safe_divide(df["EstimatedGrossProfit"], df["TotalSalesDollars"])
    df["AverageInventoryUnits"] = (df["OpeningUnits"] + df["ClosingUnits"]) / 2
    # If sales dates don't reach both snapshot boundaries, leave turnover unavailable.
    df["EstimatedUnitTurnover"] = (
        safe_divide(df["TotalSalesQuantity"], df["AverageInventoryUnits"])
        if sales_spans_period else np.nan
    )
    return df


def build_summary(database=DATABASE, output=OUTPUT):
    database, output = Path(database), Path(output)
    if not database.exists():
        raise FileNotFoundError("Run scripts/ingestion_db.py first.")
    output.mkdir(parents=True, exist_ok=True)
    # Make it impossible to accidentally use old sales outputs after a partial run.
    for name in ["vendor_sales_summary.csv", "vendor_purchase_inventory_summary.csv",
                 "vendor_invoice_summary.csv", "supplier_operations.csv", "analysis_info.json", "abc_inventory.csv"]:
        (output / name).unlink(missing_ok=True)
    params = {"start": START, "end": END, "closing_date": (date.fromisoformat(END) - timedelta(days=1)).isoformat()}
    with closing(sqlite3.connect(database)) as conn:
        # Ensure reference and invoice keys are unique before joining.
        for table, keys in [("purchase_prices","Brand"), ("vendor_invoice","VendorNumber, PONumber"),
                            ("begin_inventory","InventoryId"), ("end_inventory","InventoryId")]:
            dupe = conn.execute(f"SELECT COUNT(*) FROM (SELECT {keys} FROM {table} GROUP BY {keys} HAVING COUNT(*)>1)").fetchone()[0]
            if dupe:
                raise ValueError(f"Duplicate key groups in {table}: {dupe}. Inspect in exploration notebook.")
        tables = {t[0] for t in conn.execute("SELECT name FROM sqlite_master WHERE type='table'")}
        sales_available = "sales" in tables and conn.execute(
            "SELECT COUNT(*) FROM sales WHERE SalesDate >= ? AND SalesDate < ?", (START, END)).fetchone()[0] > 0
        purchase_range = conn.execute("SELECT MIN(ReceivingDate), MAX(ReceivingDate) FROM purchases").fetchone()
        sales_range = conn.execute("SELECT MIN(SalesDate), MAX(SalesDate) FROM sales").fetchone() if "sales" in tables else (None, None)
        sales_spans_period = bool(sales_available and sales_range[0] <= START and sales_range[1] >= params["closing_date"])
        df = clean_data(create_vendor_summary(conn, sales_available, params), sales_available, sales_spans_period)
        if df.duplicated(["VendorNumber","Brand"]).any():
            raise ValueError("Unexpected vendor-product duplication.")
        df["PeriodStart"], df["PeriodEndExclusive"] = START, END
        filename = "vendor_sales_summary.csv" if sales_available else "vendor_purchase_inventory_summary.csv"
        df.to_csv(output / filename, index=False)
        df.to_sql("vendor_sales_summary" if sales_available else "vendor_purchase_inventory_summary",
                  conn, if_exists="replace", index=False)
        # Remove stale SQL counterpart from the same database.
        conn.execute("DROP TABLE IF EXISTS " + ("vendor_purchase_inventory_summary" if sales_available else "vendor_sales_summary"))

        # FreightSummary stays at vendor grain. It is never repeated for each brand.
        invoice = pd.read_sql_query("""
            WITH FreightSummary AS (
                SELECT VendorNumber, MIN(VendorName) AS VendorName, COUNT(*) AS InvoiceOrders,
                       SUM(Dollars) AS InvoiceDollars, SUM(Freight) AS FreightCost
                FROM vendor_invoice WHERE PODate >= :start AND PODate < :end
                GROUP BY VendorNumber
            ) SELECT * FROM FreightSummary ORDER BY InvoiceDollars DESC
        """,conn,params=params)
        invoice["FreightPercent"] = 100 * safe_divide(invoice["FreightCost"], invoice["InvoiceDollars"])
        invoice.to_csv(output / "vendor_invoice_summary.csv", index=False)

        # Supplier lead time: consider only purchase orders that agree with invoice totals.
        operations = pd.read_sql_query("""
            WITH PurchaseOrders AS (
                SELECT VendorNumber, PONumber, MIN(PODate) AS OrderDate,
                       MAX(ReceivingDate) AS LastReceipt, SUM(Quantity) AS Units, SUM(Dollars) AS Spend
                FROM purchases GROUP BY VendorNumber, PONumber
            )
            SELECT p.VendorNumber, MIN(i.VendorName) AS VendorName,
                   COUNT(*) AS ReconciledOrders,
                   AVG(julianday(p.LastReceipt) - julianday(p.OrderDate)) AS MeanReceiptLeadDays
            FROM PurchaseOrders p JOIN vendor_invoice i USING (VendorNumber, PONumber)
            WHERE p.Units = i.Quantity AND ABS(p.Spend - i.Dollars) < 0.011
              AND p.LastReceipt >= p.OrderDate AND p.LastReceipt >= :start AND p.LastReceipt < :end
            GROUP BY p.VendorNumber
        """,conn,params=params)
        operations.to_csv(output / "supplier_operations.csv", index=False)
        info = {"period_start": START, "period_end_exclusive": END,
                "observed_purchase_date_range": purchase_range, "observed_sales_date_range": sales_range,
                "sales_available": bool(sales_available), "sales_reaches_period_boundaries": sales_spans_period,
                "purchase_completeness_certified": False, "summary_file": filename, "summary_rows": len(df),
                "notes": "Purchase totals are observed, not certified complete. COGS uses reference purchase prices; amounts exclude unallocated freight and separate tax adjustments. Invoice period is by PODate, purchases by ReceivingDate."}
        (output / "analysis_info.json").write_text(json.dumps(info, indent=2), encoding="utf-8")
        conn.commit()
    print(json.dumps(info, indent=2))
    print("Saved:", output / filename)
    if not sales_available:
        print("Sales missing/empty in selected period: generated procurement and inventory summary only.")
    return df


if __name__ == "__main__":
    logs = ROOT / "logs"
    logs.mkdir(exist_ok=True)
    logging.basicConfig(
        filename=logs / "get_vendor_summary.log",
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(message)s"
    )
    start = time.time()
    logging.info("Creating vendor summary for %s to %s (exclusive)", START, END)
    try:
        summary = build_summary()
        logging.info("Summary complete: %s rows, %.2f seconds", len(summary), time.time() - start)
    except Exception:
        logging.exception("Summary generation failed")
        raise

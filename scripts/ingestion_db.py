"""Step 1: Load the six CSV files into inventory.db using pandas and SQLite."""
import argparse
from contextlib import closing
import logging
from pathlib import Path
import sqlite3
import time

import pandas as pd

# Paths are relative to the project, so the script works on different computers.
ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "raw"
DATABASE = ROOT / "data" / "inventory.db"
LOGS = ROOT / "logs"
TABLES = ["begin_inventory", "end_inventory", "purchase_prices",
          "purchases", "sales", "vendor_invoice"]

# Keep the original CSV column names so the SQL is familiar.
REQUIRED = {
    "begin_inventory": ["InventoryId", "Store", "Brand", "onHand", "Price", "startDate"],
    "end_inventory": ["InventoryId", "Store", "Brand", "onHand", "Price", "endDate"],
    "purchase_prices": ["Brand", "VendorNumber", "VendorName", "Description", "Price", "PurchasePrice", "Volume"],
    "purchases": ["InventoryId", "Brand", "VendorNumber", "VendorName", "Description", "PONumber",
                  "PODate", "ReceivingDate", "InvoiceDate", "PayDate", "PurchasePrice", "Quantity", "Dollars"],
    "sales": ["InventoryId", "Brand", "VendorNo", "VendorName", "Description", "SalesDate",
              "SalesQuantity", "SalesDollars", "SalesPrice", "ExciseTax"],
    "vendor_invoice": ["VendorNumber", "VendorName", "PONumber", "PODate", "InvoiceDate", "PayDate",
                       "Quantity", "Dollars", "Freight"],
}
DATE_COLS = ["startDate", "endDate", "PODate", "ReceivingDate", "InvoiceDate", "PayDate", "SalesDate"]
INT_COLS = ["Store", "Brand", "VendorNumber", "VendorNo", "PONumber", "Classification",
            "onHand", "Quantity", "SalesQuantity"]
NUM_COLS = ["Price", "PurchasePrice", "Dollars", "SalesDollars", "SalesPrice", "ExciseTax", "Freight"]
NON_NULL = {
    "begin_inventory": ["InventoryId", "Brand", "onHand", "startDate"],
    "end_inventory": ["InventoryId", "Brand", "onHand", "endDate"],
    "purchase_prices": ["Brand", "VendorNumber"],
    "purchases": ["VendorNumber", "Brand", "PONumber", "PODate", "ReceivingDate", "Quantity", "Dollars"],
    "sales": ["VendorNo", "Brand", "SalesDate", "SalesQuantity", "SalesDollars"],
    "vendor_invoice": ["VendorNumber", "PONumber", "PODate", "Quantity", "Dollars", "Freight"],
}


def clean_dates(series, table, column):
    """Accept ISO dates and UK/European day/month/year dates, never guess silently."""
    raw = series.astype("string").str.strip().replace("", pd.NA)
    iso = pd.to_datetime(raw, format="%Y-%m-%d", errors="coerce")
    day_first = pd.to_datetime(raw, format="%d/%m/%Y", errors="coerce")
    # Accept ISO timestamps such as 2024-01-01 00:00:00 as well.
    timestamps = pd.to_datetime(raw.where(raw.str.match(r"^\d{4}-\d{2}-\d{2}[ T]", na=False)),
                                format="ISO8601", errors="coerce")
    dates = iso.fillna(day_first).fillna(timestamps)
    bad = raw.notna() & dates.isna()
    if bad.any():
        raise ValueError(f"{table}.{column}: invalid dates {raw[bad].head(5).tolist()}")
    return dates.dt.strftime("%Y-%m-%d")


def clean_chunk(df, table):
    """Normalize column types; leave unknown catalog prices/volumes as missing."""
    df.columns = df.columns.str.strip()
    missing = set(REQUIRED[table]) - set(df.columns)
    if missing:
        raise ValueError(f"{table}.csv: missing columns {sorted(missing)}")
    for col in df.columns:
        if col in DATE_COLS:
            df[col] = clean_dates(df[col], table, col)
        elif col in INT_COLS:
            df[col] = pd.to_numeric(df[col], errors="raise").astype("Int64")
        elif col in NUM_COLS:
            df[col] = pd.to_numeric(df[col], errors="raise")
        elif col == "Volume":
            df[col] = pd.to_numeric(df[col], errors="coerce")
        else:
            df[col] = df[col].astype("string").str.strip().replace("", pd.NA)
    bad = df[NON_NULL[table]].isna().sum()
    if (bad > 0).any():
        raise ValueError(f"{table}: missing required values {bad[bad > 0].to_dict()}")
    return df


def ingest_data(allow_missing_sales=False, raw_dir=DATA, database=DATABASE):
    start = time.time()
    raw_dir, database = Path(raw_dir), Path(database)
    required = [t for t in TABLES if t != "sales" or not allow_missing_sales]
    missing = [t + ".csv" for t in required if not (raw_dir / (t + ".csv")).exists()]
    if missing:
        raise FileNotFoundError(f"Place these files in {raw_dir}: {missing}")

    # Rebuild in a temporary database, so a failed import does not damage a successful previous one.
    database.parent.mkdir(parents=True, exist_ok=True)
    temp = database.with_suffix(".building.db")
    temp.unlink(missing_ok=True)
    try:
        with closing(sqlite3.connect(temp)) as conn:
            for table in TABLES:
                file = raw_dir / (table + ".csv")
                if not file.exists():
                    logging.warning("Sales unavailable: sales metrics will be skipped.")
                    continue
                count = 0
                # Process 100,000 rows at a time to handle the large sales file.
                with pd.read_csv(file, chunksize=100_000, dtype=str) as chunks:
                    for chunk in chunks:
                        clean_chunk(chunk, table).to_sql(table, conn, if_exists="append", index=False)
                        count += len(chunk)
                if count == 0:
                    raise ValueError(f"{file.name} contains no records.")
                logging.info("%s: %s rows loaded", table, f"{count:,}")
            # Index common join keys for faster analysis of large transaction tables.
            conn.execute("CREATE INDEX ix_purchases ON purchases(VendorNumber, Brand)")
            conn.execute("CREATE INDEX ix_purchase_po ON purchases(VendorNumber, PONumber)")
            conn.execute("CREATE INDEX ix_catalog ON purchase_prices(Brand)")
            conn.execute("CREATE INDEX ix_invoice ON vendor_invoice(VendorNumber, PONumber)")
            if (raw_dir / "sales.csv").exists():
                conn.execute("CREATE INDEX ix_sales ON sales(VendorNo, Brand)")
            conn.commit()
        temp.replace(database)
    finally:
        temp.unlink(missing_ok=True)

    logging.info("Ingestion complete in %.2f minutes. Database: %s",
                 (time.time() - start) / 60, database)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--allow-missing-sales", action="store_true")
    args = parser.parse_args()
    LOGS.mkdir(exist_ok=True)
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s",
                        handlers=[logging.FileHandler(LOGS / "ingestion_db.log"), logging.StreamHandler()])
    ingest_data(args.allow_missing_sales)

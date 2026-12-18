# Vendor Performance Analysis — simplified edition

A beginner-friendly portfolio project retaining the original business questions and approach: CSV ingestion, SQL CTEs, database exploration, vendor/product analysis, charts and statistical testing.

## Structure

```
data/raw/           Original six CSV files
data/processed/     Generated analytical CSVs and period information
scripts/
    ingestion_db.py
    get_vendor_summary.py
notebooks/
    01_Data_Exploration.ipynb
    02_Vendor_Performance_Analysis.ipynb
dashboard/
    Power_BI_Guide.md
reports/
    Business_Report.md
logs/
README.md
requirements.txt
.gitignore
LICENSE
```

## Run on Windows (Command Prompt)

Extract this ZIP into a NEW folder so your original work is preserved. Open that folder in VS Code. Copy the original datasets to data/raw with these names: begin_inventory.csv, end_inventory.csv, purchase_prices.csv, purchases.csv, sales.csv and vendor_invoice.csv. The ZIP does not include raw files or the database because they are large.

From the project root in a CMD terminal:

```cmd
python -m venv .venv
.venv\Scripts\activate.bat
python -m pip install -r requirements.txt
python scripts\ingestion_db.py
```

In a PowerShell terminal activation instead is `.venv\Scripts\Activate.ps1`. If your system blocks activation, use `.venv\Scripts\python.exe` directly in place of `python`. Verify with `where python` in CMD.

If you want to run with only the five supplied CSVs, change the ingestion command to:

```cmd
python scripts\ingestion_db.py --allow-missing-sales
```

The script accepts ISO dates and DD/MM/YYYY dates. It creates data/inventory.db and logs/ingestion.log. A failed import leaves any previous successful database intact.

Open the first notebook using VS Code's Jupyter extension (select the project's .venv interpreter), or run:

```cmd
python -m jupyterlab
```

Run 01_Data_Exploration.ipynb from top to bottom. Then run the summary script in the project terminal (if a notebook is using the DB, let the query complete first):

```cmd
python scripts\get_vendor_summary.py
```

It creates data/processed/vendor_sales_summary.csv if there are sales rows in the selected period, otherwise vendor_purchase_inventory_summary.csv. Separate vendor_invoice_summary.csv and supplier_operations.csv prevent freight duplication. analysis_info.json records date coverage and the correct output filename. Now run 02_Vendor_Performance_Analysis.ipynb from top to bottom.

To rebuild the project after changing any raw data, rerun ingestion followed by summary generation, then rerun notebooks. Use the dashboard guide to create the actual Power BI file.

## What is corrected

- Purchase dates can be ISO or DD/MM/YYYY.
- Source CSV columns retain their original names; chunked import for large sales data.
- Aggregate purchases and sales before joining; include sales-only and stock-only products.
- Keep vendor freight separate rather than duplicating it by SKU.
- Weighted selling price; estimated COGS = sold units × reference acquisition cost.
- Estimated unit turnover = sold units / average opening and closing on-hand units for matched snapshot dates and sales boundary coverage. Missing stock remains unknown.
- Retain negative/zero-sales records; safe division; aggregate vendor margin from revenue and profit, not average product percentages.
- Correct top-ten Pareto, ABC inventory value, reconciled receipt lead time and vendor-level Welch t-test.

The default reporting window is 2024-01-01 inclusive to 2025-01-01 exclusive (see START and END in get_vendor_summary.py). Observed purchase coverage need not be complete, even if it reaches a date boundary. The supplied purchase data stops in June. No purchase/sales ratio or annual purchase-based profit is inferred. Catalog-based COGS and stock value are estimates; freight and separate tax adjustments are not included. Vendor invoice summaries use PODate, purchase summaries use ReceivingDate.

## Verified starting results

See reports/Business_Report.md for the verified five-source data audit. The full sales CSV was not attached for testing. The file names match the original datasets; unrecognized or invalid required fields produce explicit errors instead of silently guessing. There is no completed Power BI file; the dashboard guide explains how to build it.

## Reproducibility and ownership

Software is provided under the existing MIT licence. Verify separate dataset distribution rights before uploading raw data. Generated files and local environments are ignored by Git. This is a simplified revised copy of the original project, not a change to the live GitHub repository.

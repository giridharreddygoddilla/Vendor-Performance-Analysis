# Vendor Performance Analysis

End-to-end retail vendor, procurement and inventory analytics using Python, SQL (SQLite), pandas and statistical analysis, with an interactive Power BI dashboard in development.

**Analysis period:** January–December 2024

## Project overview

This project transforms over **15.6 million retail source records** into a reusable vendor–product analytical dataset. It examines supplier contribution, estimated profitability, procurement concentration, inventory investment, demand patterns and supplier operations to support commercial and supply chain decisions.

| Key metric | Result |
| --- | ---: |
| Source records ingested | 15,646,659 |
| Vendor–brand combinations | 11,550 |
| Observed sales revenue | $452.06M |
| Units sold | 32,917,876 |
| Observed purchase expenditure | ~$321.90M |
| Estimated gross profit (known-cost rows only) | ~$138.27M |
| Known estimated closing inventory value | $55.43M |
| Average reconciled receipt lead time | 9.9 days |
| Vendor-invoice freight | $1.57M |

Results come from the successful local 2024 data run and saved notebook outputs. Estimated financial metrics use reference purchase costs, not audited accounting costs. Purchase completeness has not been independently certified.

## Business questions

- Which suppliers and products generate the most revenue, and how concentrated is procurement spending?
- Which products warrant pricing, promotion or assortment reviews?
- How does observed purchase volume relate to unit purchase cost?
- Which products account for most revenue and closing inventory investment?
- How do sales vary across months and quarters?
- Which suppliers warrant receipt lead-time or freight-cost reviews?
- Is there statistical evidence of a difference in estimated margins between high- and low-sales groups?

## Key findings and recommendations

| Finding | Business recommendation |
| --- | --- |
| The ten largest vendor-name groups by sales generate 64.99% of revenue; the ten largest by purchasing account for 65.33% of observed purchase spend. | Review supplier dependency and supply continuity. |
| 139 product-description groups meet the project's low-sales and high-margin screening criteria. | Validate demand and availability, then test targeted promotions. |
| Mean unit purchase cost is $41.42 in the small-volume group and $11.23 in the large-volume group (72.9% lower). | Compare matched products and contract terms before attributing the difference to quantity discounts. |
| Class A represents 13.69% of vendor–brand rows and 80.01% of positive revenue. | Prioritize the availability of high-contribution products. |
| Non-positive-revenue rows hold approximately $415K of known closing stock value. | Investigate non-selling stock without assuming obsolescence. |
| Q4 revenue is $131.06M, approximately 49.4% above Q1. | Review replenishment ahead of peak demand; use additional years to establish seasonal patterns. |
| 4,207 of 5,543 order candidates meet the receipt reconciliation rules (75.90%). | Investigate mismatches and monitor lead-time distributions. |
| Overall invoice freight is approximately 0.50% of invoice spend. | Compare normalized freight rates and shipment characteristics, rather than absolute freight alone. |

**Statistical result:** A Welch t-test of profitable high- and low-sales vendor–brand rows detects a small margin difference (p ≈ 0.00000119). A complementary test at the distinct-vendor level using revenue-weighted margins does not detect a statistically significant difference (p ≈ 0.569). The evidence does not establish that lower-sales suppliers are inherently more profitable.

See the [full business report](reports/Business_Report.md) for detailed findings, definitions, limitations and the prioritized management action plan.

## Technology stack

- **Data ingestion and transformation:** Python, pandas, NumPy
- **Database and querying:** SQL, SQLite
- **Exploratory analysis:** JupyterLab, Matplotlib, Seaborn
- **Statistical analysis:** SciPy, confidence intervals, Welch's t-test
- **Reporting:** Markdown; Power BI dashboard in development
- **Version control:** Git and GitHub

## Data and analytical model

The project uses six CSV datasets. The record counts below are from the successful local ingestion, not CSV files distributed through this repository.

| Dataset | Records | Purpose |
| --- | ---: | --- |
| `begin_inventory.csv` | 206,529 | Opening inventory snapshot by store and product |
| `end_inventory.csv` | 224,489 | Closing inventory snapshot by store and product |
| `purchase_prices.csv` | 12,261 | Product reference and purchase pricing |
| `purchases.csv` | 2,372,474 | Purchase receipts, quantities and spend |
| `sales.csv` | 12,825,363 | Sales transactions, quantities and revenue |
| `vendor_invoice.csv` | 5,543 | Vendor purchase orders, invoice amounts and freight |
| **Total** | **15,646,659** | |

### Data availability

The original CSVs, generated CSVs, SQLite database and runtime logs are intentionally excluded from Git because of their size and redistribution considerations. The notebooks contain saved results, so the analysis can be reviewed without downloading the original data.

To reproduce the full analysis, obtain the original six datasets and place them in `data/raw/` using the exact filenames above. The full sales file is required for sales, demand and profitability analysis. The published [analysis metadata](data/processed/analysis_info.json) records the reporting period, observed date ranges and summary coverage.

### Pipeline

```mermaid
flowchart TD
    A["Six retail CSV datasets"] --> B["Python: chunked ingestion and validation"]
    B --> C["SQLite: six indexed source tables"]
    C --> D["SQL: pre-aggregation and safe joins"]
    D --> E["Vendor–brand sales and inventory summary"]
    D --> F["Vendor-level invoice and receipt summaries"]
    E --> G["Jupyter: EDA and statistical testing"]
    F --> G
    G --> H["Business report and recommendations"]
    E --> I["Power BI dashboard (in development)"]
    F --> I
```

Purchases and sales are aggregated to the vendor–brand level before joining. Reference prices connect by validated keys, and opening and closing inventory snapshots provide stock measures. Invoice freight and receipt metrics stay at vendor grain to avoid duplicating supplier-level amounts across products.

| Generated output | Grain / purpose |
| --- | --- |
| `vendor_sales_summary.csv` | One row per vendor–brand combination; observed sales and purchases, reference-cost profit and inventory metrics |
| `vendor_invoice_summary.csv` | One row per vendor; invoice spend, invoice counts and freight |
| `supplier_operations.csv` | One row per vendor; reconciled order counts and mean receipt lead time |
| `analysis_info.json` | Reporting period, observed boundaries, sales availability and limitations |

## Project structure

The structure below shows the complete local workflow, including ignored generated files and the planned dashboard deliverables.

```text
Vendor-Performance-Analysis/
├── data/
│   ├── raw/                           # Six original CSVs (local only)
│   ├── processed/
│   │   ├── vendor_sales_summary.csv    # Generated locally
│   │   ├── vendor_invoice_summary.csv
│   │   ├── supplier_operations.csv
│   │   └── analysis_info.json
│   └── inventory.db                   # Generated locally
├── notebooks/
│   ├── 01_Data_Exploration.ipynb
│   └── 02_Vendor_Performance_Analysis.ipynb
├── scripts/
│   ├── ingestion_db.py
│   └── get_vendor_summary.py
├── dashboard/                         # Planned Power BI deliverables
│   ├── Vendor_Performance_Dashboard.pbix
│   └── Dashboard_Preview.png
├── reports/
│   └── Business_Report.md
├── logs/
│   ├── ingestion_db.log               # Generated locally
│   └── get_vendor_summary.log
├── .gitignore
├── requirements.txt
├── README.md
└── LICENSE
```

## Reproduce the analysis

### 1. Clone the repository

```cmd
git clone https://github.com/giridharreddygoddilla/Vendor-Performance-Analysis.git
cd Vendor-Performance-Analysis
```

### 2. Set up the Python environment (Windows Command Prompt)

```cmd
python -m venv .venv
.venv\Scripts\activate.bat
python -m pip install -r requirements.txt
```

For PowerShell, activate with `.venv\Scripts\Activate.ps1`. On macOS/Linux, use `source .venv/bin/activate` after creating the environment.

### 3. Prepare the input data

Create `data/raw/` if it does not exist, then copy the six original CSVs into it. Keep the original filenames and column names. Ensure sufficient free disk space for the database and temporary ingestion database, and close applications that have locked the SQLite file.

### 4. Build the database and analytical summaries

```cmd
python scripts\ingestion_db.py
python scripts\get_vendor_summary.py
```

Ingestion processes large CSVs in chunks, validates required columns and data types, and creates indexes for common join keys. A temporary database protects an existing database from an unsuccessful import. A successful ingestion replaces the database; summary generation replaces previous generated summaries.

With the same full input data, the expected sales summary has 11,550 rows. Confirm the observed dates and sales availability in `data/processed/analysis_info.json`. If the inputs change, the results and row counts may differ.

### 5. Run the notebooks

```cmd
python -m jupyterlab
```

Select the project environment and run:

1. [01_Data_Exploration.ipynb](notebooks/01_Data_Exploration.ipynb) — inspect the tables, relationships, summary distributions, cleaning and data quality.
2. [02_Vendor_Performance_Analysis.ipynb](notebooks/02_Vendor_Performance_Analysis.ipynb) — evaluate vendor/product performance, concentration, purchase volume, profitability, inventory, statistical tests, and the four operational business cases.

Run the notebooks from top to bottom. They open the SQLite database read-only and do not replace the production summary.

## Power BI dashboard

**Status: in development.** The Python/SQL pipeline, statistical analysis and business report are complete for the observed 2024 data. The Power BI deliverable will be added after it has been built and validated in Desktop.

Planned report visuals include sales and known-cost profit KPIs, supplier rankings, purchasing concentration, ABC revenue classification, inventory investment, receipt lead time and freight rates.

The dashboard will use the three generated summary CSVs, linked through a unique vendor-ID dimension. Monthly demand and ABC visuals require the corresponding computed notebook outputs or equivalent calculations; the annual summary alone does not contain monthly sales detail.

## Metric definitions and limitations

- **Profit:** estimated gross profit uses observed sales revenue less reference purchase cost multiplied by sold units. It excludes unallocated freight and separate tax adjustments. Sales-active rows with unknown costs (48 vendor–brand rows in the recorded run) are flagged rather than assigned zero costs.
- **Margin:** the reported mean row margin is 31.76% (unweighted across defined vendor–brand margins); it is not a revenue-weighted portfolio margin.
- **Inventory turnover:** estimated units sold divided by average opening and closing units where snapshots and sales coverage permit. Unknown stock is not treated as zero.
- **Freight:** invoice freight is summarized at vendor grain. Invoice totals use purchase-order dates, while purchase expenditure uses receipt dates.
- **Lead time:** time from order date to last recorded receipt for reconciled orders. Promised delivery dates are unavailable, so it is not an on-time-delivery measure.
- **Purchase volume:** groups represent period-level vendor–brand purchase quantities, not individual order sizes; product mix can explain differences in average cost.
- **ABC:** classes are based on cumulative positive revenue, with non-positive revenue kept separate.
- **Coverage and inference:** purchase and sales reach the 2024 date boundaries, but complete transaction coverage is not independently certified. One year of demand cannot establish recurring seasonality, and observed associations do not prove causation.

## License and data rights

Code is provided under the [MIT License](LICENSE). The underlying datasets are subject to their own source terms and are not redistributed here; obtain them from an authorized source.


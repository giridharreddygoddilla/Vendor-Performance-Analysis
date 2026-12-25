<div align="center">

#  Vendor Performance Analysis

### End-to-End Retail & Supply Chain Analytics

*Transforming 15.6M+ retail records into actionable insights on supplier performance, profitability, procurement, inventory management and operational efficiency.*

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![SQL](https://img.shields.io/badge/SQL-SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![Power BI](https://img.shields.io/badge/Power%20BI-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)
![DAX](https://img.shields.io/badge/DAX-0A66C2?style=for-the-badge)
![Period](https://img.shields.io/badge/Period-2024-black?style=for-the-badge)

</div>

## Procurement brief

**Start the supplier review with high-revenue brands that have few substitutes.** The ten largest vendor-name groups account for 64.99% of sales. The ten largest purchasing groups account for 65.33% of spend. Compare the two lists before deciding which agreements to renegotiate.

| Decision | Evidence | Next check |
|---|---|---|
| Prioritise inventory monitoring | 13.69% of vendor–brand rows account for about 80% of positive revenue. | Check stockouts, lead times and alternative suppliers for these rows. |
| Review seasonal capacity | Q4 revenue reached $131.06M, 49.4% above Q1. | Compare order volumes and product mix before increasing commitments. |
| Test bulk discounts | High-volume groups had 72.9% lower mean unit costs. | Compare identical products and include storage costs before ordering more. |

The analysis groups suppliers by name. Confirm legal entities and product equivalence before using these figures in negotiations. [Read the business report](reports/Business_Report.md).


## 1. Project Overview

An end-to-end data analytics project examining retail vendor performance, product profitability, procurement expenditure, inventory investment and supplier operations for **January–December 2024**.

The project transforms **15,646,659 source records** across six datasets into an analytical summary of **11,550 vendor–brand combinations**, leveraging Python, SQL, exploratory data analysis, statistical hypothesis testing and Power BI to support commercial and supply chain decisions.

## 2. Dashboard Preview

![Vendor Performance Dashboard](images/Vendor%20performance%20analytics%20dashboard.png)

The interactive Power BI report provides a consolidated view of sales performance, estimated profitability, supplier concentration, purchase costs, ABC classification, inventory investment and supplier operations.

Vendor and product slicers support interactive analysis across the relevant business metrics.

*The preview illustrates the dashboard layout and reported 2024 results.*

[Explore the Power BI Report](dashboard/Vendor%20Performance%20Analysis.pbix)

## 3. Business Objectives

- Identify leading suppliers and evaluate revenue and procurement concentration.
- Identify products requiring pricing, promotion or assortment reviews.
- Examine the relationship between purchase volume and unit cost.
- Prioritize inventory using ABC classification and demand patterns.
- Evaluate supplier receipt lead times and freight efficiency.
- Test statistical differences in profit margins between high-sales and low-sales groups.

## 4. Key Findings & Insights

### Headline Metrics

| Total Sales | Purchase Spend | Est. Gross Profit | Known Closing Stock | Freight Cost |
|:---:|:---:|:---:|:---:|:---:|
| **$452.06M** | **$321.90M** | **$138.27M** | **$55.43M** | **$1.57M** |

| Source Records | Vendor–Brand Combinations | Units Sold | Reconciled Orders | Avg. Receipt Lead Time |
|:---:|:---:|:---:|:---:|:---:|
| **15.65M** | **11,550** | **32.92M** | **4,207** | **9.9 days** |

### Business Insights

| Analysis | Key Finding |
|---|---|
| Supplier performance | Diageo North America leads sales with **$68.74M** in revenue. |
| Revenue concentration | Top 10 vendor-name groups contribute **64.99%** of sales revenue. |
| Procurement concentration | Top 10 purchasing groups account for **65.33%** of purchase expenditure. |
| Promotion opportunities | **139 product-description groups** meet low-sales and high-margin screening criteria. |
| Purchase volume | Large-volume groups have **72.9% lower mean unit costs** than small-volume groups. |
| ABC classification | **13.69%** of vendor–brand rows contribute approximately **80%** of positive revenue. |
| Inventory risk | Approximately **$415K** in known closing stock is associated with non-selling products. |
| Demand analysis | Q4 revenue reaches **$131.06M**, approximately **49.4% above Q1**. |
| Supplier operations | **75.90%** of observed order candidates meet reconciliation criteria. |
| Freight efficiency | Freight expenditure represents approximately **0.50%** of invoice spend. |

### Statistical Hypothesis Testing

Welch's independent two-sample t-test was used to compare estimated profit margins between high-sales and low-sales groups.

| Analysis Level | P-value | Result at 5% Significance |
|---|---:|---|
| Profitable vendor–brand rows | 0.00000119 | Reject null hypothesis |
| Distinct vendor IDs | 0.5685 | Fail to reject null hypothesis |

The analysis identifies a small margin difference at vendor–brand level, but insufficient evidence of a significant difference at supplier level.

These findings do not establish that lower-sales suppliers are inherently more profitable.

## 5. Business Recommendations

- **Supplier strategy:** Review dependency on major suppliers and assess supply continuity.
- **Pricing optimization:** Investigate high-margin, low-sales products for targeted promotions.
- **Procurement efficiency:** Compare matched-product costs and supplier terms before pursuing bulk purchasing opportunities.
- **Inventory management:** Prioritize Class A product availability and investigate non-selling inventory.
- **Demand planning:** Review replenishment requirements ahead of observed high-demand periods.
- **Supplier operations:** Improve order reconciliation and monitor receipt lead-time distributions.
- **Freight management:** Evaluate normalized freight rates rather than absolute expenditure alone.

*Recommendations represent opportunities for further investigation, not demonstrated savings or causal effects.*

 [Read the Complete Business Report](reports/Business_Report.md)

## 6.  Power BI Data Model

![Power BI Data Model](images/medel_view.png)

The report uses a vendor-centred dimensional model consisting of:

| Table | Purpose |
|---|---|
| Vendors | Shared vendor dimension |
| VendorSummary | Vendor–brand sales, purchases, profitability and inventory metrics |
| VendorInvoices | Vendor-level invoice expenditure and freight |
| SupplierOperations | Reconciled order counts and receipt lead-time statistics |
| ConcentrationGroups | Disconnected table for dynamic Top 10 versus Others analysis |

Single-direction, one-to-many relationships preserve the appropriate analytical grain and prevent duplication of supplier-level costs across product records.

DAX measures support dynamic KPI calculations, supplier rankings, revenue contribution and conditional formatting.

## 7. Tools & Technical Skills

| Technology | Application |
|---|---|
| Python, pandas & NumPy | Data ingestion, cleaning and feature engineering |
| SQL & SQLite | Database storage, CTEs, joins and aggregation |
| JupyterLab | Reproducible exploratory and business analysis |
| Matplotlib & Seaborn | Statistical and exploratory visualizations |
| SciPy | Confidence intervals and hypothesis testing |
| Power Query | Data import and transformation |
| Power BI & DAX | Interactive dashboards, measures and data modelling |
| Git & GitHub | Version control and project documentation |

### Project Workflow

```mermaid
flowchart TD
    A[Six Raw CSV Datasets] --> B[Python Data Ingestion]
    B --> C[SQLite Database]
    C --> D[SQL Aggregation and Transformation]
    D --> E[Exploratory Data Analysis]
    E --> F[Statistical and Business Analysis]
    F --> G[Business Report]
    F --> H[Dashboard-Ready Data]
    D --> H
    H --> I[Interactive Power BI Dashboard]
```

## 8. Dataset Overview

| Dataset | Records |
|---|---:|
| Beginning Inventory | 206,529 |
| Ending Inventory | 224,489 |
| Purchase Prices | 12,261 |
| Purchases | 2,372,474 |
| Sales | 12,825,363 |
| Vendor Invoices | 5,543 |
| **Total** | **15,646,659** |

Original datasets, generated CSVs and SQLite database files are excluded from GitHub due to file size and redistribution considerations.

Executed notebooks retain analytical outputs for independent review.

## 9. Repository Structure

```text
Vendor-Performance-Analysis/
├── data/
│   ├── raw/
│   ├── processed/
│   └── inventory.db
├── notebooks/
│   ├── 01_Data_Exploration.ipynb
│   └── 02_Vendor_Performance_Analysis.ipynb
├── scripts/
│   ├── ingestion_db.py
│   └── get_vendor_summary.py
├── dashboard/
│   └── Vendor_Performance_Dashboard.pbix
├── images/
│   ├── Dashboard_Preview.png
│   └── Model_View.png
├── reports/
│   └── Business_Report.md
├── logs/
├── .gitignore
├── requirements.txt
├── README.md
└── LICENSE
```

*The structure includes locally generated files and directories intentionally excluded from Git.*

## 10. How to Run / Explore

### Step 1 — Clone the repository

```cmd
git clone https://github.com/giridharreddygoddilla/Vendor-Performance-Analysis.git
cd Vendor-Performance-Analysis
```

### Step 2 — Set up the environment

```cmd
python -m venv .venv
.venv\Scripts\activate.bat
python -m pip install -r requirements.txt
```

### Step 3 — Prepare the data and execute the pipeline

Place the six original CSV datasets inside `data/raw/`.

```cmd
python scripts\ingestion_db.py
python scripts\get_vendor_summary.py
python -m jupyterlab
```

### Step 4 — Execute the notebooks

1. [01 — Data Exploration](notebooks/01_Data_Exploration.ipynb)
2. [02 — Vendor Performance Analysis](notebooks/02_Vendor_Performance_Analysis.ipynb)

Notebook 02 exports dashboard-ready product and supplier operations summaries.

### Step 5 — Explore the Power BI report

Open `dashboard/Vendor_Performance_Dashboard.pbix` in Power BI Desktop.

For a full data refresh, reconnect the report to the following locally generated files:

- `data/processed/dashboard_product_summary.csv`
- `data/processed/vendor_invoice_summary.csv`
- `data/processed/dashboard_supplier_operations.csv`

Refresh the report and explore the available vendor and product slicers.

## 11. Limitations & Assumptions

- Estimated gross profit and inventory valuations use reference purchase costs rather than audited accounting costs.
- Complete transaction coverage has not been independently certified.
- Purchase-volume groups represent annual vendor–brand quantities, not individual purchase-order sizes.
- Receipt lead time covers reconciled orders and is not an on-time delivery KPI.
- Freight costs are aggregated at supplier level rather than allocated to individual products.
- One year of observed demand does not establish recurring seasonality.
- Statistical relationships do not establish causation.

## 12. License

This project is licensed under the [MIT License](LICENSE).

Original datasets remain subject to their respective source terms and redistribution permissions.
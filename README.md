<div align="center">

# 📊 Vendor Performance Analysis

### End-to-End Retail & Supply Chain Analytics

*Transforming 15.6M+ retail records into actionable insights on supplier performance, profitability, procurement and inventory management.*

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![SQL](https://img.shields.io/badge/SQL-SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![Power BI](https://img.shields.io/badge/Power%20BI-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)
![DAX](https://img.shields.io/badge/DAX-0A66C2?style=for-the-badge)
![Period](https://img.shields.io/badge/Period-2024-black?style=for-the-badge)

</div>

## 1. 📌 Project Overview

An end-to-end data analytics project evaluating retail vendor performance, product profitability, purchasing expenditure, inventory investment and supplier operations for **January–December 2024**.

The project integrates six datasets containing **15,646,659 records** into a structured analytical summary of **11,550 vendor–brand combinations**, using Python, SQL, statistical analysis and Power BI to support commercial and supply chain decisions.

## 2. 🖼️ Dashboard Design Preview

![Vendor Performance Dashboard](dashboard/Dashboard_Preview.webp)

The Power BI report provides an interactive view of financial KPIs, supplier rankings, revenue concentration, ABC classification, purchase costs, inventory priorities and supplier operations through vendor and product slicers.

*The image above is the dashboard design reference.*

## 3. 🎯 Business Objectives

- Identify leading suppliers and assess revenue and procurement concentration.
- Evaluate product profitability and potential promotion opportunities.
- Examine the relationship between purchase volume and unit cost.
- Identify inventory investment and non-selling stock.
- Analyse monthly and quarterly demand patterns.
- Assess supplier receipt lead times and freight efficiency.
- Test statistical differences between high-sales and low-sales groups.

## 4. 📊 Key Findings

### Headline Metrics

| Total Sales | Purchase Spend | Est. Gross Profit | Known Closing Stock | Freight Cost |
|:---:|:---:|:---:|:---:|:---:|
| **$452.06M** | **$321.90M** | **$138.27M** | **$55.43M** | **$1.57M** |

### Business Insights

| Analysis | Key Finding |
|---|---|
| Supplier performance | Diageo North America leads sales with **$68.74M** in revenue. |
| Sales concentration | Top 10 vendor-name groups generate **64.99%** of revenue. |
| Procurement concentration | Top 10 purchasing groups account for **65.33%** of purchase expenditure. |
| Pricing opportunities | **139 product-description groups** meet low-sales and high-margin screening criteria. |
| Purchase volume | Large-volume groups have **72.9% lower average unit costs** than small-volume groups. |
| ABC classification | **13.69%** of vendor–brand rows contribute approximately **80%** of positive revenue. |
| Inventory risk | Approximately **$415K** in known closing stock is associated with non-selling products. |
| Demand analysis | Q4 revenue reaches **$131.06M**, approximately **49.4% above Q1**. |
| Supplier operations | **4,207 reconciled orders**, averaging **9.9 days** in receipt lead time. |
| Freight efficiency | Freight expenditure represents approximately **0.50%** of invoice spend. |

### Statistical Analysis

Welch's t-test identifies a small estimated margin difference between profitable high-sales and low-sales vendor–brand rows (**p = 0.00000119**).

However, a complementary supplier-level test finds insufficient evidence of a significant difference (**p = 0.5685**). These results do not establish that lower-sales suppliers are inherently more profitable.

## 5. 💡 Business Recommendations

- **Supplier strategy:** Review dependency on major suppliers and evaluate supply continuity.
- **Pricing optimization:** Investigate high-margin, low-sales products for targeted promotions.
- **Procurement:** Compare matched-product costs and supplier terms before pursuing bulk purchasing opportunities.
- **Inventory management:** Prioritize Class A availability and investigate non-selling stock.
- **Demand planning:** Align replenishment reviews with observed high-demand periods.
- **Operational efficiency:** Improve purchase-order reconciliation and monitor normalized freight costs.

[Explore the detailed Business Report](reports/Business_Report.md)

## 6. 🔗 Power BI Data Model

![Power BI Data Model](dashboard/Model_View.webp)

The report uses a vendor-centred dimensional model with:

- **Vendors:** Shared vendor dimension and filtering.
- **VendorSummary:** Vendor–brand sales, purchases, profitability and inventory metrics.
- **VendorInvoices:** Supplier-level invoice expenditure and freight.
- **SupplierOperations:** Reconciled orders and receipt lead-time metrics.
- **ConcentrationGroups:** Disconnected table supporting dynamic Top 10 and Others calculations.

Single-direction, one-to-many relationships preserve the appropriate analytical grain and avoid duplicating supplier-level costs across product records.

## 7. 🛠️ Tools & Methodology

| Technology | Application |
|---|---|
| Python, pandas & NumPy | Data ingestion, transformation and feature engineering |
| SQL & SQLite | Database storage, CTEs, joins and aggregation |
| Matplotlib & Seaborn | Exploratory analysis and visualization |
| SciPy | Confidence intervals and hypothesis testing |
| Power BI & DAX | Interactive reporting, KPI measures and dynamic comparisons |
| Git & GitHub | Version control and documentation |

### Analytical Workflow

```mermaid
flowchart LR
    A[Raw CSV Data] --> B[Python Ingestion]
    B --> C[SQLite Database]
    C --> D[SQL Aggregation]
    D --> E[EDA and Statistical Analysis]
    E --> F[Business Insights]
    D --> G[Power BI Dashboard]
    E --> G
```

## 8. 📂 Dataset Overview

| Dataset | Records |
|---|---:|
| Beginning Inventory | 206,529 |
| Ending Inventory | 224,489 |
| Purchase Prices | 12,261 |
| Purchases | 2,372,474 |
| Sales | 12,825,363 |
| Vendor Invoices | 5,543 |
| **Total** | **15,646,659** |

Original datasets and generated database files are excluded from GitHub due to file size and redistribution considerations. Executed notebooks retain analytical outputs for review.

## 9. 📁 Repository Structure

```text
Vendor-Performance-Analysis/
├── data/
│   ├── raw/                         # Original datasets
│   └── processed/                   # Generated summaries
├── notebooks/
│   ├── 01_Data_Exploration.ipynb
│   └── 02_Vendor_Performance_Analysis.ipynb
├── scripts/
│   ├── ingestion_db.py
│   └── get_vendor_summary.py
├── dashboard/
│   ├── Vendor_Performance_Dashboard.pbix
│   ├── Dashboard_Preview.webp
│   └── Model_View.webp
├── reports/
│   └── Business_Report.md
├── logs/
├── .gitignore
├── requirements.txt
├── README.md
└── LICENSE
```

## 10. 🚀 How to Run

Clone the repository and configure the Python environment:

```cmd
git clone https://github.com/giridharreddygoddilla/Vendor-Performance-Analysis.git
cd Vendor-Performance-Analysis

python -m venv .venv
.venv\Scripts\activate.bat
python -m pip install -r requirements.txt
```

Place the six original datasets in `data/raw/`, then run:

```cmd
python scripts\ingestion_db.py
python scripts\get_vendor_summary.py
python -m jupyterlab
```

Execute the notebooks in order:

1. [Data Exploration](notebooks/01_Data_Exploration.ipynb)
2. [Vendor Performance Analysis](notebooks/02_Vendor_Performance_Analysis.ipynb)

Open the dashboard `.pbix` file in Power BI Desktop to explore the report.

For a full refresh, reconnect the generated CSV summaries and include the ABC classification and detailed supplier operations fields calculated in Notebook 02.

## 11. ⚠️ Limitations

- Estimated gross profit and inventory valuations use reference purchase costs, not audited accounting costs.
- Purchase completeness has not been independently certified.
- Purchase-volume groups represent vendor–brand totals, not individual purchase-order sizes.
- Receipt lead time covers reconciled orders and does not measure on-time delivery.
- Freight costs are measured at supplier level, not product level.
- One year of demand data does not establish recurring seasonality.
- Statistical associations do not establish causation.

## 12. 📄 License

Licensed under the [MIT License](LICENSE). Original datasets are subject to separate data-source and redistribution permissions.
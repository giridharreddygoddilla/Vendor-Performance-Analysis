# Vendor Performance & Supply Chain Analytics

**Business report | 1 January – 31 December 2024**

## 1. Executive summary

The project evaluates vendor and product profitability, purchasing concentration, inventory investment, demand patterns, receipt lead time and freight efficiency using an integrated retail dataset. The purpose is to support purchasing, pricing, assortment and replenishment decisions with reproducible evidence.

The data pipeline loaded **15,646,659 source records** and built an analytical summary of **11,550 vendor–brand combinations**. Monthly sales reconcile to the summary with a reported difference of **$0.00**.

The analysis identifies concentrated procurement spend, a small group of products responsible for most revenue, substantial stock investment and meaningful within-year demand variation. The main opportunities are targeted product reviews, stronger receipt-order reconciliation, inventory prioritization and supplier cost monitoring.

## 2. Data scope and key performance indicators

| Source table | Records |
|---|---:|
| Beginning inventory | 206,529 |
| Ending inventory | 224,489 |
| Purchase prices | 12,261 |
| Purchases | 2,372,474 |
| Sales | 12,825,363 |
| Vendor invoices | 5,543 |
| **Total source records** | **15,646,659** |

| KPI | 2024 result |
|---|---:|
| Observed sales revenue | **$452,062,952.02** |
| Sales units | 32,917,876 |
| Observed purchase expenditure | ~$321.90M |
| Estimated gross profit, known-cost rows only | ~$138.27M |
| Mean vendor–brand estimated margin (unweighted) | 31.76% |
| Vendor-name groups | 131 |
| Top 10 vendor share of observed purchase spend | 65.33% |
| Estimated closing inventory value, known valuations | $55,429,569.00 |
| Reconciled receipt orders | 4,207 / 5,543 (75.90%) |
| Mean reconciled receipt lead time | 9.9 days |
| Observed vendor-invoice freight | $1,572,681.05 (approximately 0.50% of invoice spend) |

*Sources and methods:* revenue and units are summed from the saved monthly output; closing stock value is the sum of the saved ABC class valuations. Purchase expenditure and known-row estimated gross profit are rounded estimates derived from the displayed summary means and row counts. The gross profit measure excludes 48 vendor–brand rows with unknown cost. The 31.76% is the unweighted mean of 11,224 defined row margins, **not** the portfolio revenue-weighted margin. Purchase and invoice cohorts use different date fields and must not be directly equated.

## 3. Vendor and product performance

### Supplier concentration

| Supplier | Observed revenue | Observed purchase spend | Purchase share |
|---|---:|---:|---:|
| DIAGEO NORTH AMERICA INC | $68.74M | $50.96M | 15.83% |
| MARTIGNETTI COMPANIES | $41.05M | $27.86M | 8.66% |
| PERNOD RICARD USA | $32.28M | $24.12M | 7.49% |
| JIM BEAM BRANDS COMPANY | $31.91M | $24.20M | 7.52% |
| BACARDI USA INC | $25.01M | $17.62M | 5.48% |

The ten highest-revenue vendor-name groups generate **$293.78M (64.99%)** of observed sales. The ten largest purchase-spend groups account for **65.33%** of observed purchases. Diageo alone contributes approximately 15.21% of sales and 15.83% of purchases.

**Business action:** review supply continuity of major suppliers, contract conditions and commercially viable alternatives. High concentration is a dependency signal rather than evidence of supplier underperformance.

### Leading product descriptions

| Product description | Observed revenue |
|---|---:|
| Jack Daniels No 7 Black | $7.96M |
| Tito's Handmade Vodka | $7.40M |
| Grey Goose Vodka | $7.21M |
| Capt Morgan Spiced Rum | $6.36M |
| Absolut 80 Proof | $6.24M |

The ten highest-revenue product-description groups represent approximately **$57.17M (12.65%)** of total sales. Description-based groups may combine different brands, pack sizes or supplier rows; they should not be interpreted as unique stock-keeping units.

**Business action:** validate product-level availability and profitability using the brand identifier and pack size before making assortment decisions.

## 4. Pricing, profitability and purchase volume

- **Promotion candidates:** 139 product-description groups from the positive-profit selling subset meet the low-sales threshold ($234.195 or less in observed revenue) and high-margin threshold (at least 37.744% mean row margin). These are screening criteria based on the bottom 15% of product-group revenue and top 15% of mean margin.
- **Potential loss-making items:** 106 vendor–brand rows have negative estimated gross profit. Review actual costs, selling prices and discount records before deciding on pricing changes.
- **Correlation:** observed purchase quantity and sales quantity are strongly associated within the profitable subset (Pearson r = 0.999). Purchase price has weak linear associations with revenue (−0.014) and estimated gross profit (−0.018). Neither result establishes causation or inventory efficiency.

| Purchase-volume group | Eligible rows | Mean unit purchase cost | Median unit purchase cost |
|---|---:|---:|---:|
| Small | 3,457 | $41.42 | $12.74 |
| Medium | 3,457 | $17.83 | $11.03 |
| Large | 3,453 | $11.23 | $8.55 |

Mean unit cost is **72.9% lower** for the large-volume group than for the small-volume group. These are purchase-volume terciles of profitable vendor–brand rows with positive purchases, not individual purchase-order sizes. The median difference is smaller, indicating the importance of price outliers and product mix.

**Business action:** investigate matched-product prices and supplier terms to determine whether quantity discounts actually exist. Assess inventory holding requirements alongside unit-cost changes. Review promotion candidates for demand and stock availability before conducting controlled tests.

## 5. Inventory and ABC classification

Known closing valuations total **$55.43M** across 9,652 of 11,550 vendor–brand rows (83.57% valuation coverage). The largest estimated closing stock values by vendor-name group are Diageo ($7.21M), Martignetti ($5.83M) and Jim Beam ($3.80M). This is estimated stock investment, not necessarily obsolete or unsellable inventory.

Estimated unit turnover is defined for 6,953 rows (60.20%); the median is 3.81 annual unit turns. The remaining 4,597 rows have unknown turnover, which must not be treated as zero. Low-turnover results flag individual product rows for review rather than proving that a whole supplier is slow-moving.

### Revenue-based ABC inventory classification

| ABC class | Vendor–brand rows | Row share | Positive revenue share | Known closing stock value |
|---|---:|---:|---:|---:|
| A | 1,581 | 13.69% | 80.01% | $35,525,870.94 |
| B | 2,112 | 18.29% | 15.00% | $11,148,402.64 |
| C | 7,579 | 65.62% | 5.00% | $8,340,159.69 |
| N — non-positive revenue | 278 | 2.41% | 0.00% | $415,135.73 |
| **Total** | **11,550** | **100%** | **100%** | **$55,429,569.00** |

Percentages may not sum exactly due to rounding. ABC classes use cumulative positive revenue, not physical stock value. The class-N records report no observed sales revenue; 262 of 278 have known closing-stock valuations.

**Business action:** prioritize availability checks for class A, manage class B through routine replenishment, and review class C/N by item-level demand, cost and stock availability. The $415,135.73 known closing valuation for class N warrants an investigation of non-selling inventory, not an assumption of permanent loss.

## 6. Monthly and quarterly demand

| Quarter | Revenue | Units sold |
|---|---:|---:|
| Q1 | $87,719,047.09 | 6,539,877 |
| Q2 | $106,055,646.61 | 7,772,865 |
| Q3 | $127,230,171.71 | 9,171,957 |
| Q4 | $131,058,086.61 | 9,433,177 |
| **2024** | **$452,062,952.02** | **32,917,876** |

Q4 generated approximately 49.41% more revenue than Q1. The second half of 2024 contributes 57.14% of the year's observed revenue.

- **Peak month:** December, $52,312,248.02, up 23.63% from November.
- **Lowest revenue month:** February, $28,876,607.23.
- All twelve months have observed sales. December revenue is 81.16% higher than February's.

**Business action:** review product-level availability and supplier lead times ahead of high-demand periods. Use additional years and relevant calendar events before forecasting a recurring seasonal pattern. A single year does not establish seasonality.

## 7. Supplier receipt lead time and freight efficiency

### Receipt lead time

The analysis reconciles **4,207 of 5,543 observed order candidates (75.90%)** against invoice quantities and amounts. Reconciled orders average 9.9 days from order date to the last recorded receipt.

| Supplier | Reconciled orders | Mean lead time | 90th percentile |
|---|---:|---:|---:|
| ULTRA BEVERAGE COMPANY LLP | 42 / 55 | 11.67 days | 14 days |
| BACARDI USA INC | 43 / 55 | 11.47 days | 14 days |
| M S WALKER INC | 43 / 55 | 11.42 days | 14 days |

The remaining 1,336 candidates do not meet the reconciliation/validity rules. This does not establish that they were undelivered or invoice-only.

**Business action:** investigate order discrepancies, review the upper tail of receipt times and adjust purchasing schedules where supported. Promised receipt dates are unavailable, so these are lead-time indicators, not on-time-delivery compliance measures.

### Freight efficiency

The invoice-date cohort records **$1,572,681.05** in freight, approximately **0.50%** of invoice dollars. The notebook screens 117 of 126 invoice suppliers using a minimum of five invoices, positive denominators and nonnegative freight.

The highest screened normalized freight rate is 0.535% for Highland Wine Merchants LLC (seven invoices), followed by Russian Standard Vodka (0.520%) and Park Street Imports LLC (0.519%). These rates are close to the portfolio rate, so the data does not establish large freight inefficiencies.

**Business action:** compare normalized freight rates, per-unit costs, route and shipment characteristics. Base negotiations on documented freight terms, not absolute spend or small percentage differences alone.

## 8. Statistical hypothesis testing

**Question:** Are mean estimated profit margins different between the high-sales and low-sales groups?

| Comparison | High-sales group | Low-sales group | Welch t | Two-sided p-value |
|---|---|---|---:|---:|
| Profitable vendor–brand rows (upper/lower revenue quartiles) | n = 2,780; 31.86%; 95% CI 31.58–32.14% | n = 2,780; 32.76%; 95% CI 32.53–32.99% | −4.8629 | 0.00000118972 |
| Distinct vendor IDs (upper/lower revenue quartiles of eligible vendors) | n = 29; 31.73% | n = 29; 30.78% | 0.5743 | 0.568548 |

At the 5% significance level, the row-level comparison detects a difference of −0.90 percentage points (high minus low), under its assumptions. However, multiple brands can belong to the same vendor, and the comparison is restricted to positive-profit selling rows. The difference is small in practical magnitude.

The complementary supplier-level test uses revenue-weighted margins for positive-sales rows, excludes 11 vendor IDs with unknown sales cost, and compares one observation per supplier. It fails to reject equal mean margins (p = 0.569; observed difference +0.95 percentage points).

**Conclusion:** there is exploratory evidence of a row-level difference, but **insufficient evidence of a difference at the supplier level**. The results do not justify a claim that low-sales vendors are inherently more profitable, or that higher sales cause lower margins.

## 9. Prioritized management action plan

| Priority | Action | Success measure |
|---|---|---|
| High | Protect availability of the 1,581 class-A vendor–brand rows. | Availability and sales contribution |
| High | Review $415,135.73 in known closing stock valuation of non-selling rows and validate their current status. | Confirmed non-selling stock value and review completion |
| High | Reconcile the 1,336 receipt-order candidates outside the lead-time calculation. | Reconciled-order coverage and discrepancy resolution |
| High | Evaluate dependency on the ten vendors contributing 65.33% of observed purchase spend. | Concentration, alternative availability and service continuity |
| Medium | Screen the 139 potential promotion groups, then run small controlled tests. | Incremental revenue and estimated profit |
| Medium | Inspect unusually high normalized freight rates and match unit-cost comparisons by product. | Verified freight/unit-cost improvements |
| Medium | Confirm demand patterns with more history and align future purchase timing. | Inventory availability, receipt lead time and demand planning accuracy |

## 10. Data quality and limitations

- Purchase receipts and sales reach both reporting-period boundaries; transaction completeness is not independently certified.
- The summary contains 48 unknown sales-cost rows, 326 undefined margins, 278 rows with zero observed sales and 106 rows with negative estimated profit. Do not replace unknown costs with zero or remove valid losses from portfolio-wide reporting.
- Estimated gross profit and closing stock value use reference purchase costs; freight and separate tax adjustments are excluded. These are not audited accounting profit or net-profit figures. A revenue-weighted portfolio margin requires the revenue denominator for the same known-cost population and is not reported from the available outputs.
- Purchases, sales and vendor invoices are at different grains. Invoice freight is aggregated at vendor level; purchase receipts are filtered by receipt date and invoice summaries by purchase-order date.
- Product-description rankings and vendor-name rankings may merge different identifiers. ABC uses vendor–brand keys and supplier-level hypothesis testing uses vendor IDs.
- Conclusions are descriptive and exploratory. One year of data does not establish recurring seasonality, and associations do not identify causal price, volume or marketing effects.

## 11. Conclusion

The 2024 analysis provides a validated, reproducible foundation for purchasing, inventory and supplier decisions. It identifies a concentrated revenue and purchase portfolio: a relatively small set of products generates most revenue, while order-reconciliation gaps and inventory-valuation coverage remain important controls. Prioritize availability of high-contribution products, investigate non-selling stock, improve order reconciliation and test targeted pricing and procurement changes before scaling them.

**Evidence and reproducibility:** local ingestion and summary logs dated 18 December 2026; executed `notebooks/02_Vendor_Performance_Analysis.ipynb` (saved outputs: descriptive statistics, revenue rankings, Pareto, purchase-volume comparison, hypothesis tests and Cases A–D). Monthly sales totals and quarter totals are calculated from its saved monthly table. The saved notebook contains no execution-error outputs; its monthly analysis records a non-blocking NumPy/pandas deprecation warning. No partial-data or tutorial figures are represented as full-period findings.

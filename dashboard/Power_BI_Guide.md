# Build your Power BI dashboard

This is a guide, not a completed .pbix file. You will create it yourself in Power BI Desktop.

1. Get Data > Text/CSV. Import vendor_sales_summary.csv after running the full sales pipeline. If sales is missing, import vendor_purchase_inventory_summary.csv instead. Also import vendor_invoice_summary.csv and supplier_operations.csv.
2. Create a DimVendor table with unique VendorNumber and cleaned VendorName; relate it one-to-many with each fact using VendorNumber. Do not directly join invoice freight to brand-level rows.
3. Add the following measures (use the actual imported table names):

```DAX
Total Sales = SUM(vendor_sales_summary[TotalSalesDollars])
Observed Purchases = SUM(vendor_sales_summary[TotalPurchaseDollars])
Estimated Gross Profit =
IF(
    COUNTROWS(FILTER(vendor_sales_summary, vendor_sales_summary[MissingSalesCost] = TRUE())) = 0,
    SUM(vendor_sales_summary[EstimatedGrossProfit]),
    BLANK()
)
Estimated Margin = DIVIDE([Estimated Gross Profit], [Total Sales])
Freight Cost = SUM(vendor_invoice_summary[FreightCost])
Inventory Investment = SUM(vendor_sales_summary[EstimatedClosingInventoryValue])
```

If using the partial summary, rename the measure source to vendor_purchase_inventory_summary and omit the sales and profit measures. Set Estimated Margin to percentage formatting. Verify the period coverage banner and label estimated inventory/profit as estimates.

## Suggested pages
- Executive overview: observed sales if available, observed purchase spend, estimated inventory.
- Vendor performance: top vendor Pareto, revenue and estimated margins when available.
- Inventory: ABC value segmentation, closing value by supplier and estimated turnover when available.
- Logistics: vendor freight and reconciled receipt lead days.
- Data limitations: observed coverage and PO reconciliation.

Save the actual dashboard as Vendor_Performance_Dashboard.pbix.

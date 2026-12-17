import sqlite3
from numpy import info
import pandas as pd
import logging

from tensorboard import summary
from ingestion_db import ingest_db

logging.basicConfig(
    filename = 'logs/get_vendor_summary.log',
    level = logging.DEBUG,
    format = '%(asctime)s -%(levelname)s - %(message)s',
    filemode = 'a'
)

def create_vendor_summary(conn):
    """
    This function will merge different tables  to get the overall vendor summary and adding new coulmns to the resulting data 
    """

    vendor_sales_summary = pd.read_sql_query("""
        WITH FreightSummary AS (
            SELECT 
                VendorNumber,
                SUM(Freight) AS FreightCost
            FROM vendor_invoice
            GROUP BY VendorNumber
        ),

        PurchaseSummary AS (
            SELECT 
                p.VendorNumber,
                p.VendorName,
                p.Brand,
                p.PurchasePrice,
                p.Description,
                pp.Price AS ActualPrice,
                pp.Volume,
                SUM(p.Quantity) AS TotalPurchaseQuantity,
                SUM(p.Dollars) AS TotalPurchaseDollars
            FROM purchases p
            JOIN purchase_prices pp
                ON p.Brand = pp.Brand
            WHERE p.PurchasePrice > 0
            GROUP BY 
                p.VendorNumber,
                p.VendorName,
                p.Brand,
                p.Description,
                p.PurchasePrice,
                pp.Price,
                pp.Volume
        ),

        SalesSummary AS (
            SELECT
                s.VendorNo,
                s.Brand,
                SUM(s.SalesQuantity) AS TotalSalesQuantity,
                SUM(s.SalesDollars) AS TotalSalesDollars,
                SUM(s.SalesPrice) AS TotalSalesPrice,
                SUM(s.ExciseTax) AS TotalExciseTax
            FROM sales s
            GROUP BY s.VendorNo, s.Brand
        )

        SELECT
            ps.VendorNumber,
            ps.VendorName,
            ps.Brand,
            ps.Description,
            ps.PurchasePrice,
            ps.ActualPrice,
            ps.Volume,
            ps.TotalPurchaseQuantity,
            ps.TotalPurchaseDollars,
            ss.TotalSalesQuantity,
            ss.TotalSalesDollars,
            ss.TotalSalesPrice,
            ss.TotalExciseTax,
            fs.FreightCost
        FROM PurchaseSummary ps
        LEFT JOIN SalesSummary ss
            ON ps.VendorNumber = ss.VendorNo
            AND ps.Brand = ss.Brand
        LEFT JOIN FreightSummary fs
            ON ps.VendorNumber = fs.VendorNumber
        ORDER BY ps.TotalPurchaseDollars DESC
    """, conn)

return vendor_sales_summary


def clean_data(df):
    ''' this function will clean the data '''
    # changing data type to float
    df['Volume'] = df['Volume'].astype('float')

    # filling missing values with 0
    df.fillna(0, inplace = true)

    # removing spaces from categorical columns
    df['VendorName'] = df['VendorName'].str.strip()
    df['Description'] = df['Description'].str.strip()

    # Create new columns for better analysis
    vendor_sales_summary['GrossProfit'] = vendor_sales_summary['TotalSalesDollars'] - vendor_sales_summary['TotalPurchaseDollars']
    vendor_sales_summary['ProfitMargin'] = (vendor_sales_summary['GrossProfit'] / vendor_sales_summary['TotalSalesDollars']) * 100
    vendor_sales_summary['SalestoPurchaseRation'] = vendor_sales_summary['TotalSalesDollars']/vendor_sales_summary['TotalPurchaseDollars']
    vendor_sales_summary['StockTurnover'] = vendor_sales_summary['TotalSalesQuantity'] / vendor_sales_summary['TotalPurchaseQuantity']

    return df



if __name__ == '__main__':
    # creating database connection
    conn = sqllite3.connect('inventry.db')

    logging.info('Creating Vendor Summary Table....')
    summary_df = create_vendor_summary(conn)
    logging.info(summary_df.head())

    logging.info('Cleaing Data....')
    clean_df = clean_data(summary_df)
    logging.info(clean.info.head())

    logging.info('Ingesting Data....')
    ingest_db(clean_df, 'vendor_sales_summary', conn)
    logging.info('Completed')
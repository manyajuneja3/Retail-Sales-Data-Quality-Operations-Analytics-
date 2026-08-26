"""
src/data_cleaning.py
--------------------
Data Transformation & Cleaning module for Retail Sales Data Quality & Operations Analytics.
Performs non-destructive standardization, formatting, and calculated field enrichments.
"""

import pandas as pd
import numpy as np

def clean_and_enrich_dataset(df: pd.DataFrame) -> pd.DataFrame:
    """
    Standardizes categorical fields, formats date columns, and adds operational calculated metrics.
    """
    df = df.copy()

    # 1. Clean string column whitespace
    string_cols = df.select_dtypes(include=['object']).columns
    for col in string_cols:
        df[col] = df[col].astype(str).str.strip()

    # 2. Standardize Customer Full Name
    df['Customer_Full_Name'] = df['Customer Name'] + ' ' + df['Last Name']

    # 3. Parse Dates
    order_dt = pd.to_datetime(df['Order Date'], errors='coerce')
    ship_dt = pd.to_datetime(df['Ship Date'], errors='coerce')
    sales_dt = pd.to_datetime(df['Sales Date'], errors='coerce')

    df['Order_Date_Formatted'] = order_dt.dt.strftime('%Y-%m-%d')
    df['Ship_Date_Formatted'] = ship_dt.dt.strftime('%Y-%m-%d')
    df['Sales_Date_Formatted'] = sales_dt.dt.strftime('%Y-%m-%d')

    # 4. Operational Calculated Metrics
    df['Profit_Margin'] = (df['Profit'] / df['Sales']).round(4)
    df['Delivery_Days'] = (ship_dt - order_dt).dt.days
    df['Unit_Price'] = (df['Sales'] / df['Quantity']).round(2)
    df['Order_Year'] = order_dt.dt.year
    df['Order_Month'] = order_dt.dt.strftime('%Y-%m')

    return df

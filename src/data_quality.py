"""
src/data_quality.py
-------------------
Data Quality Engine for Retail Sales Data Quality & Operations Analytics.
Performs rule-based non-destructive validation and appends DQ quality flags.
"""

import pandas as pd
import numpy as np

def run_quality_checks(df: pd.DataFrame) -> pd.DataFrame:
    """
    Executes business data quality rules on the retail dataset.
    Appends non-destructive flags: DQ_Status, DQ_Issue_Count, DQ_Issue_Types.
    """
    df = df.copy()

    # Convert date strings to datetime for validation
    order_dt = pd.to_datetime(df['Order Date'], errors='coerce')
    ship_dt = pd.to_datetime(df['Ship Date'], errors='coerce')
    sales_dt = pd.to_datetime(df['Sales Date'], errors='coerce')

    # Initialize issue type tracker list for each row
    issue_list = [[] for _ in range(len(df))]

    # Rule 1: Year Column Mismatch with Order Date Year
    year_mismatch = (df['Year'] != order_dt.dt.year)
    for idx in np.where(year_mismatch)[0]:
        issue_list[idx].append("DQ_YEAR_MISMATCH")

    # Rule 2: Sales Date Sequence Anomaly (Sales Date < Order Date OR Sales Date > Ship Date)
    sales_timing = (sales_dt < order_dt) | (sales_dt > ship_dt)
    for idx in np.where(sales_timing)[0]:
        issue_list[idx].append("DQ_SALES_DATE_TIMING")

    # Rule 3: Ship Date Sequence Anomaly (Ship Date < Order Date)
    ship_timing = (ship_dt < order_dt)
    for idx in np.where(ship_timing)[0]:
        issue_list[idx].append("DQ_SHIP_DATE_TIMING")

    # Rule 4: Numeric Sanity Out-of-Bounds (Sales <= 0, Quantity <= 0, Discount < 0 or > 0.5, Profit > Sales)
    numeric_sanity = (
        (df['Sales'] <= 0) |
        (df['Quantity'] <= 0) |
        (df['Discount'] < 0.0) |
        (df['Discount'] > 0.50) |
        (df['Profit'] > df['Sales'])
    )
    for idx in np.where(numeric_sanity)[0]:
        issue_list[idx].append("DQ_NUMERIC_OUTOFBOUNDS")

    # Rule 5: Postal Code Validity Check (Indian PIN code range [100000, 999999])
    postal_invalid = (df['Postal Code'] < 100000) | (df['Postal Code'] > 999999)
    for idx in np.where(postal_invalid)[0]:
        issue_list[idx].append("DQ_POSTAL_CODE_INVALID")

    # Rule 6: Duplicate Order ID Check
    dup_orders = df.duplicated(subset=['Order ID'], keep=False)
    for idx in np.where(dup_orders)[0]:
        issue_list[idx].append("DQ_DUPLICATE_ORDER_ID")

    # Construct DQ metadata columns
    issue_counts = [len(issues) for issues in issue_list]
    issue_types_str = ["; ".join(issues) if issues else "NONE" for issues in issue_list]
    status = ["FLAGGED" if count > 0 else "PASS" for count in issue_counts]

    df['DQ_Status'] = status
    df['DQ_Issue_Count'] = issue_counts
    df['DQ_Issue_Types'] = issue_types_str

    return df

def generate_quality_summary(df_flagged: pd.DataFrame) -> pd.DataFrame:
    """
    Generates a high-level data quality summary report detailing rule pass rates and violation counts.
    """
    total_records = len(df_flagged)
    clean_records = (df_flagged['DQ_Status'] == 'PASS').sum()
    flagged_records = (df_flagged['DQ_Status'] == 'FLAGGED').sum()
    overall_pass_rate = round((clean_records / total_records) * 100, 2)

    # Count violations per rule
    all_issues = []
    for issues in df_flagged['DQ_Issue_Types']:
        if issues != 'NONE':
            all_issues.extend([i.strip() for i in issues.split(';')])

    issue_series = pd.Series(all_issues).value_counts()
    
    summary_data = [
        {"Metric / Rule": "Total Processed Records", "Value / Count": total_records, "Percentage": "100.0%"},
        {"Metric / Rule": "Clean Records (PASS)", "Value / Count": clean_records, "Percentage": f"{overall_pass_rate}%"},
        {"Metric / Rule": "Flagged Records (FLAGGED)", "Value / Count": flagged_records, "Percentage": f"{round(100 - overall_pass_rate, 2)}%"},
        {"Metric / Rule": "Rule: DQ_YEAR_MISMATCH", "Value / Count": issue_series.get("DQ_YEAR_MISMATCH", 0), "Percentage": f"{round((issue_series.get('DQ_YEAR_MISMATCH', 0)/total_records)*100, 2)}%"},
        {"Metric / Rule": "Rule: DQ_SALES_DATE_TIMING", "Value / Count": issue_series.get("DQ_SALES_DATE_TIMING", 0), "Percentage": f"{round((issue_series.get('DQ_SALES_DATE_TIMING', 0)/total_records)*100, 2)}%"},
        {"Metric / Rule": "Rule: DQ_SHIP_DATE_TIMING", "Value / Count": issue_series.get("DQ_SHIP_DATE_TIMING", 0), "Percentage": f"{round((issue_series.get('DQ_SHIP_DATE_TIMING', 0)/total_records)*100, 2)}%"},
        {"Metric / Rule": "Rule: DQ_NUMERIC_OUTOFBOUNDS", "Value / Count": issue_series.get("DQ_NUMERIC_OUTOFBOUNDS", 0), "Percentage": f"{round((issue_series.get('DQ_NUMERIC_OUTOFBOUNDS', 0)/total_records)*100, 2)}%"},
        {"Metric / Rule": "Rule: DQ_POSTAL_CODE_INVALID", "Value / Count": issue_series.get("DQ_POSTAL_CODE_INVALID", 0), "Percentage": f"{round((issue_series.get('DQ_POSTAL_CODE_INVALID', 0)/total_records)*100, 2)}%"},
        {"Metric / Rule": "Rule: DQ_DUPLICATE_ORDER_ID", "Value / Count": issue_series.get("DQ_DUPLICATE_ORDER_ID", 0), "Percentage": f"{round((issue_series.get('DQ_DUPLICATE_ORDER_ID', 0)/total_records)*100, 2)}%"},
    ]
    
    return pd.DataFrame(summary_data)

"""
src/pipeline.py
---------------
End-to-End Orchestrator Pipeline for Retail Sales Data Quality & Operations Analytics.
Loads raw dataset, cleans/enriches data, executes quality validation rules engine,
separates valid/exception records, and exports processed CSV datasets.
"""

import os
import pandas as pd
import numpy as np
from data_profiling import profile_dataset
from data_cleaning import clean_and_enrich_dataset
from data_quality import run_quality_checks, generate_quality_summary

def run_pipeline(raw_file_path: str, output_dir: str):
    """
    Executes the full data operations pipeline.
    """
    print("=" * 60)
    print("   RETAIL SALES DATA OPERATIONS PIPELINE STARTED")
    print("=" * 60)

    os.makedirs(output_dir, exist_ok=True)

    # Step 1: Profiling
    print("\n[Step 1/5] Profiling Raw Dataset...")
    profile_info = profile_dataset(raw_file_path)
    print(f" -> Raw Records Loaded: {profile_info['num_rows']:,}")
    print(f" -> Raw Columns: {profile_info['num_columns']}")

    raw_df = pd.read_csv(raw_file_path)

    # Step 2: Cleaning & Enrichment
    print("\n[Step 2/5] Standardizing & Enriching Data Fields...")
    enriched_df = clean_and_enrich_dataset(raw_df)

    # Step 3: Data Quality Validation Rules Engine
    print("\n[Step 3/5] Executing Data Quality Validation Engine...")
    processed_df = run_quality_checks(enriched_df)

    clean_count = (processed_df['DQ_Status'] == 'PASS').sum()
    flagged_count = (processed_df['DQ_Status'] == 'FLAGGED').sum()
    pass_rate = round((clean_count / len(processed_df)) * 100, 2)

    print(f" -> Clean Records (PASS): {clean_count:,} ({pass_rate}%)")
    print(f" -> Flagged Records (FLAGGED): {flagged_count:,} ({round(100 - pass_rate, 2)}%)")

    # Step 4: Exception Report & Summary Generation
    print("\n[Step 4/5] Separating Exception Records & Summaries...")
    exception_df = processed_df[processed_df['DQ_Status'] == 'FLAGGED'].copy()
    dq_summary_df = generate_quality_summary(processed_df)

    # Step 5: Monthly Aggregated Summary
    monthly_summary_df = processed_df.groupby('Order_Month').agg(
        Total_Sales=('Sales', 'sum'),
        Total_Profit=('Profit', 'sum'),
        Total_Orders=('Order ID', 'count'),
        Total_Quantity=('Quantity', 'sum'),
        Avg_Profit_Margin=('Profit_Margin', 'mean'),
        Clean_Orders=('DQ_Status', lambda x: (x == 'PASS').sum()),
        Flagged_Orders=('DQ_Status', lambda x: (x == 'FLAGGED').sum())
    ).reset_index()

    monthly_summary_df['Total_Sales'] = monthly_summary_df['Total_Sales'].round(2)
    monthly_summary_df['Total_Profit'] = monthly_summary_df['Total_Profit'].round(2)
    monthly_summary_df['Avg_Profit_Margin'] = (monthly_summary_df['Avg_Profit_Margin'] * 100).round(2)
    monthly_summary_df['DQ_Pass_Rate_%'] = (
        (monthly_summary_df['Clean_Orders'] / monthly_summary_df['Total_Orders']) * 100
    ).round(2)

    # Export Processed Datasets
    print("\n[Step 5/5] Exporting Processed Outputs...")
    cleaned_data_path = os.path.join(output_dir, "cleaned_data.csv")
    exception_report_path = os.path.join(output_dir, "exception_report.csv")
    dq_summary_path = os.path.join(output_dir, "data_quality_summary.csv")
    monthly_summary_path = os.path.join(output_dir, "monthly_summary.csv")

    processed_df.to_csv(cleaned_data_path, index=False)
    exception_df.to_csv(exception_report_path, index=False)
    dq_summary_df.to_csv(dq_summary_path, index=False)
    monthly_summary_df.to_csv(monthly_summary_path, index=False)

    print(f" -> Exported Master Processed Data: {cleaned_data_path}")
    print(f" -> Exported Exception Report: {exception_report_path}")
    print(f" -> Exported Data Quality Summary: {dq_summary_path}")
    print(f" -> Exported Monthly Summary: {monthly_summary_path}")

    print("\n" + "=" * 60)
    print("      PIPELINE EXECUTION COMPLETED SUCCESSFULLY!")
    print("=" * 60)

if __name__ == "__main__":
    raw_path = "data/raw/store_sales_data.csv"
    output_directory = "data/processed"
    run_pipeline(raw_path, output_directory)

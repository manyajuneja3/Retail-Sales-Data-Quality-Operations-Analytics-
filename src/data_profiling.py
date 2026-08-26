"""
src/data_profiling.py
---------------------
Data Profiling module for Retail Sales Data Quality & Operations Analytics.
Performs raw dataset inspection, statistical profiling, and structural checks.
"""

import pandas as pd
import numpy as np

def profile_dataset(file_path: str) -> dict:
    """
    Profiles the raw dataset and returns summary stats and structural metrics.
    """
    df = pd.read_csv(file_path)
    
    profile_results = {
        "num_rows": len(df),
        "num_columns": len(df.columns),
        "columns": list(df.columns),
        "data_types": {col: str(dtype) for col, dtype in df.dtypes.items()},
        "missing_values": df.isnull().sum().to_dict(),
        "duplicate_rows": int(df.duplicated().sum()),
        "numeric_summary": df.describe().to_dict(),
        "categorical_cardinality": {
            col: int(df[col].nunique()) for col in df.select_dtypes(include=['object']).columns
        }
    }
    return profile_results

if __name__ == "__main__":
    raw_path = "data/raw/store_sales_data.csv"
    print(f"Profiling dataset: {raw_path}")
    results = profile_dataset(raw_path)
    print(f"Total Rows: {results['num_rows']:,}")
    print(f"Total Columns: {results['num_columns']}")
    print(f"Duplicate Rows: {results['duplicate_rows']}")
    print("\nCategorical Cardinality:")
    for col, count in results['categorical_cardinality'].items():
        print(f"  - {col}: {count} unique values")

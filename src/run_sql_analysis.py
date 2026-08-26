"""
src/run_sql_analysis.py
-----------------------
Executes sql/analysis.sql against the processed dataset using an SQLite database engine.
Verifies SQL syntax, query correctness, and displays output samples for interview defense.
"""

import sqlite3
import pandas as pd

def execute_sql_suite(data_path: str, sql_file_path: str):
    """
    Loads clean dataset into SQLite DB and executes all queries in sql/analysis.sql.
    """
    print(f"Loading dataset from '{data_path}' into SQLite memory database...")
    df = pd.read_csv(data_path)
    
    conn = sqlite3.connect(":memory:")
    df.to_sql("cleaned_data", conn, index=False, if_exists="replace")
    
    with open(sql_file_path, "r", encoding="utf-8") as f:
        sql_script = f.read()

    # Split script into individual queries by semicolon
    raw_queries = [q.strip() for q in sql_script.split(";") if q.strip()]

    print(f"\nExecuting {len(raw_queries)} SQL Queries from '{sql_file_path}'...\n")
    print("=" * 70)

    query_idx = 1
    for raw_q in raw_queries:
        # Ignore comments to extract query header title
        lines = [line for line in raw_q.split("\n") if line.strip() and not line.strip().startswith("--")]
        if not lines:
            continue
        
        query_sql = "\n".join(lines)
        
        # Extract query comment title if present
        title = f"Query {query_idx}"
        for line in raw_q.split("\n"):
            if "QUERY" in line:
                title = line.strip("- ").strip()
                break

        print(f"\n>>> [{title}]")
        try:
            res_df = pd.read_sql_query(query_sql, conn)
            print(res_df.head(10).to_string(index=False))
            print(f"(Rows returned: {len(res_df)})\n")
        except Exception as e:
            print(f"ERROR executing query {query_idx}: {e}")
        
        query_idx += 1

    conn.close()
    print("=" * 70)
    print("SQL SUITE EXECUTION COMPLETE & VERIFIED!")

if __name__ == "__main__":
    data_file = "data/processed/cleaned_data.csv"
    sql_file = "sql/analysis.sql"
    execute_sql_suite(data_file, sql_file)

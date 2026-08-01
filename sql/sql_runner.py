import os
import sqlite3
import re
import pandas as pd
import sys

# Ensure src/ modules can be imported
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.data_generator import generate_hr_dataset
from src.data_cleaning import clean_and_process_hr_data

def remove_sql_comments(sql_text):
    # Remove single line comments starting with --
    lines = [re.sub(r'--.*$', '', line) for line in sql_text.splitlines()]
    clean_sql = "\n".join(lines)
    # Remove block comments /* ... */
    clean_sql = re.sub(r'/\*.*?\*/', '', clean_sql, flags=re.DOTALL)
    return clean_sql

def run_sql_pipeline():
    base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
    raw_csv = os.path.join(base_dir, "data", "raw", "raw_hr_dataset.csv")
    
    if not os.path.exists(raw_csv):
        print("Generating 15,000 synthetic HR records...")
        os.makedirs(os.path.dirname(raw_csv), exist_ok=True)
        df_raw = generate_hr_dataset(15000)
        df_raw.to_csv(raw_csv, index=False)
        print("Raw dataset generated.")

    print("Executing Data Cleaning & Database Export...")
    df_clean, metrics = clean_and_process_hr_data(raw_csv, os.path.join(base_dir, "data", "processed"))
    
    db_path = os.path.join(base_dir, "data", "processed", "hr_analytics.db")
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    print("\n--- Running Schema & Views Script (01_schema_and_views.sql) ---")
    schema_script = os.path.join(base_dir, "sql", "01_schema_and_views.sql")
    with open(schema_script, "r", encoding="utf-8") as f:
        sql_schema = f.read()
    
    cursor.executescript(sql_schema)
    conn.commit()
    print("Schema, Indexes, and Views successfully created in SQLite!")

    print("\n--- Running 35 SQL Business Queries (02_business_queries.sql) ---")
    queries_script = os.path.join(base_dir, "sql", "02_business_queries.sql")
    with open(queries_script, "r", encoding="utf-8") as f:
        sql_queries_raw = f.read()

    sql_queries_clean = remove_sql_comments(sql_queries_raw)
    raw_statements = sql_queries_clean.split(';')
    
    executed_count = 0
    for idx, stmt in enumerate(raw_statements, 1):
        clean_stmt = stmt.strip()
        if clean_stmt:
            try:
                res_df = pd.read_sql_query(clean_stmt, conn)
                executed_count += 1
            except Exception as e:
                print(f"Error executing statement #{idx}: {e}")

    print(f"\nSuccessfully executed {executed_count} SQL business queries against SQLite database.")
    
    # Quick KPI Check from SQL View
    kpi_df = pd.read_sql_query("SELECT * FROM vw_executive_kpis;", conn)
    print("\nExecutive KPI Summary from SQL View:")
    print(kpi_df.to_string(index=False))

    conn.close()

if __name__ == "__main__":
    run_sql_pipeline()

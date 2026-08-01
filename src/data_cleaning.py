import os
import sqlite3
import pandas as pd

from src.preprocessing import clean_raw_data
from src.feature_engineering import apply_feature_engineering

def clean_and_process_hr_data(input_path="data/raw/raw_hr_dataset.csv", output_dir="data/processed"):
    """
    Data Processing Pipeline leveraging preprocessing and feature engineering modules.
    """
    os.makedirs(output_dir, exist_ok=True)
    df_raw = pd.read_csv(input_path)
    
    # 1. Clean & Preprocess
    df_clean = clean_raw_data(df_raw)
    
    # 2. Feature Engineering
    df = apply_feature_engineering(df_clean)

    # 3. Export to CSV & SQLite
    cleaned_csv_path = os.path.join(output_dir, "cleaned_hr_dataset.csv")
    df.to_csv(cleaned_csv_path, index=False)
    
    db_path = os.path.join(output_dir, "hr_analytics.db")
    conn = sqlite3.connect(db_path)
    df.to_sql("employees", conn, if_exists="replace", index=False)
    conn.close()

    metrics = {
        "Total Records": len(df),
        "Active Employees": (df["Employment_Status"] == "Active").sum(),
        "Attrited Employees": (df["Attrition"] == "Yes").sum(),
        "Overall Attrition Rate (%)": round((df["Attrition"] == "Yes").mean() * 100, 2)
    }

    return df, metrics

if __name__ == "__main__":
    clean_and_process_hr_data()

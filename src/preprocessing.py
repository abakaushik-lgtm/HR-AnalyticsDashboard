import pandas as pd
import numpy as np

def clean_raw_data(df):
    """
    Cleans raw HR dataset by handling duplicates, text normalization, and missing values.
    """
    # 1. Deduplication
    initial_cnt = len(df)
    df = df.drop_duplicates(subset=["Employee_ID"]).copy()
    
    # 2. Text Normalization
    df.columns = [c.strip() for c in df.columns]
    str_cols = df.select_dtypes(include=['object']).columns
    for c in str_cols:
        if c != "Exit_Date":
            df[c] = df[c].astype(str).str.strip()

    # 3. Missing Value Handling
    df["Exit_Date"] = df["Exit_Date"].replace({"None": np.nan, "nan": np.nan, "": np.nan})
    df["Reason_for_Leaving"] = df["Reason_for_Leaving"].fillna("N/A")
    df.loc[df["Attrition"] == "No", "Reason_for_Leaving"] = "N/A"

    num_cols = df.select_dtypes(include=[np.number]).columns
    for c in num_cols:
        if df[c].isna().sum() > 0:
            df[c] = df[c].fillna(df[c].median())

    return df

import pandas as pd
import numpy as np

def apply_feature_engineering(df):
    """
    Applies feature engineering transformation to cleaned dataset:
    Date parsing, Tenure, Salary Bands, Age Groups, Experience Groups.
    """
    df["Joining_Date"] = pd.to_datetime(df["Joining_Date"])
    df["Hiring_Date"] = pd.to_datetime(df["Hiring_Date"])
    df["Exit_Date"] = pd.to_datetime(df["Exit_Date"])

    ref_date = pd.to_datetime("2026-06-30")
    end_dates = df["Exit_Date"].fillna(ref_date)
    
    df["Tenure_Days"] = (end_dates - df["Joining_Date"]).dt.days
    df["Tenure_Years"] = np.round(df["Tenure_Days"] / 365.25, 2)
    df["Tenure_Months"] = np.round(df["Tenure_Days"] / 30.4375, 1)

    df["Joining_Year"] = df["Joining_Date"].dt.year
    df["Joining_Month"] = df["Joining_Date"].dt.month
    df["Joining_YearMonth"] = df["Joining_Date"].dt.strftime("%Y-%m")
    
    df["Hiring_Year"] = df["Hiring_Date"].dt.year
    df["Time_to_Fill_Days"] = (df["Joining_Date"] - df["Hiring_Date"]).dt.days

    # Salary Band Creation
    salary_bins = [0, 50000, 80000, 120000, 160000, np.inf]
    salary_labels = ["< $50k", "$50k - $80k", "$80k - $120k", "$120k - $160k", "$160k+"]
    df["Salary_Band"] = pd.cut(df["Salary"], bins=salary_bins, labels=salary_labels)

    # Age Group Creation
    age_bins = [17, 25, 35, 45, 55, 100]
    age_labels = ["18-25", "26-35", "36-45", "46-55", "56+"]
    df["Age_Group"] = pd.cut(df["Age"], bins=age_bins, labels=age_labels)

    # Experience Group Creation
    exp_bins = [-1, 2, 7, 12, 100]
    exp_labels = ["Entry (0-2 yrs)", "Mid (3-7 yrs)", "Senior (8-12 yrs)", "Lead (13+ yrs)"]
    df["Experience_Group"] = pd.cut(df["Experience_Years"], bins=exp_bins, labels=exp_labels)

    # Total Compensation & Binary Flag
    df["Total_Compensation"] = df["Salary"] + df["Bonus"]
    df["Attrition_Flag"] = (df["Attrition"] == "Yes").astype(int)

    return df

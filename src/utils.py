import pandas as pd
import numpy as np

def format_currency(val):
    """Formats numeric values into currency string ($12,345)."""
    return f"${val:,.0f}" if pd.notnull(val) else "$0"

def format_percentage(val, decimals=1):
    """Formats numeric values into percentage string (12.3%)."""
    return f"{val:.{decimals}f}%" if pd.notnull(val) else "0.0%"

def calculate_kpis(df):
    """Calculates core HR KPIs from filtered dataset."""
    total = len(df)
    active = (df["Employment_Status"] == "Active").sum() if "Employment_Status" in df.columns else total
    exits = (df["Attrition"] == "Yes").sum() if "Attrition" in df.columns else 0
    attrition_rate = round((exits / total * 100), 2) if total > 0 else 0.0
    avg_salary = round(df["Salary"].mean(), 2) if "Salary" in df.columns and total > 0 else 0.0
    avg_experience = round(df["Experience_Years"].mean(), 2) if "Experience_Years" in df.columns and total > 0 else 0.0
    avg_satisfaction = round(df["Job_Satisfaction"].mean(), 2) if "Job_Satisfaction" in df.columns and total > 0 else 0.0
    avg_perf = round(df["Performance_Rating"].mean(), 2) if "Performance_Rating" in df.columns and total > 0 else 0.0
    promo_rate = round(((df["Promotion_Status"] == "Promoted").mean() * 100), 2) if "Promotion_Status" in df.columns and total > 0 else 0.0

    return {
        "Total Headcount": total,
        "Active Employees": active,
        "Attrited Employees": exits,
        "Attrition Rate (%)": attrition_rate,
        "Average Salary": avg_salary,
        "Average Experience": avg_experience,
        "Average Satisfaction": avg_satisfaction,
        "Average Performance": avg_perf,
        "Promotion Rate (%)": promo_rate
    }

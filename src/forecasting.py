import pandas as pd
import numpy as np

def forecast_hiring_trends(df, months_ahead=6):
    """
    Calculates monthly hiring volume trends and simple moving average projections.
    """
    if "Joining_YearMonth" not in df.columns:
        return pd.DataFrame()
        
    monthly_hires = df.groupby("Joining_YearMonth").size().reset_index(name="Hires")
    monthly_hires = monthly_hires.sort_values("Joining_YearMonth")
    
    # 3-Month Moving Average Trend
    monthly_hires["Moving_Avg_3M"] = monthly_hires["Hires"].rolling(window=3, min_periods=1).mean().round(1)
    
    return monthly_hires

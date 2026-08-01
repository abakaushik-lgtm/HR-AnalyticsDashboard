import plotly.express as px
import plotly.graph_objects as gg
import plotly.graph_objects as go
import pandas as pd
import numpy as np

# Enterprise Modern Dark Glassmorphism Theme Palette
COLOR_PRIMARY = "#3B82F6"      # Vibrant Blue
COLOR_SUCCESS = "#10B981"      # Emerald Green
COLOR_WARNING = "#F59E0B"      # Amber Gold
COLOR_DANGER = "#EF4444"       # Soft Coral Red
COLOR_PURPLE = "#8B5CF6"       # Violet Purple
COLOR_CYAN = "#06B6D4"         # Neon Cyan
COLOR_DARK_BG = "#0F172A"      # Slate Dark
COLOR_CARD_BG = "#1E293B"      # Card Dark Slate
COLOR_TEXT = "#F8FAFC"          # Bright Off-White
COLOR_MUTED = "#94A3B8"         # Muted Slate

def apply_enterprise_theme(fig, title=""):
    fig.update_layout(
        title=dict(
            text=f"<b>{title}</b>",
            font=dict(size=18, family="Inter, sans-serif", color=COLOR_TEXT),
            x=0.02,
            y=0.96
        ),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(15, 23, 42, 0.4)",
        font=dict(family="Inter, sans-serif", color=COLOR_MUTED, size=12),
        margin=dict(l=40, r=40, t=60, b=40),
        xaxis=dict(
            gridcolor="rgba(255, 255, 255, 0.06)",
            zerolinecolor="rgba(255, 255, 255, 0.1)",
            tickfont=dict(color=COLOR_MUTED)
        ),
        yaxis=dict(
            gridcolor="rgba(255, 255, 255, 0.06)",
            zerolinecolor="rgba(255, 255, 255, 0.1)",
            tickfont=dict(color=COLOR_MUTED)
        ),
        legend=dict(
            font=dict(color=COLOR_TEXT),
            bgcolor="rgba(30, 41, 59, 0.6)",
            bordercolor="rgba(255, 255, 255, 0.1)",
            borderwidth=1
        ),
        hoverlabel=dict(
            bgcolor="#1E293B",
            font_size=13,
            font_family="Inter, sans-serif"
        )
    )
    return fig

# 1. Department Distribution
def get_dept_distribution_chart(df):
    dept_counts = df["Department"].value_counts().reset_index()
    dept_counts.columns = ["Department", "Count"]
    fig = px.bar(
        dept_counts, x="Department", y="Count", text="Count",
        color="Count", color_continuous_scale="Blues"
    )
    fig.update_traces(textposition="outside", marker_line_color=COLOR_PRIMARY, marker_line_width=1.5)
    return apply_enterprise_theme(fig, "Employee Headcount by Department")

# 2. Gender Distribution
def get_gender_distribution_chart(df):
    gender_counts = df["Gender"].value_counts().reset_index()
    gender_counts.columns = ["Gender", "Count"]
    fig = px.pie(
        gender_counts, names="Gender", values="Count", hole=0.55,
        color_discrete_sequence=[COLOR_PRIMARY, "#EC4899", COLOR_PURPLE]
    )
    fig.update_traces(textinfo="percent+label", pull=[0.02, 0.02, 0.02])
    return apply_enterprise_theme(fig, "Workforce Gender Diversity Split")

# 3. Age Distribution
def get_age_distribution_chart(df):
    fig = px.histogram(
        df, x="Age", color="Gender", marginal="box", nbins=25,
        color_discrete_sequence=[COLOR_PRIMARY, "#EC4899", COLOR_PURPLE],
        opacity=0.8
    )
    return apply_enterprise_theme(fig, "Employee Age Distribution & Demographics")

# 4. Salary Distribution by Department
def get_salary_distribution_chart(df):
    fig = px.box(
        df, x="Department", y="Salary", color="Department",
        points="outliers", color_discrete_sequence=px.colors.qualitative.Bold
    )
    fig.update_layout(showlegend=False)
    return apply_enterprise_theme(fig, "Salary Range & Outliers by Department")

# 5. Attrition Trend over Time
def get_attrition_trend_chart(df):
    df_att = df[df["Attrition"] == "Yes"].copy()
    if len(df_att) == 0:
        fig = px.line(title="No Attrition Recorded")
        return apply_enterprise_theme(fig, "Monthly Attrition Trend")
        
    df_att["Exit_YearMonth"] = pd.to_datetime(df_att["Exit_Date"]).dt.strftime("%Y-%m")
    trend = df_att.groupby("Exit_YearMonth").size().reset_index(name="Exit_Count").sort_values("Exit_YearMonth")
    
    fig = px.line(
        trend, x="Exit_YearMonth", y="Exit_Count", markers=True,
        line_shape="spline"
    )
    fig.update_traces(line_color=COLOR_DANGER, line_width=3, marker_size=7)
    return apply_enterprise_theme(fig, "Monthly Employee Exit / Attrition Trend")

# 6. Monthly Hiring vs Exit Trend
def get_hiring_vs_exit_chart(df):
    df_hiring = df.groupby("Joining_YearMonth").size().reset_index(name="Hires")
    df_hiring.rename(columns={"Joining_YearMonth": "YearMonth"}, inplace=True)
    
    df_att = df[df["Attrition"] == "Yes"].copy()
    df_att["Exit_YearMonth"] = pd.to_datetime(df_att["Exit_Date"]).dt.strftime("%Y-%m")
    df_exits = df_att.groupby("Exit_YearMonth").size().reset_index(name="Exits")
    df_exits.rename(columns={"Exit_YearMonth": "YearMonth"}, inplace=True)
    
    merged = pd.merge(df_hiring, df_exits, on="YearMonth", how="outer").fillna(0).sort_values("YearMonth")
    merged = merged.tail(24) # Last 24 months
    
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=merged["YearMonth"], y=merged["Hires"], name="New Hires", line=dict(color=COLOR_SUCCESS, width=3)))
    fig.add_trace(go.Scatter(x=merged["YearMonth"], y=merged["Exits"], name="Exits", line=dict(color=COLOR_DANGER, width=3, dash="dot")))
    return apply_enterprise_theme(fig, "Monthly Hiring vs Exit Dynamics (Last 24 Months)")

# 7. Promotion vs Performance Rating
def get_promotion_analysis_chart(df):
    promo_df = df.groupby(["Performance_Rating", "Promotion_Status"]).size().reset_index(name="Count")
    fig = px.bar(
        promo_df, x="Performance_Rating", y="Count", color="Promotion_Status",
        barmode="group", color_discrete_sequence=[COLOR_SUCCESS, COLOR_PRIMARY]
    )
    return apply_enterprise_theme(fig, "Promotion Breakdown by Performance Rating")

# 8. Training Hours vs Performance Impact
def get_training_impact_chart(df):
    perf_train = df.groupby("Performance_Rating")["Training_Hours"].mean().reset_index()
    fig = px.bar(
        perf_train, x="Performance_Rating", y="Training_Hours", text="Training_Hours",
        color="Training_Hours", color_continuous_scale="Purples"
    )
    fig.update_traces(texttemplate="%{text:.1f} hrs", textposition="outside")
    return apply_enterprise_theme(fig, "Average Training Hours by Performance Rating")

# 9. Absenteeism vs Work-Life Balance
def get_absenteeism_wlb_chart(df):
    wlb_abs = df.groupby("Work_Life_Balance")["Absenteeism_Days"].mean().reset_index()
    fig = px.line(
        wlb_abs, x="Work_Life_Balance", y="Absenteeism_Days", markers=True,
        line_shape="spline"
    )
    fig.update_traces(line_color=COLOR_WARNING, line_width=3, marker_size=9)
    return apply_enterprise_theme(fig, "Average Absenteeism Days by Work-Life Balance Rating")

# 10. Recruitment Source Efficiency (Cost & Attrition)
def get_recruitment_source_chart(df):
    rec_df = df.groupby("Recruitment_Source").agg(
        Total_Hires=("Employee_ID", "count"),
        Avg_Hiring_Cost=("Hiring_Cost", "mean"),
        Attrition_Rate=("Attrition_Flag", "mean")
    ).reset_index()
    rec_df["Attrition_Rate"] = rec_df["Attrition_Rate"] * 100

    fig = px.scatter(
        rec_df, x="Avg_Hiring_Cost", y="Attrition_Rate", size="Total_Hires",
        color="Recruitment_Source", text="Recruitment_Source",
        color_discrete_sequence=px.colors.qualitative.Vivid
    )
    fig.update_traces(textposition="top center")
    return apply_enterprise_theme(fig, "Recruitment Source Efficiency Matrix (Cost vs Attrition)")

# 11. Overtime vs Attrition Risk
def get_overtime_attrition_chart(df):
    fig = px.box(
        df, x="Attrition", y="Overtime_Hours", color="Attrition",
        color_discrete_sequence=[COLOR_PRIMARY, COLOR_DANGER]
    )
    return apply_enterprise_theme(fig, "Annual Overtime Hours vs Attrition Outcome")

# 12. Manager Performance & Attrition Matrix
def get_manager_matrix_chart(df):
    mgr_df = df.groupby("Manager").agg(
        Team_Size=("Employee_ID", "count"),
        Avg_Rating=("Performance_Rating", "mean"),
        Attrition_Rate=("Attrition_Flag", lambda x: round(x.mean() * 100, 1)),
        Avg_Satisfaction=("Job_Satisfaction", "mean")
    ).reset_index().sort_values("Attrition_Rate", ascending=False)
    
    fig = px.bar(
        mgr_df, x="Manager", y="Attrition_Rate", color="Avg_Rating",
        text="Attrition_Rate", color_continuous_scale="Reds"
    )
    fig.update_traces(texttemplate="%{text}%", textposition="outside")
    return apply_enterprise_theme(fig, "Manager Attrition Rate (%) & Avg Team Rating")

# 13. Correlation Heatmap
def get_correlation_heatmap(df):
    num_cols = ["Age", "Experience_Years", "Salary", "Bonus", "Overtime_Hours", 
                "Training_Hours", "Performance_Rating", "Job_Satisfaction", 
                "Work_Life_Balance", "Absenteeism_Days", "Engagement_Score", "Attrition_Flag"]
    corr = df[num_cols].corr().round(2)
    
    fig = px.imshow(
        corr, text_auto=True, color_continuous_scale="RdBu_r",
        aspect="auto", zmin=-1, zmax=1
    )
    return apply_enterprise_theme(fig, "Metrics Correlation Heatmap")

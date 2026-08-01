import os
import sys
import pickle
import json
import numpy as np
import pandas as pd
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go

# Append path to import modular packages
sys.path.append(os.path.abspath(os.path.dirname(__file__)))

from src.config import (
    COLOR_PRIMARY, COLOR_SUCCESS, COLOR_WARNING, COLOR_DANGER,
    COLOR_PURPLE, COLOR_CYAN, GITHUB_TOPICS
)
from src.utils import calculate_kpis, format_currency, format_percentage
from src.data_generator import generate_hr_dataset
from src.data_cleaning import clean_and_process_hr_data
from src.eda import (
    get_dept_distribution_chart, get_gender_distribution_chart,
    get_age_distribution_chart, get_salary_distribution_chart,
    get_attrition_trend_chart, get_hiring_vs_exit_chart,
    get_promotion_analysis_chart, get_training_impact_chart,
    get_absenteeism_wlb_chart, get_recruitment_source_chart,
    get_overtime_attrition_chart, get_manager_matrix_chart,
    get_correlation_heatmap, apply_enterprise_theme
)

# --------------------------------------------------------------------
# PAGE CONFIGURATION & GLASSMORPHISM CSS
# --------------------------------------------------------------------
st.set_page_config(
    page_title="HR Analytics & Workforce Intelligence Platform",
    page_icon="🏢",
    layout="wide",
    initial_sidebar_state="expanded"
)

CUSTOM_CSS = """
<style>
    /* Dark Glassmorphism Styling */
    .stApp {
        background: linear-gradient(135deg, #0F172A 0%, #1E1B4B 50%, #0F172A 100%);
        color: #F8FAFC;
        font-family: 'Inter', sans-serif;
    }
    
    /* Sidebar Styling */
    [data-testid="stSidebar"] {
        background: rgba(15, 23, 42, 0.75);
        backdrop-filter: blur(16px);
        -webkit-backdrop-filter: blur(16px);
        border-right: 1px solid rgba(255, 255, 255, 0.08);
    }
    
    /* Perfect Fixed Height & Internal Spacing Glass KPI Cards */
    div.css-card, .metric-card {
        background: rgba(30, 41, 59, 0.55);
        backdrop-filter: blur(12px);
        -webkit-backdrop-filter: blur(12px);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 16px;
        padding: 14px;
        height: 120px;
        min-height: 120px;
        max-height: 120px;
        box-sizing: border-box;
        display: flex;
        flex-direction: column;
        justify-content: space-between;
        box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37);
        transition: transform 0.2s ease, border-color 0.2s ease;
    }
    
    div.css-card:hover, .metric-card:hover {
        border-color: rgba(59, 130, 246, 0.4);
        transform: translateY(-2px);
    }
    
    .metric-title {
        font-size: 0.78rem;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        color: #94A3B8;
        margin-bottom: 2px;
        line-height: 1.1;
    }
    .metric-value {
        font-size: 1.45rem;
        font-weight: 700;
        color: #F8FAFC;
        white-space: nowrap;
        overflow: hidden;
        text-overflow: ellipsis;
        line-height: 1.2;
    }
    .metric-delta {
        font-size: 0.78rem;
        font-weight: 500;
        line-height: 1.1;
    }
    .delta-positive { color: #10B981; }
    .delta-negative { color: #EF4444; }

    /* Custom Header */
    .header-banner {
        background: linear-gradient(90deg, rgba(59,130,246,0.15) 0%, rgba(139,92,246,0.15) 100%);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 16px;
        padding: 18px 22px;
        margin-bottom: 18px;
        backdrop-filter: blur(10px);
    }
    .header-title {
        font-size: 1.75rem;
        font-weight: 800;
        background: linear-gradient(90deg, #60A5FA 0%, #A78BFA 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin: 0;
    }
    .header-subtitle {
        color: #94A3B8;
        font-size: 0.9rem;
        margin-top: 2px;
    }

    /* Responsive Compact Tabs Styling */
    .stTabs [data-baseweb="tab-list"] {
        gap: 4px;
        background: rgba(15, 23, 42, 0.4);
        padding: 4px;
        border-radius: 12px;
        border: 1px solid rgba(255, 255, 255, 0.08);
        overflow-x: auto;
    }
    .stTabs [data-baseweb="tab"] {
        height: 38px;
        border-radius: 8px;
        color: #94A3B8;
        font-weight: 600;
        font-size: 0.82rem;
        padding: 0 10px;
        white-space: nowrap;
    }
    .stTabs [aria-selected="true"] {
        background: #3B82F6 !important;
        color: #FFFFFF !important;
    }
</style>
"""
st.markdown(CUSTOM_CSS, unsafe_allow_html=True)

# --------------------------------------------------------------------
# DATA LOADING & INITIALIZATION
# --------------------------------------------------------------------
@st.cache_data
def load_data():
    raw_path = "data/raw/raw_hr_dataset.csv"
    processed_path = "data/processed/cleaned_hr_dataset.csv"
    
    if not os.path.exists(processed_path):
        if not os.path.exists(raw_path):
            os.makedirs("data/raw", exist_ok=True)
            df_raw = generate_hr_dataset(15000)
            df_raw.to_csv(raw_path, index=False)
        df_clean, _ = clean_and_process_hr_data(raw_path, "data/processed")
    else:
        df_clean = pd.read_csv(processed_path)
        df_clean["Joining_Date"] = pd.to_datetime(df_clean["Joining_Date"])
        df_clean["Hiring_Date"] = pd.to_datetime(df_clean["Hiring_Date"])
        df_clean["Exit_Date"] = pd.to_datetime(df_clean["Exit_Date"])
        
    return df_clean

df_raw = load_data()

# --------------------------------------------------------------------
# SIDEBAR FILTERS & REFRESH BADGE
# --------------------------------------------------------------------
st.sidebar.markdown("### 🏢 Enterprise HR Intelligence")
st.sidebar.caption("📅 **Last Refresh**: August 2026")
st.sidebar.markdown("---")

# Year Filter
years = sorted(df_raw["Joining_Year"].dropna().unique().astype(int), reverse=True)
selected_years = st.sidebar.multiselect("Joining Year", years, default=years)

# Department Filter
departments = sorted(df_raw["Department"].dropna().unique())
selected_depts = st.sidebar.multiselect("Department", departments, default=departments)

# Job Role Filter
roles = sorted(df_raw["Job_Role"].dropna().unique())
selected_roles = st.sidebar.multiselect("Job Role", roles, default=roles)

# Gender Filter
genders = sorted(df_raw["Gender"].dropna().unique())
selected_genders = st.sidebar.multiselect("Gender", genders, default=genders)

# Location Filter
locations = sorted(df_raw["Location"].dropna().unique())
selected_locations = st.sidebar.multiselect("📍 Location", locations, default=locations)

# Office / Business Unit Filter
offices = sorted(df_raw["Office"].dropna().unique())
selected_offices = st.sidebar.multiselect("🏢 Business Unit / Office", offices, default=offices)

# Employment Type Filter
emp_types = sorted(df_raw["Employee_Type"].dropna().unique())
selected_emp_types = st.sidebar.multiselect("💼 Employment Type", emp_types, default=emp_types)

# Education Level Filter
education_levels = sorted(df_raw["Education"].dropna().unique())
selected_education = st.sidebar.multiselect("🎓 Education Level", education_levels, default=education_levels)

# Age Group Filter
age_groups = sorted(df_raw["Age_Group"].dropna().unique())
selected_age_groups = st.sidebar.multiselect("👶 Age Group", age_groups, default=age_groups)

# Performance Rating Filter
perf_ratings = sorted(df_raw["Performance_Rating"].dropna().unique())
selected_perf_ratings = st.sidebar.multiselect("⭐ Performance Rating", perf_ratings, default=perf_ratings)

# Work Mode Filter
modes = sorted(df_raw["Work_Mode"].dropna().unique())
selected_modes = st.sidebar.multiselect("💻 Work Mode", modes, default=modes)

# Apply Filter Mask
mask = (
    df_raw["Joining_Year"].isin(selected_years) &
    df_raw["Department"].isin(selected_depts) &
    df_raw["Job_Role"].isin(selected_roles) &
    df_raw["Gender"].isin(selected_genders) &
    df_raw["Location"].isin(selected_locations) &
    df_raw["Office"].isin(selected_offices) &
    df_raw["Employee_Type"].isin(selected_emp_types) &
    df_raw["Education"].isin(selected_education) &
    df_raw["Age_Group"].isin(selected_age_groups) &
    df_raw["Performance_Rating"].isin(selected_perf_ratings) &
    df_raw["Work_Mode"].isin(selected_modes)
)
df_filtered = df_raw[mask].copy()

# Reset Filters Button
if st.sidebar.button("🔄 Reset All Filters"):
    st.rerun()

# --------------------------------------------------------------------
# MAIN HEADER BANNER
# --------------------------------------------------------------------
st.markdown("""
<div class="header-banner">
    <div style="display: flex; align-items: center; gap: 14px;">
        <div style="font-size: 2.2rem;">🏢</div>
        <div>
            <div class="header-title">HR Analytics & Workforce Intelligence Platform</div>
            <div class="header-subtitle">Enterprise Data-Driven Insights for Talent Retention, Performance, Diversity & Compensation</div>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# --------------------------------------------------------------------
# TOP EXECUTIVE KPI CARDS (EXACT SAME HEIGHT & SPACING)
# --------------------------------------------------------------------
kpi_dict = calculate_kpis(df_filtered)
avg_sal_k = f"${kpi_dict['Average Salary'] / 1000:.1f}K"

col1, col2, col3, col4, col5, col6 = st.columns(6)

with col1:
    st.markdown(f"""
    <div class="metric-card">
        <div>
            <div class="metric-title">Total Headcount</div>
            <div class="metric-value">{kpi_dict['Total Headcount']:,}</div>
        </div>
        <div class="metric-delta delta-positive">Active: {kpi_dict['Active Employees']:,}</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    att_rate = kpi_dict['Attrition Rate (%)']
    delta_class = "delta-negative" if att_rate > 15 else "delta-positive"
    st.markdown(f"""
    <div class="metric-card">
        <div>
            <div class="metric-title">Attrition Rate</div>
            <div class="metric-value">{att_rate}%</div>
        </div>
        <div class="metric-delta {delta_class}">Exits: {kpi_dict['Attrited Employees']:,}</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
    <div class="metric-card">
        <div>
            <div class="metric-title">Avg Base Salary</div>
            <div class="metric-value">{avg_sal_k}</div>
        </div>
        <div class="metric-delta delta-positive">Annual Compensation</div>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown(f"""
    <div class="metric-card">
        <div>
            <div class="metric-title">Avg Performance</div>
            <div class="metric-value">{kpi_dict['Average Performance']} / 5.0</div>
        </div>
        <div class="metric-delta delta-positive">Rating Index</div>
    </div>
    """, unsafe_allow_html=True)

with col5:
    st.markdown(f"""
    <div class="metric-card">
        <div>
            <div class="metric-title">Promotion Rate</div>
            <div class="metric-value">{kpi_dict['Promotion Rate (%)']}%</div>
        </div>
        <div class="metric-delta delta-positive">Career Growth</div>
    </div>
    """, unsafe_allow_html=True)

with col6:
    st.markdown(f"""
    <div class="metric-card">
        <div>
            <div class="metric-title">Job Satisfaction</div>
            <div class="metric-value">{kpi_dict['Average Satisfaction']} / 5.0</div>
        </div>
        <div class="metric-delta delta-positive">Employee Sentiment</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# --------------------------------------------------------------------
# MAIN NAVIGATION TABS (COMPACT SHORTER LABELS & ICONS)
# --------------------------------------------------------------------
tab1, tab2, tab3, tab4, tab5, tab6, tab7, tab8 = st.tabs([
    "📈 Executive",
    "👥 Demographics",
    "⭐ Performance",
    "🚨 Attrition & ML",
    "💰 Compensation",
    "🎯 Recruitment",
    "🔍 Directory",
    "⚙️ ETL Health"
])

# --------------------------------------------------------------------
# TAB 1: EXECUTIVE OVERVIEW
# --------------------------------------------------------------------
with tab1:
    st.markdown("### 📊 Executive Overview & Workforce Trends")
    c1, c2 = st.columns(2)
    with c1:
        st.plotly_chart(get_hiring_vs_exit_chart(df_filtered), use_container_width=True)
    with c2:
        st.plotly_chart(get_dept_distribution_chart(df_filtered), use_container_width=True)

    c3, c4 = st.columns(2)
    with c3:
        st.plotly_chart(get_attrition_trend_chart(df_filtered), use_container_width=True)
    with c4:
        st.plotly_chart(get_salary_distribution_chart(df_filtered), use_container_width=True)

# --------------------------------------------------------------------
# TAB 2: DEMOGRAPHICS
# --------------------------------------------------------------------
with tab2:
    st.markdown("### 👥 Workforce Demographics & Diversity Analysis")
    d1, d2 = st.columns(2)
    with d1:
        st.plotly_chart(get_gender_distribution_chart(df_filtered), use_container_width=True)
    with d2:
        st.plotly_chart(get_age_distribution_chart(df_filtered), use_container_width=True)

    d3, d4 = st.columns(2)
    with d3:
        loc_df = df_filtered["Location"].value_counts().reset_index()
        loc_df.columns = ["Location", "Employees"]
        fig_loc = px.bar(loc_df, x="Location", y="Employees", color="Employees", color_continuous_scale="Viridis")
        st.plotly_chart(apply_enterprise_theme(fig_loc, "Headcount by Geographic Office Location"), use_container_width=True)
    with d4:
        edu_df = df_filtered["Education"].value_counts().reset_index()
        edu_df.columns = ["Education", "Count"]
        fig_edu = px.pie(edu_df, names="Education", values="Count", hole=0.4)
        st.plotly_chart(apply_enterprise_theme(fig_edu, "Education Qualification Breakdown"), use_container_width=True)

# --------------------------------------------------------------------
# TAB 3: PERFORMANCE & DEVELOPMENT
# --------------------------------------------------------------------
with tab3:
    st.markdown("### ⭐ Employee Performance, Training & Manager Matrix")
    p1, p2 = st.columns(2)
    with p1:
        st.plotly_chart(get_promotion_analysis_chart(df_filtered), use_container_width=True)
    with p2:
        st.plotly_chart(get_training_impact_chart(df_filtered), use_container_width=True)

    p3, p4 = st.columns(2)
    with p3:
        st.plotly_chart(get_manager_matrix_chart(df_filtered), use_container_width=True)
    with p4:
        st.plotly_chart(get_absenteeism_wlb_chart(df_filtered), use_container_width=True)

# --------------------------------------------------------------------
# TAB 4: ATTRITION & ML RISK CALCULATOR
# --------------------------------------------------------------------
with tab4:
    st.markdown("### 🚨 Attrition Intelligence & ML Prediction Model")
    a1, a2 = st.columns(2)
    with a1:
        st.plotly_chart(get_overtime_attrition_chart(df_filtered), use_container_width=True)
    with a2:
        st.plotly_chart(get_correlation_heatmap(df_filtered), use_container_width=True)

    st.markdown("---")
    st.markdown("### 🔮 Interactive Attrition Risk Predictor (ML Model)")
    
    model_path = "models/attrition_model.pkl"
    if os.path.exists(model_path):
        with open(model_path, "rb") as f:
            model_artifact = pickle.load(f)
        
        preprocessor = model_artifact["preprocessor"]
        model = model_artifact["model"]
        
        st.info(f"Loaded Machine Learning Model: **{model_artifact['best_model_name']}**")
        
        mc1, mc2, mc3, mc4 = st.columns(4)
        with mc1:
            input_dept = st.selectbox("Department", departments, index=0)
            input_role = st.selectbox("Job Role", roles, index=0)
            input_gender = st.selectbox("Gender", genders, index=0)
            input_education = st.selectbox("Education", ["Bachelor's", "Master's", "PhD", "High School", "Associate Degree"])
        with mc2:
            input_age = st.slider("Age", 18, 65, 32)
            input_exp = st.slider("Experience Years", 0, 35, 6)
            input_salary = st.number_input("Salary ($)", 30000, 250000, 75000, step=5000)
            input_bonus = st.number_input("Bonus ($)", 0, 50000, 8000, step=1000)
        with mc3:
            input_overtime = st.slider("Annual Overtime Hours", 0, 150, 45)
            input_training = st.slider("Annual Training Hours", 0, 120, 35)
            input_satisfaction = st.slider("Job Satisfaction (1-5)", 1, 5, 2)
            input_wlb = st.slider("Work-Life Balance (1-5)", 1, 5, 2)
        with mc4:
            input_perf = st.slider("Performance Rating (1-5)", 1, 5, 3)
            input_promo = st.selectbox("Promotion Status", ["Not Promoted", "Promoted"])
            input_source = st.selectbox("Recruitment Source", ["LinkedIn", "Company Career Portal", "Agency", "Referral", "Indeed"])
            input_workmode = st.selectbox("Work Mode", ["Remote", "Hybrid", "Onsite"])

        if st.button("⚡ Predict Employee Attrition Risk"):
            input_data = pd.DataFrame([{
                "Gender": input_gender,
                "Age": input_age,
                "Department": input_dept,
                "Job_Role": input_role,
                "Designation": "Senior",
                "Education": input_education,
                "Experience_Years": input_exp,
                "Work_Mode": input_workmode,
                "Salary": input_salary,
                "Bonus": input_bonus,
                "Overtime_Hours": input_overtime,
                "Training_Hours": input_training,
                "Performance_Rating": input_perf,
                "Promotion_Status": input_promo,
                "Job_Satisfaction": input_satisfaction,
                "Work_Life_Balance": input_wlb,
                "Absenteeism_Days": 4,
                "Leaves_Taken": 14,
                "Recruitment_Source": input_source,
                "Employee_Type": "Full-Time",
                "Engagement_Score": input_satisfaction * 12 + input_wlb * 8
            }])
            
            X_proc = preprocessor.transform(input_data)
            proba = model.predict_proba(X_proc)[0][1]
            risk_pct = round(proba * 100, 1)
            
            if risk_pct > 60:
                st.error(f"⚠️ HIGH ATTRITION RISK: **{risk_pct}% Probability** of Employee Exit.")
                st.warning("Recommendation: Initiate stay interview, review workload/overtime, and align salary benchmark.")
            elif risk_pct > 30:
                st.warning(f"⚡ MEDIUM ATTRITION RISK: **{risk_pct}% Probability** of Employee Exit.")
                st.info("Recommendation: Monitor work-life balance and career development opportunities.")
            else:
                st.success(f"✅ LOW ATTRITION RISK: **{risk_pct}% Probability** of Employee Exit.")
    else:
        st.warning("ML model not trained yet. Run `src/ml_model.py` to train models.")

# --------------------------------------------------------------------
# TAB 5: COMPENSATION & OVERTIME
# --------------------------------------------------------------------
with tab5:
    st.markdown("### 💰 Compensation Benchmarking & Payroll Distribution")
    c1, c2 = st.columns(2)
    with c1:
        sb_df = df_filtered["Salary_Band"].value_counts().reset_index()
        sb_df.columns = ["Salary Band", "Count"]
        fig_sb = px.bar(sb_df, x="Salary Band", y="Count", color="Count", color_continuous_scale="Purples")
        st.plotly_chart(apply_enterprise_theme(fig_sb, "Employee Headcount by Salary Band"), use_container_width=True)
    with c2:
        fig_scatter = px.scatter(
            df_filtered, x="Experience_Years", y="Salary", color="Department",
            size="Bonus", hover_data=["Employee_Name", "Designation"]
        )
        st.plotly_chart(apply_enterprise_theme(fig_scatter, "Salary vs Experience Years by Department"), use_container_width=True)

# --------------------------------------------------------------------
# TAB 6: RECRUITMENT DASHBOARD
# --------------------------------------------------------------------
with tab6:
    st.markdown("### 🎯 Talent Acquisition & Hiring Source Analytics")
    r1, r2 = st.columns(2)
    with r1:
        st.plotly_chart(get_recruitment_source_chart(df_filtered), use_container_width=True)
    with r2:
        cost_df = df_filtered.groupby("Recruitment_Source")["Hiring_Cost"].mean().reset_index()
        fig_cost = px.bar(cost_df, x="Recruitment_Source", y="Hiring_Cost", text="Hiring_Cost", color="Hiring_Cost", color_continuous_scale="Greens")
        fig_cost.update_traces(texttemplate="$%{text:,.0f}", textposition="outside")
        st.plotly_chart(apply_enterprise_theme(fig_cost, "Average Cost per Hire by Recruitment Channel"), use_container_width=True)

# --------------------------------------------------------------------
# TAB 7: EMPLOYEE DIRECTORY & SEARCH
# --------------------------------------------------------------------
with tab7:
    st.markdown("### 🔍 Employee Lookup Directory")
    search_query = st.text_input("🔎 Search by Employee ID or Name:", "")
    
    if search_query:
        search_mask = (
            df_filtered["Employee_ID"].astype(str).str.contains(search_query, case=False) |
            df_filtered["Employee_Name"].str.contains(search_query, case=False)
        )
        display_df = df_filtered[search_mask]
    else:
        display_df = df_filtered.head(100)

    st.dataframe(
        display_df[[
            "Employee_ID", "Employee_Name", "Gender", "Department", "Job_Role",
            "Designation", "Location", "Work_Mode", "Salary", "Performance_Rating",
            "Job_Satisfaction", "Attrition"
        ]],
        use_container_width=True,
        hide_index=True
    )
    
    # CSV Download Button
    csv_bytes = df_filtered.to_csv(index=False).encode('utf-8')
    st.download_button(
        label="📥 Export Filtered Dataset (CSV)",
        data=csv_bytes,
        file_name="filtered_hr_analytics_dataset.csv",
        mime="text/csv"
    )

# --------------------------------------------------------------------
# TAB 8: ETL & DATA HEALTH
# --------------------------------------------------------------------
with tab8:
    st.markdown("### ⚙️ Data Pipeline Health & Quality Assurance")
    q1, q2 = st.columns(2)
    with q1:
        st.markdown(f"**Total Records Loaded**: `{len(df_raw):,}`")
        st.markdown(f"**Filtered Records**: `{len(df_filtered):,}`")
        st.markdown(f"**Missing Values Total**: `{df_raw.isna().sum().sum()}`")
        st.markdown(f"**Duplicate Employee IDs**: `{df_raw.duplicated(subset=['Employee_ID']).sum()}`")
    with q2:
        st.markdown("**Dataset Column Summary**")
        st.write(df_raw.dtypes.astype(str).to_dict())

# --------------------------------------------------------------------
# FOOTER
# --------------------------------------------------------------------
st.markdown("---")
st.markdown("""
<div style="text-align: center; padding: 16px 0; color: #94A3B8; font-size: 0.95rem; font-weight: 500;">
    Built with <b>Python • SQL • Plotly • Streamlit • Power BI • Scikit-learn</b>
</div>
""", unsafe_allow_html=True)

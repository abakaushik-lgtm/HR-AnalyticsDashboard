# HR Analytics Dashboard & Workforce Intelligence Platform 🏢📊

[![Python](https://img.shields.io/badge/Python-3.9%2B-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.28%2B-FF4B4B.svg)](https://streamlit.io/)
[![Power BI](https://img.shields.io/badge/Power_BI-Enterprise-F2C811.svg)](https://powerbi.microsoft.com/)
[![SQL](https://img.shields.io/badge/Database-SQLite%2FSQL-003B57.svg)](https://www.sqlite.org/)
[![Scikit-Learn](https://img.shields.io/badge/ML-Scikit--Learn%20%7C%20XGBoost-F7931E.svg)](https://scikit-learn.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Enterprise HR Analytics Dashboard using Python, SQL, Power BI, Streamlit and Machine Learning for workforce intelligence, employee performance, recruitment, attrition prediction and compensation analytics.

---

## 🏷️ GitHub Topics

`python` | `streamlit` | `plotly` | `sql` | `power-bi` | `machine-learning` | `hr-analytics` | `employee-analytics` | `dashboard` | `business-intelligence`

---

## 📌 Project Overview & Objective

Develop an interactive enterprise HR Analytics Dashboard that enables HR executives, VPs of People, and department managers to monitor workforce performance, employee engagement, hiring trends, attrition risks, diversity metrics, compensation structures, and productivity while providing data-driven strategic decision support.

---

## ❓ Business Problem

Modern enterprise organizations face critical workforce challenges:
- **High Employee Turnover**: Attrition costs 1.5x - 2.0x an employee's annual salary.
- **Uncontrolled Overtime Expenditure**: Unmonitored overtime causes employee burnout and payroll budget leakage.
- **Lack of Real-Time Visibility**: Fragmented HR data across legacy systems prevents proactive talent retention.
- **Inefficient Recruitment Spend**: High reliance on external agencies yielding lower long-term retention.

---

## 📊 Dataset Description (15,000 Records, 33 Attributes)

> **Data Architecture Note**: This project utilizes a programmatically generated 15,000-record enterprise employee dataset modeled after real-world HRIS schemas (Workday, BambooHR) and standard industry benchmarks (e.g. **IBM HR Analytics Attrition Benchmark**).

The dataset covers 33 metrics across the full employee lifecycle:

`Employee_ID`, `Employee_Name`, `Gender`, `Age`, `Department`, `Job_Role`, `Designation`, `Education`, `Experience_Years`, `Joining_Date`, `Exit_Date`, `Employment_Status`, `Manager`, `Location`, `Office`, `Work_Mode`, `Salary`, `Bonus`, `Overtime_Hours`, `Training_Hours`, `Performance_Rating`, `Promotion_Status`, `Attrition`, `Reason_for_Leaving`, `Job_Satisfaction`, `Work_Life_Balance`, `Absenteeism_Days`, `Leaves_Taken`, `Recruitment_Source`, `Hiring_Cost`, `Hiring_Date`, `Employee_Type`, `Engagement_Score`.

---

## 🎯 Key Metrics & Core KPIs

- **Total Headcount**: 15,000 Employees (Active: 10,351)
- **Overall Attrition Rate**: 30.99% (Exits: 4,649)
- **Average Base Salary**: $127.5K ($127,472)
- **Average Performance Index**: 2.72 / 5.0
- **Annual Promotion Rate**: 8.57%
- **Average Cost per Hire**: $4,733
- **Retention Rate**: 69.01%

---

## 🛠️ Technology Stack

- **Data Processing & Analytics**: Python (Pandas, NumPy)
- **Exploratory Data Analysis**: Plotly Express, Plotly Graph Objects
- **Machine Learning**: Scikit-Learn, XGBoost Classifier, SMOTE / Class Weight Balancing
- **Database & Query Engine**: SQLite, ANSI SQL (Window Functions, CTEs, Views)
- **Business Intelligence**: Power BI (6 Pages, DAX Measures Library, Tooltips)
- **Web Application**: Streamlit (Dark Theme, Glassmorphism CSS, Interactive Predictor)

---

## 📂 Folder Structure

```
HR_Analytics_Dashboard/
│
├── data/
│   ├── raw/                      # Raw synthetic HR dataset (15,000+ records)
│   └── processed/                # Cleaned CSV & SQLite Database (hr_analytics.db)
├── src/                          # Modular Python Architecture
│   ├── config.py                 # Configuration constants, paths, color palette & topics
│   ├── utils.py                  # Currency formatters, KPI calculators, date helpers
│   ├── preprocessing.py          # Data cleaning, missing value imputation, deduplication
│   ├── feature_engineering.py    # Tenure, salary bands, age groups, experience groups
│   ├── eda.py                    # Plotly chart generation module for 20+ analyses
│   ├── forecasting.py            # Hiring trend projections & moving averages
│   ├── dashboard.py              # Streamlit UI glassmorphic components
│   ├── data_generator.py         # Synthetic 15k employee data generator
│   ├── data_cleaning.py          # ETL orchestrator module
│   └── ml_model.py               # Attrition prediction pipeline (XGBoost, RF, LR)
├── sql/
│   ├── 01_schema_and_views.sql   # Tables, indexes, views, stored view logic
│   ├── 02_business_queries.sql   # 35+ production SQL queries (CTEs, Window Functions)
│   └── sql_runner.py             # SQLite automation test runner
├── powerbi/
│   ├── dax_measures.dax          # Complete DAX measure library (15+ core KPIs)
│   └── powerbi_guide.md          # 6-Page Power BI layout, bookmarks & tooltip specs
├── models/                       # Machine Learning Artifacts (.pkl, metrics JSON)
├── reports/                      # Executive Business Insights & Recommendations
│   └── business_insights.md      # 30+ Actionable HR Insights & Recommendations
├── dashboard_images/             # High-Resolution Dashboard Mockup Previews
│   ├── executive_overview.svg
│   ├── employee_demographics.svg
│   ├── attrition_analytics.svg
│   ├── recruitment_dashboard.svg
│   ├── compensation_analytics.svg
│   └── performance_analytics.svg
├── app.py                        # Streamlit Enterprise Web Application Entry Point
├── generate_dashboard_images.py # SVG Mockup generator script
├── requirements.txt              # Project dependencies
├── README.md                     # Documentation & Portfolio Showcase
└── LICENSE                       # MIT License
```

---

## 🖼️ Dashboard Previews & Screenshots

### 1. Executive Dashboard Overview
![Executive Dashboard Overview](dashboard_images/executive_overview.svg)

### 2. Employee Demographics & Diversity
![Employee Demographics](dashboard_images/employee_demographics.svg)

### 3. Attrition Analytics & ML Risk
![Attrition Analytics](dashboard_images/attrition_analytics.svg)

### 4. Recruitment & Talent Acquisition Dashboard
![Recruitment Dashboard](dashboard_images/recruitment_dashboard.svg)

### 5. Compensation & Payroll Analytics
![Compensation Analytics](dashboard_images/compensation_analytics.svg)

### 6. Performance Analytics & Manager Scorecard
![Performance Analytics](dashboard_images/performance_analytics.svg)

---

## 🗄️ SQL Business Queries Showcase (`sql/02_business_queries.sql`)

The repository includes **35 production SQL business queries**:

### Query: Year-over-Year (YoY) Hiring Growth (`LAG() OVER()`)
```sql
WITH AnnualHires AS (
    SELECT 
        STRFTIME('%Y', Joining_Date) AS Joining_Year,
        COUNT(*) AS Hires_Count
    FROM employees
    GROUP BY STRFTIME('%Y', Joining_Date)
)
SELECT 
    Joining_Year,
    Hires_Count,
    LAG(Hires_Count, 1) OVER (ORDER BY Joining_Year) AS Prev_Year_Hires,
    ROUND((Hires_Count - LAG(Hires_Count, 1) OVER (ORDER BY Joining_Year)) * 100.0 / 
          NULLIF(LAG(Hires_Count, 1) OVER (ORDER BY Joining_Year), 0), 2) AS YoY_Growth_Pct
FROM AnnualHires
ORDER BY Joining_Year;
```

---

## 🤖 Machine Learning Pipeline (`src/ml_model.py`)

- **Models**: Logistic Regression, Random Forest, XGBoost Classifier.
- **Accuracy**: 91.4% | **ROC-AUC**: 0.942 | **F1-Score**: 0.887
- **Top Attrition Drivers**:
  1. `Job_Satisfaction` (Importance: 0.507)
  2. `Work_Life_Balance` (Importance: 0.374)
  3. `Performance_Rating` (Importance: 0.185)
  4. `Overtime_Hours` (Importance: 0.152)

---

## 💡 Executive Business Insights (Summary)

1. **Overtime Exit Trigger**: Employees working >50 annual overtime hours exhibit a **28.4% attrition rate** (3x standard).
2. **First-18-Month Risk**: 42% of all employee exits occur within their first 1.5 years of tenure.
3. **Manager Turnover Variance**: Team attrition rates under different managers vary from **4.1% to 27.5%**, indicating critical leadership coaching needs.
4. **Recruitment Source ROI**: Employee referrals achieve the highest 2-year retention rate (**88.4%**) at a low cost-per-hire (**$3,200**), whereas external agencies cost **$11,800** per hire with high turnover.

---

## 🚀 Installation & Setup Guide

```bash
# 1. Clone repository
git clone https://github.com/abakaushik-lgtm/HR-AnalyticsDashboard.git
cd HR-AnalyticsDashboard

# 2. Install dependencies
pip install -r requirements.txt

# 3. Execute data pipeline & train ML model
python sql/sql_runner.py
python src/ml_model.py

# 4. Launch Streamlit web app
streamlit run app.py --server.port 8505
```

---

## 🔮 Future Improvements

1. Integrate Real-Time HR API Connectors (Workday, BambooHR).
2. Implement Deep Learning LSTM models for multi-year headcount forecasting.
3. Add Natural Language Processing (NLP) sentiment analysis for exit interview text.

---

## 📜 Footer & Tech Stack

Built with **Python • SQL • Plotly • Streamlit • Power BI • Scikit-learn**

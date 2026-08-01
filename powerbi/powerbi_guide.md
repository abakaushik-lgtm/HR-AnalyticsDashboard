# Power BI Dashboard Design Specifications & Layout Guide

**Project Title**: HR Analytics Dashboard & Workforce Intelligence Platform  
**Target Audience**: HR Executives, VPs of People, Department Managers, Talent Acquisition Leads

---

## Dashboard Architecture (6 Pages)

### Page 1: Executive Overview
- **Visuals**:
  1. Top KPI Cards: `Total Employees`, `Active Employees`, `Attrition Rate (%)`, `Average Salary`, `Avg Satisfaction`, `Avg Performance Rating`.
  2. Combo Line/Clustered Bar Chart: Monthly Hiring vs Exit Trend over time.
  3. Donut Chart: Headcount Breakdown by Department.
  4. Bar Chart: Attrition Rate by Department with conditional color formatting (>18% Red).
  5. Treemap: Total Payroll Expenditure by Department & Designation.

### Page 2: Employee Demographics
- **Visuals**:
  1. Donut Chart: Gender Diversity Split.
  2. Pyramidal/Stacked Bar Chart: Age Group Breakdown by Gender.
  3. Map Visual: Employee Geographic Distribution by Location.
  4. Stacked Column Chart: Work Mode (Remote/Hybrid/Onsite) by Department.
  5. Bar Chart: Education Level Distribution.

### Page 3: Performance Analytics
- **Visuals**:
  1. Column Chart: Performance Rating Distribution (1 to 5).
  2. Grouped Bar Chart: Promotion Rate vs Performance Rating.
  3. Scatter Plot: Training Hours vs Performance Rating.
  4. Matrix Visual: Manager Performance Scorecard (Team Size, Avg Rating, Attrition Rate, Avg Satisfaction).
  5. Table Visual: Top 10 High Performing Employees (Rating 5, Satisfaction 5).

### Page 4: Attrition Analytics
- **Visuals**:
  1. Bar Chart: Attrition Rate by Department.
  2. Donut Chart: Exit Reasons Breakdown (Better Opportunity, Work Pressure, Salary, etc.).
  3. Box Plot / Bar Chart: Overtime Hours vs Attrition Outcome.
  4. Heatmap: Attrition Rate by Department vs Job Satisfaction Rating.
  5. KPI Cards: Attrition Rate (%), Retention Rate (%), Avg Tenure of Exited Employees.

### Page 5: Compensation Analytics
- **Visuals**:
  1. Column Chart: Salary Band Distribution (`<$50k`, `$50k-$80k`, `$80k-$120k`, `$120k-$160k`, `$160k+`).
  2. Scatter Plot: Salary vs Performance Rating by Department.
  3. Bar Chart: Average Bonus by Job Role.
  4. Line Chart: Overtime Hours & Estimated Overtime Expenditure by Department.
  5. Table: Compensation Benchmark by Designation and Experience Group.

### Page 6: Recruitment Dashboard
- **Visuals**:
  1. Area Chart: Hiring Volume Trend over Time.
  2. Funnel Visual: Recruitment Source Efficiency (LinkedIn, Referral, Agency, Indeed, Campus).
  3. Scatter Plot: Average Hiring Cost vs Retention Rate by Source.
  4. Bar Chart: Average Time-to-Fill (Days) by Job Role.
  5. KPI Cards: Total Hiring Expenditure, Avg Hiring Cost, Top Recruiting Source.

---

## Power BI Advanced Features & Configuration

1. **Bookmarks & Toggle Views**:
   - Page 1 toggle between "Headcount View" and "Payroll View".
   - Page 4 toggle between "Department Breakdown" and "Manager Breakdown".

2. **Custom Tooltips**:
   - Hovering over a Manager in Matrix shows a mini card of Team Attrition % and Overtime Hours.
   - Hovering over a Department bar shows Tenure distribution.

3. **Drill-Through Capabilities**:
   - Right-click any Department bar -> Drill-through to **Employee Directory Page** filtered for that department.

4. **Dynamic Titles & Slicers**:
   - Global Slicers: `Year`, `Department`, `Gender`, `Location`, `Work Mode`.
   - Title updates dynamically using measure `Dynamic Title Department`.

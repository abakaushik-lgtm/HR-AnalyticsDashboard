-- ====================================================================
-- HR Analytics & Workforce Intelligence Platform - 35 Business SQL Queries
-- ====================================================================

-- --------------------------------------------------------------------
-- SECTION 1: CORE WORKFORCE AGGREGATIONS
-- --------------------------------------------------------------------

-- QUERY 1: Total Employee Count
SELECT COUNT(*) AS Total_Employees FROM employees;

-- QUERY 2: Total Active Employees
SELECT COUNT(*) AS Active_Employees FROM employees WHERE Employment_Status = 'Active';

-- QUERY 3: Overall Attrition Rate (%)
SELECT 
    COUNT(*) AS Total_Records,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS Total_Attrited,
    ROUND(AVG(CASE WHEN Attrition = 'Yes' THEN 1.0 ELSE 0.0 END) * 100, 2) AS Attrition_Rate_Pct
FROM employees;

-- QUERY 4: Department-wise Attrition Breakdown
SELECT 
    Department,
    COUNT(*) AS Headcount,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS Attrition_Count,
    ROUND(AVG(CASE WHEN Attrition = 'Yes' THEN 1.0 ELSE 0.0 END) * 100, 2) AS Attrition_Rate_Pct
FROM employees
GROUP BY Department
ORDER BY Attrition_Rate_Pct DESC;

-- QUERY 5: Workforce Gender Ratio & Distribution
SELECT 
    Gender,
    COUNT(*) AS Count,
    ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM employees), 2) AS Percentage
FROM employees
GROUP BY Gender;

-- --------------------------------------------------------------------
-- SECTION 2: COMPENSATION ANALYTICS
-- --------------------------------------------------------------------

-- QUERY 6: Overall Average Salary & Bonus
SELECT 
    ROUND(AVG(Salary), 2) AS Avg_Salary,
    ROUND(AVG(Bonus), 2) AS Avg_Bonus,
    ROUND(AVG(Salary + Bonus), 2) AS Avg_Total_Compensation
FROM employees;

-- QUERY 7: Highest Salary Department (Ranked)
SELECT 
    Department,
    ROUND(AVG(Salary), 2) AS Avg_Salary,
    ROUND(MAX(Salary), 2) AS Max_Salary
FROM employees
GROUP BY Department
ORDER BY Avg_Salary DESC
LIMIT 1;

-- QUERY 8: Lowest Salary Department
SELECT 
    Department,
    ROUND(AVG(Salary), 2) AS Avg_Salary,
    ROUND(MIN(Salary), 2) AS Min_Salary
FROM employees
GROUP BY Department
ORDER BY Avg_Salary ASC
LIMIT 1;

-- QUERY 9: Average Salary by Job Role (Top 10 Paying Roles)
SELECT 
    Job_Role,
    Department,
    ROUND(AVG(Salary), 2) AS Avg_Salary,
    ROUND(AVG(Bonus), 2) AS Avg_Bonus
FROM employees
GROUP BY Job_Role, Department
ORDER BY Avg_Salary DESC
LIMIT 10;

-- QUERY 10: Salary Band Distribution & Attrition Rate
SELECT 
    Salary_Band,
    COUNT(*) AS Employee_Count,
    ROUND(AVG(CASE WHEN Attrition = 'Yes' THEN 1.0 ELSE 0.0 END) * 100, 2) AS Attrition_Rate_Pct
FROM employees
GROUP BY Salary_Band
ORDER BY Employee_Count DESC;

-- --------------------------------------------------------------------
-- SECTION 3: PERFORMANCE & TALENT PIPELINE
-- --------------------------------------------------------------------

-- QUERY 11: Promotion Rate (%) Across Company
SELECT 
    COUNT(*) AS Total_Employees,
    SUM(CASE WHEN Promotion_Status = 'Promoted' THEN 1 ELSE 0 END) AS Promoted_Count,
    ROUND(AVG(CASE WHEN Promotion_Status = 'Promoted' THEN 1.0 ELSE 0.0 END) * 100, 2) AS Promotion_Rate_Pct
FROM employees;

-- QUERY 12: Performance Rating Distribution
SELECT 
    Performance_Rating,
    COUNT(*) AS Count,
    ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM employees), 2) AS Percentage
FROM employees
GROUP BY Performance_Rating
ORDER BY Performance_Rating DESC;

-- QUERY 13: Average Experience by Department & Designation
SELECT 
    Department,
    Designation,
    ROUND(AVG(Experience_Years), 2) AS Avg_Experience_Years,
    ROUND(AVG(Age), 1) AS Avg_Age
FROM employees
GROUP BY Department, Designation
ORDER BY Department, Avg_Experience_Years DESC;

-- QUERY 14: Top 10 Managers by Team Performance Rating
SELECT 
    Manager,
    Department,
    COUNT(*) AS Team_Size,
    ROUND(AVG(Performance_Rating), 2) AS Avg_Team_Performance,
    ROUND(AVG(Job_Satisfaction), 2) AS Avg_Team_Satisfaction
FROM employees
GROUP BY Manager, Department
HAVING COUNT(*) >= 10
ORDER BY Avg_Team_Performance DESC
LIMIT 10;

-- QUERY 15: Promotion Rate vs Performance Rating
SELECT 
    Performance_Rating,
    COUNT(*) AS Total_Employees,
    SUM(CASE WHEN Promotion_Status = 'Promoted' THEN 1 ELSE 0 END) AS Promoted_Employees,
    ROUND(AVG(CASE WHEN Promotion_Status = 'Promoted' THEN 1.0 ELSE 0.0 END) * 100, 2) AS Promotion_Rate_Pct
FROM employees
GROUP BY Performance_Rating
ORDER BY Performance_Rating DESC;

-- --------------------------------------------------------------------
-- SECTION 4: ATTRITION & RETENTION ANALYTICS
-- --------------------------------------------------------------------

-- QUERY 16: Top Reasons for Leaving (Exit Analysis)
SELECT 
    Reason_for_Leaving,
    COUNT(*) AS Exit_Count,
    ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM employees WHERE Attrition = 'Yes'), 2) AS Percentage_of_Exits
FROM employees
WHERE Attrition = 'Yes'
GROUP BY Reason_for_Leaving
ORDER BY Exit_Count DESC;

-- QUERY 17: Attrition by Gender
SELECT 
    Gender,
    COUNT(*) AS Total_Employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS Exits,
    ROUND(AVG(CASE WHEN Attrition = 'Yes' THEN 1.0 ELSE 0.0 END) * 100, 2) AS Attrition_Rate_Pct
FROM employees
GROUP BY Gender;

-- QUERY 18: Employee Retention Rate (%)
SELECT 
    COUNT(*) AS Total_Employees,
    SUM(CASE WHEN Employment_Status = 'Active' THEN 1 ELSE 0 END) AS Retained_Employees,
    ROUND(SUM(CASE WHEN Employment_Status = 'Active' THEN 1.0 ELSE 0.0 END) * 100.0 / COUNT(*), 2) AS Retention_Rate_Pct
FROM employees;

-- QUERY 19: Longest Serving Employees (Top 10 Active Tenure)
SELECT 
    Employee_ID,
    Employee_Name,
    Department,
    Job_Role,
    Joining_Date,
    Tenure_Years
FROM employees
WHERE Employment_Status = 'Active'
ORDER BY Tenure_Years DESC
LIMIT 10;

-- QUERY 20: Attrition by Work Mode (Remote vs Hybrid vs Onsite)
SELECT 
    Work_Mode,
    COUNT(*) AS Total_Employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS Exits,
    ROUND(AVG(CASE WHEN Attrition = 'Yes' THEN 1.0 ELSE 0.0 END) * 100, 2) AS Attrition_Rate_Pct
FROM employees
GROUP BY Work_Mode;

-- --------------------------------------------------------------------
-- SECTION 5: RECRUITMENT SOURCE EFFICIENCY
-- --------------------------------------------------------------------

-- QUERY 21: Recruitment Source Performance & Hire Volume
SELECT 
    Recruitment_Source,
    COUNT(*) AS Hires_Count,
    ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM employees), 2) AS Market_Share_Pct
FROM employees
GROUP BY Recruitment_Source
ORDER BY Hires_Count DESC;

-- QUERY 22: Average Hiring Cost by Recruitment Source
SELECT 
    Recruitment_Source,
    COUNT(*) AS Total_Hires,
    ROUND(AVG(Hiring_Cost), 2) AS Avg_Hiring_Cost,
    ROUND(SUM(Hiring_Cost), 2) AS Total_Hiring_Expenditure
FROM employees
GROUP BY Recruitment_Source
ORDER BY Avg_Hiring_Cost DESC;

-- QUERY 23: Retention Rate by Recruitment Source
SELECT 
    Recruitment_Source,
    COUNT(*) AS Total_Hires,
    SUM(CASE WHEN Attrition = 'No' THEN 1 ELSE 0 END) AS Retained,
    ROUND(AVG(CASE WHEN Attrition = 'No' THEN 1.0 ELSE 0.0 END) * 100, 2) AS Retention_Rate_Pct
FROM employees
GROUP BY Recruitment_Source
ORDER BY Retention_Rate_Pct DESC;

-- QUERY 24: Average Satisfaction & Engagement by Recruitment Source
SELECT 
    Recruitment_Source,
    ROUND(AVG(Job_Satisfaction), 2) AS Avg_Job_Satisfaction,
    ROUND(AVG(Work_Life_Balance), 2) AS Avg_Work_Life_Balance,
    ROUND(AVG(Engagement_Score), 2) AS Avg_Engagement_Score
FROM employees
GROUP BY Recruitment_Source
ORDER BY Avg_Engagement_Score DESC;

-- QUERY 25: Performance vs Salary Correlation Tier
SELECT 
    Performance_Rating,
    ROUND(AVG(Salary), 2) AS Avg_Salary,
    ROUND(AVG(Bonus), 2) AS Avg_Bonus,
    ROUND(AVG(Total_Compensation), 2) AS Avg_Total_Comp
FROM employees
GROUP BY Performance_Rating
ORDER BY Performance_Rating DESC;

-- --------------------------------------------------------------------
-- SECTION 6: ATTENDANCE & LEAVE ANALYTICS
-- --------------------------------------------------------------------

-- QUERY 26: Average Training Hours by Department
SELECT 
    Department,
    ROUND(AVG(Training_Hours), 1) AS Avg_Training_Hours,
    ROUND(AVG(Performance_Rating), 2) AS Avg_Performance
FROM employees
GROUP BY Department
ORDER BY Avg_Training_Hours DESC;

-- QUERY 27: Leave & Absenteeism Analysis by Work Mode
SELECT 
    Work_Mode,
    ROUND(AVG(Absenteeism_Days), 1) AS Avg_Absenteeism_Days,
    ROUND(AVG(Leaves_Taken), 1) AS Avg_Leaves_Taken,
    ROUND(AVG(Overtime_Hours), 1) AS Avg_Overtime_Hours
FROM employees
GROUP BY Work_Mode;

-- QUERY 28: Work Mode Distribution by Department
SELECT 
    Department,
    Work_Mode,
    COUNT(*) AS Headcount
FROM employees
GROUP BY Department, Work_Mode
ORDER BY Department, Headcount DESC;

-- --------------------------------------------------------------------
-- SECTION 7: ADVANCED WINDOW FUNCTIONS & TIME SERIES
-- --------------------------------------------------------------------

-- QUERY 29: Running Total of New Hires Over Time
WITH MonthlyHires AS (
    SELECT 
        STRFTIME('%Y-%m', Joining_Date) AS Joining_YearMonth,
        COUNT(*) AS Monthly_Hires
    FROM employees
    GROUP BY STRFTIME('%Y-%m', Joining_Date)
)
SELECT 
    Joining_YearMonth,
    Monthly_Hires,
    SUM(Monthly_Hires) OVER (ORDER BY Joining_YearMonth ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS Running_Total_Hires
FROM MonthlyHires
ORDER BY Joining_YearMonth;

-- QUERY 30: Department Salary Ranking (DENSE_RANK)
SELECT 
    Department,
    Job_Role,
    ROUND(AVG(Salary), 2) AS Avg_Salary,
    DENSE_RANK() OVER (PARTITION BY Department ORDER BY AVG(Salary) DESC) AS Role_Salary_Rank
FROM employees
GROUP BY Department, Job_Role;

-- QUERY 31: Percent Contribution of Department Salary to Total Payroll
SELECT 
    Department,
    SUM(Salary) AS Dept_Payroll,
    ROUND(SUM(Salary) * 100.0 / SUM(SUM(Salary)) OVER (), 2) AS Payroll_Contribution_Pct
FROM employees
GROUP BY Department
ORDER BY Dept_Payroll DESC;

-- QUERY 32: Year-over-Year (YoY) Hiring Trend & Growth (LAG Window Function)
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
    ROUND((Hires_Count - LAG(Hires_Count, 1) OVER (ORDER BY Joining_Year)) * 100.0 / NULLIF(LAG(Hires_Count, 1) OVER (ORDER BY Joining_Year), 0), 2) AS YoY_Growth_Pct
FROM AnnualHires
ORDER BY Joining_Year;

-- --------------------------------------------------------------------
-- SECTION 8: ADVANCED CTEs & HIGH-VALUE INSIGHTS
-- --------------------------------------------------------------------

-- QUERY 33: CTE Multi-Tier Attrition Risk Profiling
WITH AttritionRiskProfile AS (
    SELECT 
        Employee_ID,
        Employee_Name,
        Department,
        Job_Satisfaction,
        Work_Life_Balance,
        Overtime_Hours,
        Performance_Rating,
        CASE 
            WHEN Job_Satisfaction <= 2 AND Work_Life_Balance <= 2 AND Overtime_Hours > 50 THEN 'High Risk'
            WHEN Job_Satisfaction <= 2 OR Work_Life_Balance <= 2 OR Overtime_Hours > 40 THEN 'Medium Risk'
            ELSE 'Low Risk'
        END AS Risk_Category
    FROM employees
    WHERE Employment_Status = 'Active'
)
SELECT 
    Risk_Category,
    COUNT(*) AS Employee_Count,
    ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM AttritionRiskProfile), 2) AS Risk_Distribution_Pct
FROM AttritionRiskProfile
GROUP BY Risk_Category
ORDER BY Employee_Count DESC;

-- QUERY 34: CTE High Hiring Cost vs High Turnover Source Matrix
WITH SourceMetrics AS (
    SELECT 
        Recruitment_Source,
        COUNT(*) AS Total_Hires,
        AVG(Hiring_Cost) AS Avg_Cost,
        AVG(CASE WHEN Attrition = 'Yes' THEN 1.0 ELSE 0.0 END) * 100 AS Attrition_Rate
    FROM employees
    GROUP BY Recruitment_Source
)
SELECT 
    Recruitment_Source,
    Total_Hires,
    ROUND(Avg_Cost, 2) AS Avg_Cost_Per_Hire,
    ROUND(Attrition_Rate, 2) AS Attrition_Rate_Pct,
    CASE 
        WHEN Avg_Cost > 6000 AND Attrition_Rate > 15 THEN 'High Cost & High Attrition'
        WHEN Avg_Cost > 6000 THEN 'High Cost Only'
        WHEN Attrition_Rate > 15 THEN 'High Attrition Only'
        ELSE 'Optimal Efficiency'
    END AS Efficiency_Rating
FROM SourceMetrics
ORDER BY Avg_Cost_Per_Hire DESC;

-- QUERY 35: Querying Executive KPI View (Stored View Verification)
SELECT * FROM vw_executive_kpis;

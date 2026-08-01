-- ====================================================================
-- HR Analytics & Workforce Intelligence Platform - Schema & Views Definition
-- Compatible with SQLite, PostgreSQL, Snowflake, and SQL Server
-- ====================================================================

-- 1. Create Employees Table Schema if not exists
CREATE TABLE IF NOT EXISTS employees (
    Employee_ID VARCHAR(20) PRIMARY KEY,
    Employee_Name VARCHAR(100) NOT NULL,
    Gender VARCHAR(20),
    Age INT,
    Department VARCHAR(50),
    Job_Role VARCHAR(50),
    Designation VARCHAR(50),
    Education VARCHAR(50),
    Experience_Years INT,
    Joining_Date DATE,
    Exit_Date DATE,
    Employment_Status VARCHAR(20),
    Manager VARCHAR(100),
    Location VARCHAR(50),
    Office VARCHAR(50),
    Work_Mode VARCHAR(20),
    Salary DECIMAL(12, 2),
    Bonus DECIMAL(12, 2),
    Overtime_Hours INT,
    Training_Hours INT,
    Performance_Rating INT,
    Promotion_Status VARCHAR(20),
    Attrition VARCHAR(5),
    Reason_for_Leaving VARCHAR(100),
    Job_Satisfaction INT,
    Work_Life_Balance INT,
    Absenteeism_Days INT,
    Leaves_Taken INT,
    Recruitment_Source VARCHAR(50),
    Hiring_Cost DECIMAL(10, 2),
    Hiring_Date DATE,
    Employee_Type VARCHAR(20),
    Engagement_Score INT,
    -- Engineered Fields
    Tenure_Years DECIMAL(5, 2),
    Salary_Band VARCHAR(30),
    Age_Group VARCHAR(20),
    Experience_Group VARCHAR(30),
    Total_Compensation DECIMAL(12, 2),
    Attrition_Flag INT
);

-- 2. Performance Indexes for Query Optimization
CREATE INDEX IF NOT EXISTS idx_emp_dept ON employees(Department);
CREATE INDEX IF NOT EXISTS idx_emp_attrition ON employees(Attrition);
CREATE INDEX IF NOT EXISTS idx_emp_joining ON employees(Joining_Date);
CREATE INDEX IF NOT EXISTS idx_emp_manager ON employees(Manager);
CREATE INDEX IF NOT EXISTS idx_emp_location ON employees(Location);

-- 3. Executive KPI Dashboard View
DROP VIEW IF EXISTS vw_executive_kpis;

CREATE VIEW vw_executive_kpis AS
SELECT
    COUNT(*) AS Total_Employees,
    SUM(CASE WHEN Employment_Status = 'Active' THEN 1 ELSE 0 END) AS Active_Employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS Attrited_Employees,
    ROUND(AVG(CASE WHEN Attrition = 'Yes' THEN 1.0 ELSE 0.0 END) * 100, 2) AS Attrition_Rate_Pct,
    ROUND(AVG(Salary), 2) AS Avg_Salary,
    ROUND(AVG(Bonus), 2) AS Avg_Bonus,
    ROUND(AVG(Experience_Years), 2) AS Avg_Experience_Years,
    ROUND(AVG(Job_Satisfaction), 2) AS Avg_Satisfaction_Score,
    ROUND(AVG(Performance_Rating), 2) AS Avg_Performance_Rating,
    ROUND(AVG(Hiring_Cost), 2) AS Avg_Hiring_Cost,
    ROUND(AVG(CASE WHEN Promotion_Status = 'Promoted' THEN 1.0 ELSE 0.0 END) * 100, 2) AS Promotion_Rate_Pct
FROM employees;

-- 4. Department Performance & Attrition View
DROP VIEW IF EXISTS vw_department_summary;

CREATE VIEW vw_department_summary AS
SELECT
    Department,
    COUNT(*) AS Headcount,
    SUM(CASE WHEN Employment_Status = 'Active' THEN 1 ELSE 0 END) AS Active_Headcount,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS Exits,
    ROUND(AVG(CASE WHEN Attrition = 'Yes' THEN 1.0 ELSE 0.0 END) * 100, 2) AS Attrition_Rate_Pct,
    ROUND(AVG(Salary), 2) AS Avg_Salary,
    ROUND(AVG(Performance_Rating), 2) AS Avg_Performance,
    ROUND(AVG(Engagement_Score), 2) AS Avg_Engagement_Score,
    SUM(Salary + Bonus) AS Total_Payroll_Budget
FROM employees
GROUP BY Department;

-- 5. Manager Attrition & Team Quality View
DROP VIEW IF EXISTS vw_manager_scorecard;

CREATE VIEW vw_manager_scorecard AS
SELECT
    Manager,
    Department,
    COUNT(*) AS Team_Size,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS Team_Exits,
    ROUND(AVG(CASE WHEN Attrition = 'Yes' THEN 1.0 ELSE 0.0 END) * 100, 2) AS Team_Attrition_Rate_Pct,
    ROUND(AVG(Performance_Rating), 2) AS Avg_Team_Performance,
    ROUND(AVG(Job_Satisfaction), 2) AS Avg_Team_Satisfaction,
    ROUND(AVG(Overtime_Hours), 1) AS Avg_Team_Overtime_Hours
FROM employees
GROUP BY Manager, Department;

import os
import random
import numpy as np
import pandas as pd
from datetime import datetime, timedelta

def generate_hr_dataset(num_records=15000, seed=42):
    """
    Generates a realistic enterprise HR dataset with 15,000+ employee records.
    Incorporate realistic statistical distributions, correlations, and business logic.
    """
    np.random.seed(seed)
    random.seed(seed)
    
    first_names_m = ["James", "John", "Robert", "Michael", "William", "David", "Richard", "Joseph", "Thomas", "Charles",
                     "Christopher", "Daniel", "Matthew", "Anthony", "Mark", "Donald", "Steven", "Paul", "Andrew", "Joshua",
                     "Kenneth", "Kevin", "Brian", "George", "Timothy", "Ronald", "Edward", "Jason", "Jeffrey", "Ryan",
                     "Jacob", "Gary", "Nicholas", "Eric", "Jonathan", "Stephen", "Larry", "Justin", "Scott", "Brandon",
                     "Benjamin", "Samuel", "Gregory", "Alexander", "Frank", "Patrick", "Raymond", "Jack", "Dennis", "Jerry"]
                     
    first_names_f = ["Mary", "Patricia", "Jennifer", "Linda", "Elizabeth", "Barbara", "Susan", "Jessica", "Sarah", "Karen",
                     "Lisa", "Nancy", "Betty", "Sandra", "Margaret", "Ashley", "Kimberly", "Emily", "Donna", "Michelle",
                     "Carol", "Amanda", "Dorothy", "Melissa", "Deborah", "Stephanie", "Rebecca", "Sharon", "Laura", "Cynthia",
                     "Kathleen", "Amy", "Shirley", "Angela", "Helen", "Anna", "Brenda", "Pamela", "Nicole", "Emma",
                     "Samantha", "Katherine", "Christine", "Debra", "Rachel", "Carolyn", "Janet", "Catherine", "Maria", "Heather"]
                     
    first_names_nb = ["Alex", "Jordan", "Taylor", "Morgan", "Sam", "Chris", "Pat", "Riley", "Casey", "Dakota",
                      "Avery", "Reese", "Quinn", "Skyler", "Rowan", "Finley", "Emerson", "Hayden", "Logan", "Peyton"]
                     
    last_names = ["Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Miller", "Davis", "Rodriguez", "Martinez",
                  "Hernandez", "Lopez", "Gonzalez", "Wilson", "Anderson", "Thomas", "Taylor", "Moore", "Jackson", "Martin",
                  "Lee", "Perez", "Thompson", "White", "Harris", "Sanchez", "Clark", "Ramirez", "Lewis", "Robinson",
                  "Walker", "Young", "Allen", "King", "Wright", "Scott", "Torres", "Nguyen", "Hill", "Flores",
                  "Green", "Adams", "Nelson", "Baker", "Hall", "Rivera", "Campbell", "Mitchell", "Carter", "Roberts"]

    departments = ["Engineering", "Sales", "Marketing", "Human Resources", "Finance", "Operations", "Product", "Customer Support"]
    dept_weights = [0.28, 0.20, 0.12, 0.08, 0.10, 0.10, 0.07, 0.05]

    job_roles_by_dept = {
        "Engineering": ["Software Engineer", "Senior Developer", "DevOps Engineer", "QA Engineer", "Data Scientist", "Engineering Manager"],
        "Sales": ["Sales Representative", "Account Executive", "Sales Manager", "Business Development Executive", "Enterprise Rep"],
        "Marketing": ["Marketing Specialist", "SEO Analyst", "Content Lead", "Marketing Manager", "Brand Strategist"],
        "Human Resources": ["HR Coordinator", "Talent Acquisition Specialist", "HR Generalist", "HR Business Partner", "HR Manager"],
        "Finance": ["Financial Analyst", "Accountant", "Finance Manager", "Payroll Specialist", "Senior Auditor"],
        "Operations": ["Operations Specialist", "Supply Chain Analyst", "Operations Manager", "Logistics Coordinator"],
        "Product": ["Product Manager", "UX/UI Designer", "Product Owner", "Senior Product Manager"],
        "Customer Support": ["Support Specialist", "Customer Success Manager", "Support Lead", "Technical Support Engineer"]
    }

    designations = ["Associate", "Senior", "Lead", "Manager", "Director", "Vice President"]
    education_levels = ["Bachelor's", "Master's", "PhD", "High School", "Associate Degree"]
    education_weights = [0.55, 0.30, 0.05, 0.04, 0.06]

    locations = ["New York", "San Francisco", "Austin", "London", "Berlin", "Singapore", "Tokyo", "Toronto", "Chicago", "Bangalore"]
    loc_weights = [0.20, 0.18, 0.15, 0.12, 0.08, 0.07, 0.05, 0.05, 0.05, 0.05]

    offices = ["HQ Tower A", "Innovation Hub", "Tech Park B", "Finance Plaza", "European HQ", "Asia Pacific Hub"]
    work_modes = ["Remote", "Hybrid", "Onsite"]
    work_mode_weights = [0.30, 0.50, 0.20]

    managers_by_dept = {
        "Engineering": ["Sarah Connor", "Michael Scott", "David Brent", "Robert Vance", "Linus Torvalds"],
        "Sales": ["Dwight Schrute", "Jordan Belfort", "Blake Baldwin", "Jim Halpert"],
        "Marketing": ["Don Draper", "Peggy Olson", "Andy Bernard", "Ryan Howard"],
        "Human Resources": ["Toby Flenderson", "Holly Flax", "Pam Beesly"],
        "Finance": ["Angela Martin", "Oscar Martinez", "Kevin Malone"],
        "Operations": ["Darryl Philbin", "Phyllis Vance", "Stanley Hudson"],
        "Product": ["Steve Jobs", "Marissa Mayer", "Satya Nadella"],
        "Customer Support": ["Kelly Kapoor", "Erin Hannon", "Phyllis Lapin"]
    }

    recruitment_sources = ["LinkedIn", "Company Career Portal", "Agency", "Referral", "Campus Placement", "Indeed"]
    recruitment_weights = [0.35, 0.25, 0.15, 0.12, 0.08, 0.05]

    employee_types = ["Full-Time", "Contract", "Part-Time"]
    employee_type_weights = [0.88, 0.08, 0.04]

    reasons_for_leaving = [
        "Better Opportunity", "Salary Package", "Work Pressure", 
        "Lack of Growth", "Commute", "Relocation", "Retirement", "Health Reasons"
    ]
    reason_weights = [0.32, 0.25, 0.18, 0.12, 0.05, 0.04, 0.02, 0.02]

    start_date = datetime(2015, 1, 1)
    end_date = datetime(2026, 6, 30)
    total_days = (end_date - start_date).days

    records = []

    for i in range(1, num_records + 1):
        emp_id = f"EMP-{10000 + i}"
        
        # Gender
        gender = np.random.choice(["Male", "Female", "Non-Binary"], p=[0.52, 0.45, 0.03])
        if gender == "Male":
            fname = random.choice(first_names_m)
        elif gender == "Female":
            fname = random.choice(first_names_f)
        else:
            fname = random.choice(first_names_nb)
        lname = random.choice(last_names)
        emp_name = f"{fname} {lname}"

        # Age & Experience
        age = int(np.clip(np.random.normal(36, 9), 21, 64))
        max_possible_exp = max(0, age - 21)
        exp_years = int(np.clip(np.random.normal(max_possible_exp * 0.6, 4), 0, max_possible_exp))

        # Department & Role
        dept = np.random.choice(departments, p=dept_weights)
        role = random.choice(job_roles_by_dept[dept])
        manager = random.choice(managers_by_dept[dept])

        # Designation based on Experience
        if exp_years < 2:
            designation = "Associate"
        elif exp_years < 6:
            designation = np.random.choice(["Associate", "Senior"], p=[0.3, 0.7])
        elif exp_years < 10:
            designation = np.random.choice(["Senior", "Lead", "Manager"], p=[0.4, 0.4, 0.2])
        elif exp_years < 16:
            designation = np.random.choice(["Lead", "Manager", "Director"], p=[0.3, 0.5, 0.2])
        else:
            designation = np.random.choice(["Manager", "Director", "Vice President"], p=[0.4, 0.4, 0.2])

        education = np.random.choice(education_levels, p=education_weights)
        location = np.random.choice(locations, p=loc_weights)
        office = random.choice(offices)
        work_mode = np.random.choice(work_modes, p=work_mode_weights)
        recruitment_source = np.random.choice(recruitment_sources, p=recruitment_weights)
        emp_type = np.random.choice(employee_types, p=employee_type_weights)

        # Salary Logic (Base salary by Dept and Designation + Experience)
        base_salary_map = {
            "Engineering": 75000, "Product": 72000, "Finance": 65000, "Marketing": 58000,
            "Sales": 55000, "Operations": 52000, "Human Resources": 50000, "Customer Support": 42000
        }
        desig_multiplier = {
            "Associate": 1.0, "Senior": 1.4, "Lead": 1.8, "Manager": 2.2, "Director": 3.0, "Vice President": 4.2
        }

        base = base_salary_map[dept] * desig_multiplier[designation]
        exp_bonus = exp_years * 1800
        noise = np.random.normal(0, 5000)
        salary = float(round(max(38000, base + exp_bonus + noise), -2))

        # Bonus
        bonus = float(round(salary * np.random.uniform(0.05, 0.25), -2))

        # Dates
        days_offset = random.randint(0, total_days)
        joining_dt = start_date + timedelta(days=days_offset)
        hiring_dt = joining_dt - timedelta(days=random.randint(14, 45))
        
        # Hiring Cost
        hiring_cost_map = {
            "Agency": random.randint(8000, 15000),
            "Referral": random.randint(2000, 5000),
            "LinkedIn": random.randint(3000, 7000),
            "Company Career Portal": random.randint(1000, 3000),
            "Indeed": random.randint(1500, 4000),
            "Campus Placement": random.randint(1200, 3500)
        }
        hiring_cost = float(hiring_cost_map[recruitment_source])

        # Performance & Engagement
        job_sat = int(np.clip(np.random.normal(3.4, 1.1), 1, 5))
        wl_balance = int(np.clip(np.random.normal(3.3, 1.1), 1, 5))
        perf_rating = int(np.clip(np.random.normal(3.2, 0.9), 1, 5))
        engagement_score = int(np.clip(job_sat * 12 + wl_balance * 8 + np.random.normal(0, 5), 40, 100))

        overtime_hours = int(np.clip(np.random.exponential(25 if wl_balance <= 2 else 10), 0, 140))
        training_hours = int(np.clip(np.random.normal(35, 12), 8, 120))
        absenteeism_days = int(np.clip(np.random.exponential(4 if job_sat <= 2 else 2), 0, 28))
        leaves_taken = int(np.clip(np.random.normal(14, 4), 3, 30))

        # Attrition Probability Model (Realistic Risk Drivers)
        # High overtime, low satisfaction, low WLB, low pay relative to desig increase attrition prob
        attrition_score = 0.12 # Base rate (~12-15%)
        if job_sat <= 2: attrition_score += 0.25
        if wl_balance <= 2: attrition_score += 0.18
        if overtime_hours > 60: attrition_score += 0.15
        if perf_rating == 1: attrition_score += 0.20
        if perf_rating >= 4 and salary < base: attrition_score += 0.15
        if exp_years > 3 and designation == "Associate": attrition_score += 0.12

        is_attrited = np.random.rand() < attrition_score

        if is_attrited:
            attrition = "Yes"
            emp_status = np.random.choice(["Resigned", "Terminated"], p=[0.85, 0.15])
            max_exit_days = (end_date - joining_dt).days
            if max_exit_days > 60:
                exit_dt = joining_dt + timedelta(days=random.randint(60, max_exit_days))
            else:
                exit_dt = joining_dt + timedelta(days=30)
            exit_date_str = exit_dt.strftime("%Y-%m-%d")
            reason_leaving = np.random.choice(reasons_for_leaving, p=reason_weights)
        else:
            attrition = "No"
            emp_status = "Active"
            exit_date_str = None
            reason_leaving = "N/A"

        # Promotion Status
        if exp_years >= 2 and perf_rating >= 4 and random.random() > 0.45:
            promo_status = "Promoted"
        else:
            promo_status = "Not Promoted"

        records.append({
            "Employee_ID": emp_id,
            "Employee_Name": emp_name,
            "Gender": gender,
            "Age": age,
            "Department": dept,
            "Job_Role": role,
            "Designation": designation,
            "Education": education,
            "Experience_Years": exp_years,
            "Joining_Date": joining_dt.strftime("%Y-%m-%d"),
            "Exit_Date": exit_date_str,
            "Employment_Status": emp_status,
            "Manager": manager,
            "Location": location,
            "Office": office,
            "Work_Mode": work_mode,
            "Salary": salary,
            "Bonus": bonus,
            "Overtime_Hours": overtime_hours,
            "Training_Hours": training_hours,
            "Performance_Rating": perf_rating,
            "Promotion_Status": promo_status,
            "Attrition": attrition,
            "Reason_for_Leaving": reason_leaving,
            "Job_Satisfaction": job_sat,
            "Work_Life_Balance": wl_balance,
            "Absenteeism_Days": absenteeism_days,
            "Leaves_Taken": leaves_taken,
            "Recruitment_Source": recruitment_source,
            "Hiring_Cost": hiring_cost,
            "Hiring_Date": hiring_dt.strftime("%Y-%m-%d"),
            "Employee_Type": emp_type,
            "Engagement_Score": engagement_score
        })

    df = pd.DataFrame(records)
    return df

if __name__ == "__main__":
    os.makedirs("data/raw", exist_ok=True)
    df = generate_hr_dataset(15000)
    raw_path = "data/raw/raw_hr_dataset.csv"
    df.to_csv(raw_path, index=False)
    print(f"Generated {len(df)} records in {raw_path}")

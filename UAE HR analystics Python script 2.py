#!/usr/bin/env python
# coding: utf-8

# In[1]:


get_ipython().system('pip install faker pandas openpyxl')


# In[2]:


import pandas as pd
import random
from faker import Faker

fake = Faker()

nationalities = [
    "Emirati", "Indian", "Pakistani", "Filipino",
    "Egyptian", "Bangladeshi", "Sri Lankan",
    "Jordanian", "Nepalese", "British"
]

emirates = [
    "Dubai", "Abu Dhabi", "Sharjah", "Ajman",
    "Ras Al Khaimah", "Fujairah",
    "Umm Al Quwain", "Al Ain"
]

employment_status = ["Active", "Active", "Active", "Resigned"]
visa_types = ["Employment Visa", "Golden Visa", "Residence Visa"]

employees = []

for i in range(1, 501):

    gender = random.choice(["Male", "Female"])

    employees.append({
        "Employee_ID": i,
        "First_Name": fake.first_name_male() if gender == "Male" else fake.first_name_female(),
        "Last_Name": fake.last_name(),
        "Gender": gender,
        "Nationality": random.choice(nationalities),
        "Emirate": random.choice(emirates),
        "Date_of_Birth": fake.date_between(start_date="-45y", end_date="-21y"),
        "Hire_Date": fake.date_between(start_date="-10y", end_date="today"),
        "Department_ID": random.randint(101,110),
        "Job_ID": random.randint(201,225),
        "Employment_Status": random.choice(employment_status),
        "Visa_Type": random.choice(visa_types),
        "Email": fake.email(),
        "Phone": "+9715" + str(random.randint(10000000,99999999))
    })

df = pd.DataFrame(employees)

df.to_csv("Employees.csv", index=False)

print("Employees.csv created successfully!")

df.head()


# In[3]:


import os

print(os.getcwd())


# In[4]:


import os

os.listdir()


# In[5]:


import pandas as pd
import random
from faker import Faker

fake = Faker()


# In[6]:


import pandas as pd
import random
from faker import Faker

fake = Faker()

companies = [
    "Emirates NBD",
    "Etisalat by e&",
    "Emaar",
    "ADNOC",
    "DEWA",
    "Dubai Airports",
    "Emirates Airline"
]

departments = [
    "HR",
    "Finance",
    "IT",
    "Operations",
    "Sales",
    "Marketing",
    "Customer Service"
]

cities = [
    "Dubai",
    "Abu Dhabi",
    "Sharjah",
    "Ajman",
    "Ras Al Khaimah",
    "Fujairah",
    "Al Ain"
]

nationalities = [
    "UAE",
    "India",
    "Pakistan",
    "Philippines",
    "Egypt",
    "Bangladesh",
    "Nepal",
    "Sri Lanka"
]

employment_type = [
    "Full-Time",
    "Contract",
    "Part-Time"
]

gender = ["Male", "Female"]

employees = []

for i in range(1001, 2001):

    employees.append({
        "Employee_ID": i,
        "First_Name": fake.first_name(),
        "Last_Name": fake.last_name(),
        "Gender": random.choice(gender),
        "Date_of_Birth": fake.date_of_birth(minimum_age=21, maximum_age=60),
        "Hire_Date": fake.date_between(start_date='-10y', end_date='today'),
        "Company": random.choice(companies),
        "Department": random.choice(departments),
        "City": random.choice(cities),
        "Nationality": random.choice(nationalities),
        "Employment_Type": random.choice(employment_type),
        "Salary_AED": random.randint(4000,35000),
        "Performance_Score": random.randint(1,5),
        "Status": random.choice(["Active","Active","Active","Resigned"]),
        "Email": fake.email()
    })

employees_df = pd.DataFrame(employees)

employees_df.head()


# In[7]:


employees_df.to_csv("Employees.csv", index=False)

print("Employees.csv created successfully!")


# In[8]:


departments = pd.DataFrame({

    "Department_ID":[101,102,103,104,105,106,107],

    "Department_Name":[
        "HR",
        "Finance",
        "IT",
        "Operations",
        "Sales",
        "Marketing",
        "Customer Service"
    ],

    "Manager_Name":[
        "Ahmed Khan",
        "Sarah Thomas",
        "Mohammed Ali",
        "Fatima Noor",
        "John David",
        "Priya Nair",
        "Ali Hassan"
    ]
})

departments


# In[9]:


departments.to_csv("Departments.csv", index=False)

print("Departments.csv created successfully!")


# In[10]:


import pandas as pd
import random
from datetime import datetime

attendance = []

# Load Employees.csv
employees = pd.read_csv("Employees.csv")

dates = pd.date_range("2025-01-01", "2025-12-31")

status_list = [
    "Present",
    "Present",
    "Present",
    "Present",
    "Present",
    "Work From Home",
    "Leave",
    "Absent"
]

for _, emp in employees.iterrows():

    for d in dates:

        attendance.append({
            "Attendance_ID": len(attendance) + 1,
            "Employee_ID": emp["Employee_ID"],
            "Date": d.date(),
            "Status": random.choice(status_list)
        })

attendance_df = pd.DataFrame(attendance)

attendance_df.head()


# In[11]:


attendance_df.to_csv("Attendance.csv", index=False)

print("Attendance.csv created successfully!")


# In[12]:


import pandas as pd

departments = pd.DataFrame({
    "Department_ID": [101,102,103,104,105,106,107,108],
    "Department_Name": [
        "Sales",
        "Marketing",
        "Finance",
        "Human Resources",
        "Operations",
        "Information Technology",
        "Customer Service",
        "Logistics"
    ]
})

departments.to_csv("Departments.csv", index=False)

print(departments)
print("\nDepartments.csv created successfully!")


# In[13]:


import pandas as pd

locations = pd.DataFrame({
    "Location_ID": [1,2,3,4,5,6,7],
    "City": [
        "Dubai",
        "Abu Dhabi",
        "Sharjah",
        "Ajman",
        "Ras Al Khaimah",
        "Fujairah",
        "Al Ain"
    ],
    "Office_Name": [
        "Dubai Head Office",
        "Abu Dhabi Branch",
        "Sharjah Branch",
        "Ajman Branch",
        "RAK Branch",
        "Fujairah Branch",
        "Al Ain Branch"
    ]
})

locations.to_csv("Locations.csv", index=False)

print(locations)
print("\nLocations.csv created successfully!")


# In[14]:


import pandas as pd
import random

employees = pd.read_csv("Employees.csv")

payroll = []

for _, emp in employees.iterrows():

    basic = random.randint(4000, 25000)
    housing = round(basic * 0.30, 2)
    transport = random.randint(500, 3000)
    bonus = random.randint(0, 5000)

    payroll.append({
        "Payroll_ID": len(payroll)+1,
        "Employee_ID": emp["Employee_ID"],
        "Basic_Salary": basic,
        "Housing_Allowance": housing,
        "Transport_Allowance": transport,
        "Bonus": bonus,
        "Total_Salary": basic + housing + transport + bonus
    })

payroll_df = pd.DataFrame(payroll)

payroll_df.to_csv("Payroll.csv", index=False)

print(payroll_df.head())
print("\nPayroll.csv created successfully!")


# In[15]:


import pandas as pd
import random

employees = pd.read_csv("Employees.csv")

performance = []

for _, emp in employees.iterrows():

    performance.append({
        "Performance_ID": len(performance)+1,
        "Employee_ID": emp["Employee_ID"],
        "Review_Year": 2025,
        "Quarter": random.choice(["Q1","Q2","Q3","Q4"]),
        "Performance_Rating": random.randint(1,5),
        "KPI_Score": random.randint(60,100),
        "Promotion_Eligible": random.choice(["Yes","No"])
    })

performance_df = pd.DataFrame(performance)

performance_df.to_csv("Performance.csv", index=False)

print(performance_df.head())
print("Performance.csv created successfully!")


# In[16]:


import pandas as pd
import random

employees = pd.read_csv("Employees.csv")

leave_types = [
    "Annual Leave",
    "Sick Leave",
    "Emergency Leave",
    "Maternity Leave",
    "Paternity Leave"
]

leave_records = []

for i in range(1,801):

    emp = employees.sample(1).iloc[0]

    leave_records.append({
        "Leave_ID": i,
        "Employee_ID": emp["Employee_ID"],
        "Leave_Type": random.choice(leave_types),
        "Leave_Days": random.randint(1,30),
        "Approval_Status": random.choice(["Approved","Approved","Pending","Rejected"])
    })

leave_df = pd.DataFrame(leave_records)

leave_df.to_csv("Leave_Records.csv", index=False)

print(leave_df.head())
print("Leave_Records.csv created successfully!")


# In[17]:


import pandas as pd
import random

employees = pd.read_csv("Employees.csv")

courses = [
    "Power BI",
    "Python",
    "SQL",
    "Excel",
    "Leadership",
    "Cyber Security",
    "Communication Skills",
    "Project Management"
]

training = []

for i in range(1,1501):

    emp = employees.sample(1).iloc[0]

    training.append({
        "Training_ID": i,
        "Employee_ID": emp["Employee_ID"],
        "Course_Name": random.choice(courses),
        "Completion_Status": random.choice(["Completed","Completed","In Progress"]),
        "Score": random.randint(60,100)
    })

training_df = pd.DataFrame(training)

training_df.to_csv("Training.csv", index=False)

print(training_df.head())
print("Training.csv created successfully!")


# In[18]:


import pandas as pd
import random

employees = pd.read_csv("Employees.csv")

reasons = [
    "Career Growth",
    "Higher Salary",
    "Relocation",
    "Personal Reasons",
    "Higher Education",
    "Retirement"
]

attrition = []

resigned = employees[employees["Status"]=="Resigned"]

for i, (_, emp) in enumerate(resigned.iterrows(), start=1):

    attrition.append({
        "Attrition_ID": i,
        "Employee_ID": emp["Employee_ID"],
        "Exit_Reason": random.choice(reasons),
        "Exit_Year": 2025
    })

attrition_df = pd.DataFrame(attrition)

attrition_df.to_csv("Attrition.csv", index=False)

print(attrition_df.head())
print("Attrition.csv created successfully!")


# In[19]:


pip install pandas faker openpyxl


# In[20]:


import pandas as pd

departments = [
    [101, "Human Resources", "Sarah Ahmed"],
    [102, "Information Technology", "Mohammed Khan"],
    [103, "Finance", "Aisha Ali"],
    [104, "Sales", "Omar Hassan"],
    [105, "Marketing", "Fatima Noor"],
    [106, "Operations", "Ahmed Rashid"],
    [107, "Customer Support", "Layla Ibrahim"],
    [108, "Procurement", "Yousef Salem"],
    [109, "Legal", "Nadia Karim"],
    [110, "Administration", "Hassan Abdullah"]
]

df = pd.DataFrame(
    departments,
    columns=["Department_ID", "Department_Name", "Manager_Name"]
)

df.to_csv("departments.csv", index=False)

print("departments.csv created successfully!")
df


# In[21]:


import pandas as pd

jobs = [
    [201, "Data Analyst", "Junior", "Full-Time"],
    [202, "Data Analyst", "Senior", "Full-Time"],
    [203, "HR Executive", "Junior", "Full-Time"],
    [204, "HR Manager", "Senior", "Full-Time"],
    [205, "Software Engineer", "Junior", "Full-Time"],
    [206, "Software Engineer", "Senior", "Full-Time"],
    [207, "Business Analyst", "Junior", "Full-Time"],
    [208, "Business Analyst", "Senior", "Full-Time"],
    [209, "Accountant", "Junior", "Full-Time"],
    [210, "Finance Manager", "Senior", "Full-Time"],
    [211, "Sales Executive", "Junior", "Full-Time"],
    [212, "Sales Manager", "Senior", "Full-Time"],
    [213, "Marketing Executive", "Junior", "Full-Time"],
    [214, "Marketing Manager", "Senior", "Full-Time"],
    [215, "Customer Support Executive", "Junior", "Full-Time"],
    [216, "Customer Support Manager", "Senior", "Full-Time"],
    [217, "Procurement Officer", "Junior", "Full-Time"],
    [218, "Procurement Manager", "Senior", "Full-Time"],
    [219, "Legal Advisor", "Senior", "Full-Time"],
    [220, "Administrative Assistant", "Junior", "Full-Time"],
    [221, "Project Manager", "Senior", "Full-Time"],
    [222, "UI/UX Designer", "Junior", "Full-Time"],
    [223, "Cyber Security Analyst", "Senior", "Full-Time"],
    [224, "Cloud Engineer", "Senior", "Full-Time"],
    [225, "AI Engineer", "Senior", "Full-Time"]
]

df = pd.DataFrame(
    jobs,
    columns=["Job_ID", "Job_Title", "Job_Level", "Employment_Type"]
)

df.to_csv("jobs.csv", index=False)

print("jobs.csv created successfully!")
df.head()


# In[22]:


import pandas as pd

locations = [
    [301, "Dubai", "Dubai", "United Arab Emirates"],
    [302, "Abu Dhabi", "Abu Dhabi", "United Arab Emirates"],
    [303, "Sharjah", "Sharjah", "United Arab Emirates"],
    [304, "Ajman", "Ajman", "United Arab Emirates"],
    [305, "Ras Al Khaimah", "Ras Al Khaimah", "United Arab Emirates"],
    [306, "Fujairah", "Fujairah", "United Arab Emirates"],
    [307, "Umm Al Quwain", "Umm Al Quwain", "United Arab Emirates"],
    [308, "Al Ain", "Abu Dhabi", "United Arab Emirates"],
    [309, "Dibba", "Fujairah", "United Arab Emirates"],
    [310, "Khor Fakkan", "Sharjah", "United Arab Emirates"]
]

df = pd.DataFrame(
    locations,
    columns=[
        "Location_ID",
        "City",
        "Emirate",
        "Country"
    ]
)

df.to_csv("locations.csv", index=False)

print("locations.csv created successfully!")
df


# In[23]:


import pandas as pd
import random
from faker import Faker

fake = Faker()

nationalities = [
    "Emirati","Indian","Pakistani","Filipino","Egyptian",
    "Bangladeshi","Sri Lankan","Jordanian","Nepalese","British"
]

employment_status = ["Active","Active","Active","Resigned"]

visa_types = [
    "Employment Visa",
    "Golden Visa",
    "Residence Visa"
]

employees = []

for i in range(1001,2001):

    gender = random.choice(["Male","Female"])

    employees.append({

        "Employee_ID": i,

        "First_Name": fake.first_name_male() if gender=="Male"
                      else fake.first_name_female(),

        "Last_Name": fake.last_name(),

        "Gender": gender,

        "Date_of_Birth": fake.date_between(
            start_date="-45y",
            end_date="-21y"
        ),

        "Hire_Date": fake.date_between(
            start_date="-10y",
            end_date="today"
        ),

        "Department_ID": random.randint(101,110),

        "Job_ID": random.randint(201,225),

        "Location_ID": random.randint(301,310),

        "Nationality": random.choice(nationalities),

        "Employment_Status": random.choice(employment_status),

        "Visa_Type": random.choice(visa_types),

        "Salary_AED": random.randint(4500,35000),

        "Email": fake.email(),

        "Phone": "+9715" + str(random.randint(10000000,99999999))
    })

employees_df = pd.DataFrame(employees)

employees_df.to_csv("employees.csv", index=False)

print("employees.csv created successfully!")

employees_df.head()


# In[24]:


import pandas as pd
import random

# Load Employees.csv
employees = pd.read_csv("employees.csv")

payroll = []

for _, emp in employees.iterrows():

    basic_salary = random.randint(4500, 30000)

    housing_allowance = round(basic_salary * 0.25, 2)

    transport_allowance = random.randint(500, 3000)

    bonus = random.randint(0, 5000)

    deductions = random.randint(0, 2000)

    net_salary = (
        basic_salary
        + housing_allowance
        + transport_allowance
        + bonus
        - deductions
    )

    payroll.append({
        "Payroll_ID": len(payroll) + 1,
        "Employee_ID": emp["Employee_ID"],
        "Basic_Salary": basic_salary,
        "Housing_Allowance": housing_allowance,
        "Transport_Allowance": transport_allowance,
        "Bonus": bonus,
        "Deductions": deductions,
        "Net_Salary": net_salary,
        "Pay_Month": "December 2025"
    })

payroll_df = pd.DataFrame(payroll)

payroll_df.to_csv("payroll.csv", index=False)

print("payroll.csv created successfully!")

payroll_df.head()


# In[25]:


import pandas as pd
import random

# Load employees
employees = pd.read_csv("employees.csv")

attendance = []

dates = pd.date_range("2025-01-01", "2025-12-31")

attendance_status = [
    "Present",
    "Present",
    "Present",
    "Present",
    "Present",
    "Work From Home",
    "Leave",
    "Absent"
]

attendance_id = 1

for _, emp in employees.iterrows():

    for date in dates:

        attendance.append({
            "Attendance_ID": attendance_id,
            "Employee_ID": emp["Employee_ID"],
            "Attendance_Date": date.date(),
            "Status": random.choice(attendance_status),
            "Check_In": f"{random.randint(7,9):02d}:{random.randint(0,59):02d}:00",
            "Check_Out": f"{random.randint(16,19):02d}:{random.randint(0,59):02d}:00"
        })

        attendance_id += 1

attendance_df = pd.DataFrame(attendance)

attendance_df.to_csv("attendance.csv", index=False)

print("attendance.csv created successfully!")
print(f"Total records: {len(attendance_df):,}")

attendance_df.head()


# In[26]:


import pandas as pd
import random

employees = pd.read_csv("employees.csv")

performance = []

for _, emp in employees.iterrows():

    performance.append({
        "Performance_ID": len(performance)+1,
        "Employee_ID": emp["Employee_ID"],
        "Review_Year": 2025,
        "Quarter": random.choice(["Q1","Q2","Q3","Q4"]),
        "Performance_Rating": random.randint(1,5),
        "KPI_Score": random.randint(60,100),
        "Promotion_Eligible": random.choice(["Yes","No"])
    })

performance_df = pd.DataFrame(performance)

performance_df.to_csv("performance.csv", index=False)

print("performance.csv created successfully!")

performance_df.head()


# In[27]:


import pandas as pd
import random

employees = pd.read_csv("employees.csv")

leave_types = [
    "Annual Leave",
    "Sick Leave",
    "Emergency Leave",
    "Maternity Leave",
    "Paternity Leave"
]

leave_records = []

for i in range(1,1201):

    emp = employees.sample(1).iloc[0]

    leave_records.append({
        "Leave_ID": i,
        "Employee_ID": emp["Employee_ID"],
        "Leave_Type": random.choice(leave_types),
        "Start_Date": pd.Timestamp("2025-01-01") + pd.to_timedelta(random.randint(0,364), unit="D"),
        "End_Date": pd.Timestamp("2025-01-01") + pd.to_timedelta(random.randint(1,365), unit="D"),
        "Total_Days": random.randint(1,20),
        "Approval_Status": random.choice(["Approved","Approved","Pending","Rejected"])
    })

leave_df = pd.DataFrame(leave_records)

leave_df.to_csv("leave_records.csv", index=False)

print("leave_records.csv created successfully!")

leave_df.head()


# In[28]:


import pandas as pd
import random

employees = pd.read_csv("employees.csv")

courses = [
    "Python",
    "Power BI",
    "SQL",
    "Excel",
    "Cyber Security",
    "Leadership",
    "Project Management",
    "Communication Skills"
]

training = []

for i in range(1,2001):

    emp = employees.sample(1).iloc[0]

    training.append({
        "Training_ID": i,
        "Employee_ID": emp["Employee_ID"],
        "Course_Name": random.choice(courses),
        "Training_Date": pd.Timestamp("2025-01-01") + pd.to_timedelta(random.randint(0,364), unit="D"),
        "Trainer": random.choice([
            "Ahmed Ali",
            "Sarah Thomas",
            "Mohammed Khan",
            "Fatima Noor",
            "John Smith"
        ]),
        "Score": random.randint(60,100),
        "Completion_Status": random.choice([
            "Completed",
            "Completed",
            "In Progress"
        ])
    })

training_df = pd.DataFrame(training)

training_df.to_csv("training.csv", index=False)

print("training.csv created successfully!")

training_df.head()


# In[29]:


import pandas as pd
import random

employees = pd.read_csv("employees.csv")

reasons = [
    "Career Growth",
    "Higher Salary",
    "Relocation",
    "Personal Reasons",
    "Higher Education",
    "Retirement"
]

resigned = employees[
    employees["Employment_Status"]=="Resigned"
]

attrition = []

for i, (_, emp) in enumerate(resigned.iterrows(), start=1):

    attrition.append({
        "Attrition_ID": i,
        "Employee_ID": emp["Employee_ID"],
        "Exit_Date": pd.Timestamp("2025-01-01") + pd.to_timedelta(random.randint(0,364), unit="D"),
        "Exit_Reason": random.choice(reasons),
        "Exit_Interview_Score": round(random.uniform(2.5,5.0),2),
        "Rehire_Eligible": random.choice(["Yes","No"])
    })

attrition_df = pd.DataFrame(attrition)

attrition_df.to_csv("attrition.csv", index=False)

print("attrition.csv created successfully!")

attrition_df.head()


# In[30]:


import os

print(os.getcwd())


# In[31]:


import os

print(os.getcwd())
print(os.listdir())


# In[ ]:





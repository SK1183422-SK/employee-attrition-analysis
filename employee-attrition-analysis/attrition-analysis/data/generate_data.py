import pandas as pd
import numpy as np

np.random.seed(99)
n = 1000

departments = ['Sales', 'Engineering', 'HR', 'Marketing', 'Finance', 'Operations', 'Support']
job_roles   = {
    'Sales':       ['Sales Executive', 'Sales Manager', 'Account Manager'],
    'Engineering': ['Software Engineer', 'Data Analyst', 'QA Engineer', 'DevOps Engineer'],
    'HR':          ['HR Executive', 'Recruiter', 'HR Manager'],
    'Marketing':   ['Marketing Analyst', 'Content Writer', 'Brand Manager'],
    'Finance':     ['Finance Analyst', 'Accountant', 'Finance Manager'],
    'Operations':  ['Operations Executive', 'Supply Chain Analyst', 'Logistics Manager'],
    'Support':     ['Support Executive', 'Technical Support', 'Support Manager'],
}
education   = ['High School', 'Bachelor', 'Master', 'PhD']
gender      = ['Male', 'Female']

rows = []
for i in range(n):
    dept      = np.random.choice(departments, p=[0.2,0.25,0.1,0.1,0.1,0.15,0.1])
    role      = np.random.choice(job_roles[dept])
    age       = int(np.clip(np.random.normal(35, 8), 22, 58))
    exp       = int(np.random.uniform(0, min(age - 21, 20)))
    salary    = int(np.clip(np.random.normal(
                    {'Sales':55000,'Engineering':75000,'HR':48000,
                     'Marketing':60000,'Finance':65000,'Operations':52000,'Support':42000}[dept],
                    12000), 25000, 150000))
    sat       = int(np.random.choice([1,2,3,4,5], p=[0.08,0.15,0.30,0.30,0.17]))
    overtime  = np.random.choice(['Yes','No'], p=[0.3,0.7])
    dist      = int(np.clip(np.random.exponential(10), 1, 50))
    tenure    = int(np.random.uniform(0, 15))
    promo     = int(np.random.choice([0,1,2,3], p=[0.55,0.25,0.12,0.08]))

    # Attrition logic — realistic drivers
    attrition_prob = 0.12
    if sat <= 2:            attrition_prob += 0.25
    if overtime == 'Yes':   attrition_prob += 0.15
    if salary < 40000:      attrition_prob += 0.20
    if dist > 30:           attrition_prob += 0.10
    if tenure < 2:          attrition_prob += 0.18
    if promo == 0 and tenure > 5: attrition_prob += 0.12
    if dept == 'Sales':     attrition_prob += 0.05
    if dept == 'Support':   attrition_prob += 0.08
    attrition_prob = min(attrition_prob, 0.85)

    attrition = 'Yes' if np.random.random() < attrition_prob else 'No'

    rows.append({
        'Employee_ID':          f'EMP{1000+i}',
        'Age':                  age,
        'Gender':               np.random.choice(gender, p=[0.58,0.42]),
        'Department':           dept,
        'Job_Role':             role,
        'Education':            np.random.choice(education, p=[0.1,0.5,0.32,0.08]),
        'Years_Experience':     exp,
        'Monthly_Salary':       salary,
        'Job_Satisfaction':     sat,
        'OverTime':             overtime,
        'Distance_From_Home':   dist,
        'Years_At_Company':     tenure,
        'Years_Since_Promotion':promo,
        'Attrition':            attrition,
    })

df = pd.DataFrame(rows)
df.to_csv('data/employee_data.csv', index=False)
print(f"Dataset: {len(df)} employees | Attrition rate: {(df['Attrition']=='Yes').mean()*100:.1f}%")
print(df.head())

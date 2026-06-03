# 👥 Employee Attrition Analysis

**Author:** Sandeep Kushwaha  
**Tools:** Python, Pandas, NumPy, Matplotlib, Seaborn  
**Dataset:** 1,000 employee records across 7 departments

---

## 🎯 Project Overview

This project identifies the key factors driving employee attrition using exploratory data analysis (EDA) and visualization. The goal is to provide HR teams with data-backed insights to build better retention strategies.

**Key question answered:** *Why are employees leaving — and who is most at risk?*

---

## 📁 Project Structure

```
employee-attrition-analysis/
│
├── data/
│   ├── employee_data.csv       # Main dataset (1000 employees)
│   └── generate_data.py        # Script used to create dataset
│
├── outputs/
│   ├── 01_overall_attrition.png
│   ├── 02_department_attrition.png
│   ├── 03_salary_attrition.png
│   ├── 04_satisfaction_attrition.png
│   ├── 05_overtime_attrition.png
│   ├── 06_correlation_heatmap.png
│   └── 07_tenure_attrition.png
│
├── attrition_analysis.py       # Main analysis script
├── requirements.txt
└── README.md
```

---

## 📊 Dataset Features

| Column | Description |
|--------|-------------|
| Employee_ID | Unique identifier |
| Age | Employee age (22–58) |
| Gender | Male / Female |
| Department | Sales, Engineering, HR, Marketing, Finance, Operations, Support |
| Job_Role | Specific role within department |
| Education | High School / Bachelor / Master / PhD |
| Monthly_Salary | Salary in INR |
| Job_Satisfaction | Score 1–5 (1=Very Low, 5=Very High) |
| OverTime | Yes / No |
| Distance_From_Home | Commute distance in km |
| Years_At_Company | Tenure in years |
| Years_Since_Promotion | Years since last promotion |
| **Attrition** | **Target variable: Yes (Left) / No (Stayed)** |

---

## 💡 Key Findings

| # | Finding | Impact |
|---|---------|--------|
| 1 | Overall attrition rate is **33.6%** | High — industry avg is ~15% |
| 2 | Employees with **low job satisfaction (1–2)** leave at **53.7%** rate | 2x higher than satisfied employees |
| 3 | **Overtime workers** leave at **45.5%** vs 28.3% without overtime | Burnout is a major driver |
| 4 | **Low salary (<₹40K/mo)** leads to **55.4%** attrition | Compensation is critical |
| 5 | **Support department** has the highest attrition rate | Needs urgent HR attention |
| 6 | **New joiners (0–2 years)** leave at **37.4%** — onboarding gap | First 2 years are critical |
| 7 | High salary (>₹80K) reduces attrition to **27.3%** | Pay raises retain talent |

---

## 📈 Visualizations

### 1. Overall Attrition Rate
![Overall Attrition](outputs/01_overall_attrition.png)

### 2. Department-wise Attrition
![Department](outputs/02_department_attrition.png)

### 3. Salary vs Attrition
![Salary](outputs/03_salary_attrition.png)

### 4. Job Satisfaction vs Attrition
![Satisfaction](outputs/04_satisfaction_attrition.png)

### 5. Overtime Impact on Attrition
![Overtime](outputs/05_overtime_attrition.png)

### 6. Feature Correlation Heatmap
![Heatmap](outputs/06_correlation_heatmap.png)

### 7. Tenure vs Attrition
![Tenure](outputs/07_tenure_attrition.png)

---

## ✅ HR Recommendations

1. **Improve job satisfaction** — conduct regular 1-on-1s and engagement surveys
2. **Reduce overtime culture** — enforce work-life balance policies
3. **Review salary bands** — especially for roles below ₹40K/month
4. **Focus on Support dept** — highest attrition needs immediate intervention
5. **Strengthen onboarding** — first 2 years are the highest-risk period
6. **Promote regularly** — stagnation drives exits

---

## 🚀 How to Run

```bash
git clone https://github.com/YOUR_USERNAME/employee-attrition-analysis.git
cd employee-attrition-analysis
pip install -r requirements.txt
python attrition_analysis.py
```

---

## 🛠️ Technologies Used

| Tool | Purpose |
|------|---------|
| **Python 3.x** | Core language |
| **Pandas** | Data manipulation & EDA |
| **NumPy** | Numerical operations |
| **Matplotlib** | Custom visualizations |
| **Seaborn** | Statistical plots & heatmaps |

---

## 📬 Contact

**Sandeep Kushwaha**  
📧 sk1183422@gmail.com  
🔗 [LinkedIn](https://linkedin.com/in/your-profile)  
💻 [GitHub](https://github.com/your-username)

---

*Built as part of my Data Analyst portfolio — demonstrating EDA, visualization, and business insight generation.*

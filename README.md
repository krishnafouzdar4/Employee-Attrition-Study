# Employee Attrition & Compensation Study

## Overview

The **Employee Attrition & Compensation Study** is a data analytics project that explores employee turnover patterns, workforce distribution and compensation across different departments and job roles.

The project uses Python for data cleaning and exploratory data analysis, MySQL for querying and analyzing HR data, and Microsoft Power BI for dashboard visualization.

## Objectives

- Analyze overall employee attrition and workforce distribution.
- Identify departments and job roles with higher attrition.
- Examine the relationship between income bands and employee turnover.
- Compare average compensation across departments and job roles.
- Build an interactive dashboard to communicate key findings.

## Dataset

**IBM HR Analytics Employee Attrition & Performance**

- Total records: 1,470
- Original attributes: 35
- Selected attributes for analysis: 12
- Missing values: 0
- Duplicate records: 0

The analysis focuses on attributes such as Age, Attrition, Department, JobRole, MonthlyIncome, YearsAtCompany, JobSatisfaction, EnvironmentSatisfaction, OverTime and WorkLifeBalance.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data cleaning and exploratory analysis |
| Pandas | Data manipulation |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| MySQL | Database management and SQL analysis |
| Power BI | Interactive dashboard |
| VS Code | Development environment |

## Project Structure

```text
Employee-Attrition-Study/
│
├── data/
│   └── Original HR dataset
│
├── output/
│   └── employee_attrition_cleaned.csv
│
├── screenshots/
│   ├── SQL query result screenshots
│   └── Power BI dashboard screenshot
│
├── analysis.py
├── employee_attrition_queries.sql
├── Employee_Attrition_Dashboard.pbix
└── README.md
```

## Analysis Performed

### 1. Python Data Analysis

- Dataset inspection and quality checks.
- Missing-value and duplicate checks.
- Income outlier treatment using 99th-percentile capping.
- Department-wise and job-role-wise analysis.
- Income-band attrition analysis.
- Export of the cleaned dataset.

### 2. MySQL Analysis

Seven SQL analyses were performed:

1. Total employee count.
2. Attrition distribution.
3. Department-wise attrition rate.
4. Employees earning above their department's average income.
5. Employee tenure ranking within job roles using `RANK()`.
6. Attrition analysis by income band.
7. Average compensation and employee exits by job role.

### 3. Power BI Dashboard

The dashboard includes four KPI cards:

- Total Employees
- Active Employees
- Employees Left
- Overall Attrition Rate

It also includes four visualizations:

- Department-wise attrition
- Job role-wise attrition
- Attrition by income band
- Average income by department

## Key Findings

| Metric | Result |
|---|---:|
| Total employees | 1,470 |
| Active employees | 1,233 |
| Employees who left | 237 |
| Overall attrition rate | 16.12% |

### Department Insights

- Sales recorded the highest attrition rate at **20.63%**.
- Research & Development recorded the highest number of departures: **133 employees**.
- Human Resources had an attrition rate of **19.05%**.

### Job Role Insights

- Sales Representatives recorded the highest attrition rate at **39.76%**.
- Laboratory Technicians followed at **23.94%**.
- Research Directors recorded the lowest attrition rate at **2.50%**.

### Income Insights

- The Low income band had the highest attrition rate at **28.61%**.
- The Very High income band had the lowest rate at **8.90%**.
- The observed data shows lower attrition rates in higher income bands.

These findings represent associations in the dataset and do not establish causation.

## How to Run

### Python Analysis

Clone the repository:

```bash
git clone https://github.com/krishnafouzdar4/Employee-Attrition-Study.git
```

Navigate to the project directory:

```bash
cd Employee-Attrition-Study
```

Install dependencies:

```bash
pip install pandas numpy matplotlib
```

Run the analysis:

```bash
python analysis.py
```

### MySQL Analysis

1. Open MySQL Workbench.
2. Create or select the `employeeattrition` database.
3. Import the cleaned CSV into a table named `employees`.
4. Open and execute `employee_attrition_queries.sql`.

### Power BI

Open `Employee_Attrition_Dashboard.pbix` using Microsoft Power BI Desktop.

## Project Files

- [Python Analysis](analysis.py)
- [SQL Queries](employee_attrition_queries.sql)
- [Cleaned Dataset](output/employee_attrition_cleaned.csv)
- [Power BI Dashboard](Employee_Attrition_Dashboard.pbix)
- [Screenshots](screenshots/)

## Conclusion

This project demonstrates an end-to-end HR analytics workflow using Python, MySQL and Power BI. It identifies employee attrition patterns across departments, job roles and income groups while presenting the results through SQL analysis and an interactive dashboard.

## Limitations

- The analysis is based on a single HR dataset.
- Findings are descriptive and do not prove causal relationships.
- Further statistical analysis and predictive modelling could provide deeper insights.


import pandas as pd
import numpy as np
import os

# File paths
input_file = "data/WA_Fn-UseC_-HR-Employee-Attrition.csv"
output_folder = "output"

os.makedirs(output_folder, exist_ok=True)

# Load dataset
df = pd.read_csv(input_file)

print("Original Dataset Shape:", df.shape)
print("\nFirst 5 Records:")
print(df.head())

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum().sum())

# Remove duplicate records
df = df.drop_duplicates()

# Cap MonthlyIncome outliers using 99th percentile
upper_limit = df["MonthlyIncome"].quantile(0.99)

df["MonthlyIncome"] = np.where(
    df["MonthlyIncome"] > upper_limit,
    upper_limit,
    df["MonthlyIncome"]
)

# Create Income Band
df["IncomeBand"] = pd.cut(
    df["MonthlyIncome"],
    bins=[0, 3000, 6000, 10000, float("inf")],
    labels=["Low", "Medium", "High", "Very High"]
)

# Select required columns for analysis
df = df[[
    "EmployeeNumber",
    "Age",
    "Attrition",
    "Department",
    "JobRole",
    "MonthlyIncome",
    "YearsAtCompany",
    "JobSatisfaction",
    "EnvironmentSatisfaction",
    "OverTime",
    "WorkLifeBalance",
    "IncomeBand"
]]

# Save cleaned dataset
output_file = os.path.join(
    output_folder,
    "employee_attrition_cleaned.csv"
)

df.to_csv(output_file, index=False)

# Basic analysis
print("\n========== EMPLOYEE ATTRITION ANALYSIS ==========")

print("\nTotal Employees:", len(df))

print("\nAttrition Count:")
print(df["Attrition"].value_counts())

print("\nDepartment-wise Attrition:")
print(pd.crosstab(df["Department"], df["Attrition"]))

print("\nAverage Monthly Income:")
print(round(df["MonthlyIncome"].mean(), 2))

print("\nIncome Band Distribution:")
print(df["IncomeBand"].value_counts())

print("\nDepartment-wise Average Income:")
print(df.groupby("Department")["MonthlyIncome"].mean())

print("\nCleaned Dataset Shape:", df.shape)
print("\nCleaned file saved at:", output_file)

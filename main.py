import pandas as pd
import numpy as np

#read the CSV file
df = pd.read_csv("data/employees.csv")

#dispaly original dataset
print("Original Dataset:")
print(df)

# Display dataset information
print("\nDataset Information:")
print(df.info())

# Display missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Convert Age and Salary into numeric values
df["Age"] = pd.to_numeric(
    df["Age"],
    errors="coerce"
)

df["Salary"] = pd.to_numeric(
    df["Salary"],
    errors="coerce"
)

# Clean department names
df["Department"] = (
    df["Department"]
    .str.strip()
    .str.upper()
)

# Fill missing age with median
df["Age"] = df["Age"].fillna(
    df["Age"].median()
)

# Remove duplicate rows
df = df.drop_duplicates()

# Remove invalid age
df = df[df["Age"].between(18, 65)]

# Remove negative salaries
df = df[df["Salary"] >= 0]

# Display cleaned dataset
print("\nCleaned Dataset:")
print(df)

# Average salary
average_salary = df["Salary"].mean()

print("\nAverage Salary:", average_salary)

# Highest salary
highest_salary = df["Salary"].max()

print("Highest Salary:", highest_salary)

# Lowest salary
lowest_salary = df["Salary"].min()

print("Lowest Salary:", lowest_salary)

# Department-wise employee count
print("\nDepartment-wise Employee Count:")

print(df["Department"].value_counts())

# Save cleaned dataset
df.to_csv(
    "output/cleaned_employees.csv",
    index=False
)

print("\nCleaned dataset saved successfully!")
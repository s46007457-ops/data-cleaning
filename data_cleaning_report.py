import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os

# -----------------------------
# Load Dataset
# -----------------------------

df = pd.read_csv("raw_data.csv")

print("Original Dataset")
print(df.head())

# -----------------------------
# Basic Information
# -----------------------------

print("\nDataset Info")
print(df.info())

# -----------------------------
# Remove Duplicate Records
# -----------------------------

duplicates = df.duplicated().sum()
df = df.drop_duplicates()

# -----------------------------
# Handle Missing Values
# -----------------------------

# Numerical Columns
df["Age"] = df["Age"].fillna(df["Age"].median())
df["Income"] = df["Income"].fillna(df["Income"].median())

# Categorical Columns
df["Gender"] = df["Gender"].fillna("Unknown")
df["Department"] = df["Department"].fillna("Unknown")
df["Name"] = df["Name"].fillna("Unknown")

# -----------------------------
# Fix Inconsistent Data
# -----------------------------

df["Gender"] = df["Gender"].str.capitalize()
df["Department"] = df["Department"].str.title()
df["Name"] = df["Name"].str.title()

# -----------------------------
# Remove Outliers (Income)
# -----------------------------

Q1 = df["Income"].quantile(0.25)
Q3 = df["Income"].quantile(0.75)

IQR = Q3 - Q1

lower = Q1 - 1.5 * IQR
upper = Q3 + 1.5 * IQR

df = df[(df["Income"] >= lower) &
        (df["Income"] <= upper)]

# -----------------------------
# Save Cleaned Dataset
# -----------------------------

df.to_csv("cleaned_data.csv", index=False)

print("\nCleaned Data Saved")

# -----------------------------
# Summary Statistics
# -----------------------------

summary = df.describe(include="all")

# -----------------------------
# Create Charts Folder
# -----------------------------

os.makedirs("charts", exist_ok=True)

# -----------------------------
# Age Distribution
# -----------------------------

plt.figure(figsize=(6,4))
plt.hist(df["Age"], bins=8)
plt.title("Age Distribution")
plt.xlabel("Age")
plt.ylabel("Count")
plt.tight_layout()
plt.savefig("charts/age_distribution.png")
plt.close()

# -----------------------------
# Income Distribution
# -----------------------------

plt.figure(figsize=(6,4))
plt.hist(df["Income"], bins=8)
plt.title("Income Distribution")
plt.xlabel("Income")
plt.ylabel("Count")
plt.tight_layout()
plt.savefig("charts/income_distribution.png")
plt.close()

# -----------------------------
# Gender Distribution
# -----------------------------

gender = df["Gender"].value_counts()

plt.figure(figsize=(5,5))
gender.plot(kind="pie", autopct="%1.1f%%")
plt.ylabel("")
plt.title("Gender Distribution")
plt.tight_layout()
plt.savefig("charts/gender_distribution.png")
plt.close()

# -----------------------------
# Department Summary
# -----------------------------

dept_summary = df.groupby("Department")["Income"].mean()

# -----------------------------
# Create Excel Report
# -----------------------------

with pd.ExcelWriter("Data_Report.xlsx",
                    engine="openpyxl") as writer:

    df.to_excel(writer,
                sheet_name="Cleaned Data",
                index=False)

    summary.to_excel(writer,
                     sheet_name="Statistics")

    dept_summary.to_excel(writer,
                          sheet_name="Department Report")

print("\nExcel Report Generated Successfully!")

# -----------------------------
# Console Report
# -----------------------------

print("\n========== REPORT ==========")

print("Original Records :", len(pd.read_csv("raw_data.csv")))
print("Duplicates Removed :", duplicates)
print("Final Records :", len(df))

print("\nMissing Values After Cleaning")
print(df.isnull().sum())

print("\nAverage Income")
print(df["Income"].mean())

print("\nAverage Age")
print(df["Age"].mean())

print("\nDepartment-wise Average Income")
print(dept_summary)

print("\nReport Completed Successfully.")
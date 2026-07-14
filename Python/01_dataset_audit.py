import pandas as pd

# Load Dataset
df = pd.read_csv(r"C:\Users\santoshi kumari\OneDrive\Desktop\AI-Bank-Loan-Risk-Analysis\Dataset\loans_full_schema.csv")

print("=" * 60)
print("DATASET INFORMATION")
print("=" * 60)

# Shape
print(f"Rows    : {df.shape[0]}")
print(f"Columns : {df.shape[1]}")

# Column Names
print("\n========== COLUMN NAMES ==========\n")
for col in df.columns:
    print(col)

# First 5 Rows
print("\n========== FIRST 5 ROWS ==========\n")
print(df.head())

# Data Types
print("\n========== DATA TYPES ==========\n")
print(df.dtypes)

# Missing Values
print("\n========== MISSING VALUES ==========\n")
print(df.isnull().sum())
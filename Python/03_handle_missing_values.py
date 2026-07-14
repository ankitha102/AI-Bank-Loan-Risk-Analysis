import pandas as pd

# Load cleaned dataset
df = pd.read_csv(
    r"C:\Users\santoshi kumari\OneDrive\Desktop\AI-Bank-Loan-Risk-Analysis\Dataset\loan_cleaned.csv"
)

print("=" * 60)
print("MISSING VALUE HANDLING")
print("=" * 60)

# Fill emp_title
df["emp_title"] = df["emp_title"].fillna("Unknown")

# Fill emp_length
df["emp_length"] = df["emp_length"].fillna(df["emp_length"].median())

# Fill debt_to_income
df["debt_to_income"] = df["debt_to_income"].fillna(df["debt_to_income"].median())

# Check remaining missing values
remaining = df.isnull().sum()
remaining = remaining[remaining > 0]

print("\nRemaining Missing Values:")
print(remaining)

# Save
df.to_csv(
    r"C:\Users\santoshi kumari\OneDrive\Desktop\AI-Bank-Loan-Risk-Analysis\Dataset\loan_cleaned_v2.csv",
    index=False
)

print("\n✅ loan_cleaned_v2.csv created successfully")
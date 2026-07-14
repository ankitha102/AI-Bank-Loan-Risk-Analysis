import pandas as pd

# Load Dataset
df = pd.read_csv(r"C:\Users\santoshi kumari\OneDrive\Desktop\AI-Bank-Loan-Risk-Analysis\Dataset\loans_full_schema.csv")

print("=" * 60)
print("DATA CLEANING")
print("=" * 60)

# Original Shape
print("Original Shape:", df.shape)

# Remove unwanted column
df.drop("Unnamed: 0", axis=1, inplace=True)

print("\nRemoved Column: Unnamed: 0")

# Check Duplicate Rows
duplicates = df.duplicated().sum()
print("\nDuplicate Rows:", duplicates)

# Check Missing Values
print("\nColumns with Missing Values:")
missing = df.isnull().sum()
print(missing[missing > 0])

# Save Cleaned Dataset
df.to_csv(
    r"C:\Users\santoshi kumari\OneDrive\Desktop\AI-Bank-Loan-Risk-Analysis\Dataset\loan_cleaned.csv",
    index=False
)

print("\n✅ Cleaned dataset saved successfully as loan_cleaned.csv")
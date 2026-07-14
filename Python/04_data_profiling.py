import pandas as pd

# Load dataset
df = pd.read_csv(
    r"C:\Users\santoshi kumari\OneDrive\Desktop\AI-Bank-Loan-Risk-Analysis\Dataset\loan_cleaned_v2.csv"
)

print("=" * 60)
print("DATA PROFILING")
print("=" * 60)

print("\nDataset Shape:")
print(df.shape)

print("\nColumn Information:")
print(df.info())

print("\nStatistical Summary:")
print(df.describe())

print("\nCategorical Columns Summary:")
print(df.describe(include="object"))
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
# Read dataset
df = pd.read_csv(r"C:\Users\santoshi kumari\OneDrive\Desktop\AI-Bank-Loan-Risk-Analysis\Dataset\loans_full_schema.csv")

print(df.head())

import pandas as pd

# Read dataset
df = pd.read_csv(r"C:\Users\santoshi kumari\OneDrive\Desktop\AI-Bank-Loan-Risk-Analysis\Dataset\loans_full_schema.csv")

print("="*50)
print("DATASET SHAPE")
print("="*50)
print(df.shape)

print("\n")

print("="*50)
print("COLUMN NAMES")
print("="*50)
print(df.columns)

print("\n")

print("="*50)
print("DATA TYPES")
print("="*50)
print(df.dtypes)

print("\n")

print("="*50)
print("FIRST 5 ROWS")
print("="*50)
print(df.head())

print("\n")
print("="*50)
print("MISSING VALUES")
print("="*50)

missing = df.isnull().sum()

print(missing)

print("\n")

print("="*50)
print("MISSING VALUE PERCENTAGE")
print("="*50)

missing_percent = (df.isnull().sum()/len(df))*100

print(missing_percent.sort_values(ascending=False))

print("\n")
print("="*50)
print("DUPLICATE RECORDS")
print("="*50)

duplicates = df.duplicated().sum()

print("Total Duplicate Records:", duplicates)

print("\n")
print("="*50)
print("SUMMARY STATISTICS")
print("="*50)

print(df.describe())

print("\n")
print("="*50)
print("LOAN STATUS DISTRIBUTION")
print("="*50)

loan_status = df["loan_status"].value_counts()

print(loan_status)

plt.figure(figsize=(8,5))
loan_status.plot(kind="bar")

plt.title("Loan Status Distribution")
plt.xlabel("Loan Status")
plt.ylabel("Number of Loans")

plt.tight_layout()
plt.show()

import matplotlib.pyplot as plt

plt.figure(figsize=(8,5))
plt.hist(df["loan_amount"], bins=30)
plt.title("Loan Amount Distribution")
plt.xlabel("Loan Amount")
plt.ylabel("Frequency")
plt.show()

plt.figure(figsize=(8,5))
plt.boxplot(df["annual_income"].dropna())
plt.title("Annual Income Box Plot")
plt.ylabel("Annual Income")
plt.show()

loan_status = df["loan_status"].value_counts()

plt.figure(figsize=(7,7))
plt.pie(
    loan_status,
    labels=loan_status.index,
    autopct="%1.1f%%"
)
plt.title("Loan Status")
plt.show()

plt.figure(figsize=(8,5))
plt.scatter(df["loan_amount"], df["interest_rate"])
plt.xlabel("Loan Amount")
plt.ylabel("Interest Rate")
plt.title("Loan Amount vs Interest Rate")
plt.show()

numeric_df = df.select_dtypes(include=["number"])

corr = numeric_df.corr()

print(corr)

plt.figure(figsize=(14,10))
plt.imshow(corr)
plt.colorbar()
plt.title("Correlation Heatmap")
plt.xticks(range(len(corr.columns)), corr.columns, rotation=90)
plt.yticks(range(len(corr.columns)), corr.columns)
plt.show()
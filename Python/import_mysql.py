import pandas as pd
from sqlalchemy import create_engine

# CSV file path
csv_file = r"C:\Users\santoshi kumari\OneDrive\Desktop\AI-Bank-Loan-Risk-Analysis\Dataset\loans_full_schema.csv"

# Read CSV
df = pd.read_csv(csv_file)

# Replace NA values with None (NULL in MySQL)
df = df.where(pd.notnull(df), None)

# MySQL connection
engine = create_engine(
    "mysql+pymysql://root:Ankitha@2345@localhost:3306/bank_loan_analysis"
)

# Import data
df.to_sql(
    "loans_data",
    con=engine,
    if_exists="replace",
    index=False,
    chunksize=1000
)

print("✅ Data imported successfully!")
print("Total Rows:", len(df))
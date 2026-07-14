import pandas as pd
from sqlalchemy import create_engine

csv_file = r"C:\Users\santoshi kumari\OneDrive\Desktop\AI-Bank-Loan-Risk-Analysis\Dataset\loans_full_schema.csv"

df = pd.read_csv(csv_file)

df = df.where(pd.notnull(df), None)

engine = create_engine(
    "mysql+pymysql://root:Ankitha%402345@localhost:3306/bank_loan_analysis"
)

df.to_sql(
    "loans_data",
    con=engine,
    if_exists="replace",
    index=False,
    chunksize=1000
)

print("✅ Data imported successfully!")
print("Rows:", len(df))
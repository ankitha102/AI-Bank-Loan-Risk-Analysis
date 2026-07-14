import pandas as pd

# Load Dataset
df = pd.read_csv(r"C:\Users\santoshi kumari\OneDrive\Desktop\AI-Bank-Loan-Risk-Analysis\Dataset\loans_full_schema.csv")

# Create Target Variable
df["target"] = df["loan_status"].apply(
    lambda x: 0 if x in ["Current", "Fully Paid"] else 1
)

# Select Important Features
df = df[[
    "loan_amount",
    "annual_income",
    "interest_rate",
    "debt_to_income",
    "emp_length",
    "homeownership",
    "loan_purpose",
    "target"
]]

print(df.head())
print(df.shape)
print(df.isnull().sum())

print("="*50)
print("Cleaning Missing Values")
print("="*50)

# Fill numerical missing values
df["debt_to_income"] = df["debt_to_income"].fillna(df["debt_to_income"].median())
df["emp_length"] = df["emp_length"].fillna(df["emp_length"].median())

print(df.isnull().sum())
from sklearn.preprocessing import LabelEncoder

# Label Encoder
le = LabelEncoder()

# Encode categorical columns
df["homeownership"] = le.fit_transform(df["homeownership"])
df["loan_purpose"] = le.fit_transform(df["loan_purpose"])

print("="*50)
print("Encoded Data")
print("="*50)
print(df.head())

# Features and Target
X = df.drop("target", axis=1)
y = df["target"]

print("X Shape:", X.shape)
print("y Shape:", y.shape)

# Train-Test Split
from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print("Training Data:", X_train.shape)
print("Testing Data:", X_test.shape)

# Random Forest Model
from sklearn.ensemble import RandomForestClassifier

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

print("✅ Model Trained Successfully!")

# Prediction
y_pred = model.predict(X_test)

# Evaluation
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

print("Accuracy:", accuracy_score(y_test, y_pred))
print(confusion_matrix(y_test, y_pred))
print(classification_report(y_test, y_pred))

# Save Model
import joblib
import os

model_folder = r"C:\Users\santoshi kumari\OneDrive\Desktop\AI-Bank-Loan-Risk-Analysis\ML-model"

os.makedirs(model_folder, exist_ok=True)

joblib.dump(
    model,
    os.path.join(model_folder, "loan_default_model_streamlit.pkl")
)

print("✅ Model Saved Successfully!")
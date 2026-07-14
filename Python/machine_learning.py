import pandas as pd
import joblib

# Load Dataset
df = pd.read_csv(r"C:\Users\santoshi kumari\OneDrive\Desktop\AI-Bank-Loan-Risk-Analysis\Dataset\loans_full_schema.csv")

print(df.head())
print(df.shape)
print(df["loan_status"].value_counts())

# Create Target Variable

df["target"] = df["loan_status"].apply(
    lambda x: 0 if x in ["Current", "Fully Paid"] else 1
)

print(df["target"].value_counts())

# Remove unnecessary columns

columns_to_drop = [
    "loan_status",
    "Unnamed: 0",
    "emp_title"
]

df.drop(columns=columns_to_drop, inplace=True)

print(df.head())
print(df.shape)

print("="*50)
print("Missing Values")
print("="*50)

print(df.isnull().sum())

# Fill numeric missing values

numeric_cols = df.select_dtypes(include=["number"]).columns

for col in numeric_cols:
    df[col] = df[col].fillna(df[col].median())

    # Fill categorical missing values

categorical_cols = df.select_dtypes(include=["object"]).columns

for col in categorical_cols:
    df[col] = df[col].fillna(df[col].mode()[0])

    print("="*50)
print("Missing Values After Cleaning")
print("="*50)

print(df.isnull().sum())

from sklearn.preprocessing import LabelEncoder

# Create Label Encoder
le = LabelEncoder()

# Find all categorical columns
categorical_cols = df.select_dtypes(include=["object"]).columns

# Encode each categorical column
for col in categorical_cols:
    df[col] = le.fit_transform(df[col])

print(df.head())
print(df.dtypes)

X = df.drop("target", axis=1)
y = df["target"]

print(X.shape)
print(y.shape)

from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print(X_train.shape)
print(X_test.shape)

from sklearn.preprocessing import StandardScaler

scaler = StandardScaler()

X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

print("Scaling Completed")

from sklearn.linear_model import LogisticRegression

# Create Model
model = LogisticRegression(random_state=42)

# Train Model
model.fit(X_train, y_train)

print("Model Trained Successfully!")
# Predictions

y_pred = model.predict(X_test)

print(y_pred[:20])

from sklearn.metrics import accuracy_score

accuracy = accuracy_score(y_test, y_pred)

print("Accuracy:", accuracy)
from sklearn.metrics import confusion_matrix

cm = confusion_matrix(y_test, y_pred)

print(cm)
from sklearn.metrics import classification_report

print(classification_report(y_test, y_pred))

#decision tree
from sklearn.tree import DecisionTreeClassifier

# Create Model
dt_model = DecisionTreeClassifier(random_state=42)

# Train Model
dt_model.fit(X_train, y_train)

# Prediction
dt_pred = dt_model.predict(X_test)

from sklearn.metrics import accuracy_score

print("Decision Tree Accuracy:", accuracy_score(y_test, dt_pred))
from sklearn.metrics import confusion_matrix

print(confusion_matrix(y_test, dt_pred))
from sklearn.metrics import classification_report

print(classification_report(y_test, dt_pred))

#Random Forest
from sklearn.ensemble import RandomForestClassifier
rf_model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

rf_model.fit(X_train, y_train)

rf_pred = rf_model.predict(X_test)
from sklearn.metrics import accuracy_score

print("Random Forest Accuracy:", accuracy_score(y_test, rf_pred))
from sklearn.metrics import confusion_matrix

print(confusion_matrix(y_test, rf_pred))
from sklearn.metrics import classification_report

print(classification_report(y_test, rf_pred))
#Feature Importance
importance = pd.DataFrame({
    "Feature": X.columns,
    "Importance": rf_model.feature_importances_
})

importance = importance.sort_values(
    by="Importance",
    ascending=False
)

print(importance.head(10))

# Save the trained model
joblib.dump(rf_model, "loan_default_model.pkl")

print("Model Saved Successfully!")

#Confusion Matrix
import matplotlib.pyplot as plt
from sklearn.metrics import ConfusionMatrixDisplay

ConfusionMatrixDisplay.from_estimator(
    rf_model,
    X_test,
    y_test,
    cmap="Blues"
)

plt.title("Random Forest - Confusion Matrix")
plt.savefig("confusion_matrix.png")
plt.show()
#Feature Importance Graph
plt.figure(figsize=(10,6))

top10 = importance.head(10)

plt.barh(top10["Feature"], top10["Importance"])

plt.title("Top 10 Important Features")
plt.xlabel("Importance")
plt.ylabel("Features")

plt.gca().invert_yaxis()

plt.tight_layout()

plt.savefig("feature_importance.png")

plt.show()
#ROC Curve
from sklearn.metrics import roc_curve, auc

y_prob = rf_model.predict_proba(X_test)[:,1]

fpr, tpr, _ = roc_curve(y_test, y_prob)

roc_auc = auc(fpr, tpr)

plt.figure(figsize=(7,5))

plt.plot(fpr, tpr, label=f"AUC = {roc_auc:.2f}")
plt.plot([0,1],[0,1], linestyle="--")

plt.xlabel("False Positive Rate")
plt.ylabel("True Positive Rate")
plt.title("ROC Curve")
plt.legend()

plt.savefig("roc_curve.png")

plt.show()

import joblib

# Save Model
joblib.dump(rf_model, "../ML-model/loan_default_model.pkl")

# Save Scaler
joblib.dump(scaler, "../ML-model/scaler.pkl")

# Save Feature Names
joblib.dump(list(X.columns), "../ML-model/feature_columns.pkl")

print("✅ Model, Scaler and Feature Columns Saved Successfully!")
# 🏦 AI Bank Loan Risk Analysis

## 📌 Project Overview

AI Bank Loan Risk Analysis is an end-to-end Data Analytics and Machine Learning project developed to analyze bank loan applicants and predict loan default risk.

The project includes SQL analysis, Exploratory Data Analysis (EDA), Data Cleaning, Feature Engineering, Machine Learning model building, and data visualization.

---

## 🎯 Objectives

- Analyze customer loan data
- Identify high-risk applicants
- Perform SQL-based business analysis
- Build Machine Learning models for loan default prediction
- Compare different ML algorithms
- Save the best-performing model

---

## 🛠️ Technologies Used

- Python
- MySQL
- Pandas
- NumPy
- Matplotlib
- Scikit-learn
- SQLAlchemy
- PyMySQL
- Joblib
- VS Code

---

## 📂 Dataset Information

- Total Records: **10,000**
- Total Features: **56**
- Target Variable:
  - **0 → Non Default**
  - **1 → Default**

---

## 📊 Project Workflow

### 1. Data Import
- Imported CSV dataset using Pandas
- Stored data into MySQL database

### 2. SQL Analysis
- Wrote 35 SQL queries
- Business insights using filtering, grouping, aggregation, ranking, and joins

### 3. Exploratory Data Analysis (EDA)
- Dataset Shape
- Column Information
- Missing Value Analysis
- Duplicate Record Check
- Summary Statistics
- Visualizations

### 4. Data Preprocessing
- Missing value treatment
- Label Encoding
- Feature Selection
- Feature Scaling

### 5. Machine Learning Models
- Logistic Regression
- Decision Tree
- Random Forest

### 6. Model Evaluation
- Accuracy Score
- Confusion Matrix
- Classification Report
- Feature Importance
- ROC Curve

### 7. Model Saving
- Saved trained model using Joblib
- File: `loan_default_model.pkl`

---

# 📈 Model Performance

| Model | Accuracy |
|--------|----------|
| Logistic Regression | 98.3% |
| Decision Tree | 97.25% |
| Random Forest | **98.5%** |

**Best Model:** Random Forest

---

# 📷 Project Outputs

- Confusion Matrix
- Feature Importance Graph
- ROC Curve
- Trained ML Model (.pkl)

---

# 📁 Project Structure

```
AI-Bank-Loan-Risk-Analysis
│
├── Dataset
├── Documentation
├── ML-model
├── PowerBI
├── Python
├── SQL
├── Screenshots
├── Streamlit
├── Visualization
│
├── confusion_matrix.png
├── feature_importance.png
├── roc_curve.png
├── loan_default_model.pkl
├── requirements.txt
└── README.md
```

---

# 🚀 Future Improvements

- Hyperparameter Tuning
- XGBoost Model
- Streamlit Web Application
- Power BI Interactive Dashboard
- Deployment on Cloud

---

# 👩‍💻 Author

**Ankitha Sahukari**

Aspiring Data Analyst | Python | SQL | Machine Learning | Power BI
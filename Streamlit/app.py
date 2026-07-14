import streamlit as st
import plotly.graph_objects as go
import joblib
import os
import pandas as pd

st.set_page_config(page_title="AI Bank Loan Risk Analysis", page_icon="🏦")

st.title("🏦 AI Bank Loan Risk Analysis")
st.write("### Loan Default Prediction using Machine Learning")

# Load Model
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "..", "ML-model", "loan_default_model_streamlit.pkl")

model = joblib.load(MODEL_PATH)

st.success("✅ Machine Learning Model Loaded Successfully!")

st.header("Enter Applicant Details")

loan_amount = st.number_input("Loan Amount", min_value=1000, value=10000)
annual_income = st.number_input("Annual Income", min_value=10000, value=50000)
interest_rate = st.number_input("Interest Rate (%)", min_value=1.0, value=10.5)
debt_to_income = st.number_input("Debt to Income Ratio", min_value=0.0, value=15.0)
emp_length = st.number_input("Employment Length (Years)", min_value=0.0, value=5.0)

homeownership = st.selectbox(
    "Home Ownership",
    ["MORTGAGE", "OWN", "RENT"]
)

loan_purpose = st.selectbox(
    "Loan Purpose",
    [
        "credit_card",
        "debt_consolidation",
        "home_improvement",
        "house",
        "major_purchase",
        "medical",
        "moving",
        "other",
        "small_business",
        "vacation"
    ]
)

# Manual Encoding (same values used during training)
home_map = {
    "MORTGAGE": 0,
    "OWN": 1,
    "RENT": 2
}

purpose_map = {
    "credit_card": 1,
    "debt_consolidation": 2,
    "home_improvement": 3,
    "house": 4,
    "major_purchase": 5,
    "medical": 6,
    "moving": 7,
    "other": 8,
    "small_business": 9,
    "vacation": 10
}

if st.button("Predict Loan Risk"):

    input_data = pd.DataFrame([[
        loan_amount,
        annual_income,
        interest_rate,
        debt_to_income,
        emp_length,
        home_map[homeownership],
        purpose_map[loan_purpose]
    ]], columns=[
        "loan_amount",
        "annual_income",
        "interest_rate",
        "debt_to_income",
        "emp_length",
        "homeownership",
        "loan_purpose"
    ])

    prediction = model.predict(input_data)[0]
    probability = model.predict_proba(input_data)[0]

    low_risk = probability[0] * 100
    high_risk = probability[1] * 100

    st.subheader("📊 Prediction Result")

    if prediction == 0:
        st.success("🟢 Loan Status: LOW RISK")
    else:
        st.error("🔴 Loan Status: HIGH RISK")

    st.write(f"🟢 **Low Risk Probability:** {low_risk:.2f}%")
    st.write(f"🔴 **High Risk Probability:** {high_risk:.2f}%")

    fig = go.Figure(
    data=[
        go.Pie(
            labels=["🟢 Low Risk", "🔴 High Risk"],
            values=[low_risk, high_risk],
            hole=0.6,
            marker=dict(colors=["green", "red"]),
            textinfo="label+percent"
        )
    ]
)

fig.update_layout(
    title={
        "text": "📊 Loan Risk Probability",
        "x": 0.5
    },
    height=450,
    showlegend=True
)

st.plotly_chart(fig, use_container_width=True)
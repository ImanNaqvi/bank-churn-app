import streamlit as st
import requests

st.set_page_config(page_title="Bank Churn Predictor", page_icon="🏦")

st.title("🏦 Bank Churn Prediction")
st.write("Fill in the customer details and click **Predict**.")

API_URL = "http://127.0.0.1:8000/predict"

# ---- Inputs ----
CreditScore = st.number_input("CreditScore", min_value=300, max_value=900, value=650, step=1)
Geography = st.selectbox("Geography", ["France", "Germany", "Spain"])
Gender = st.selectbox("Gender", ["Male", "Female"])
Age = st.number_input("Age", min_value=18, max_value=100, value=40, step=1)
Tenure = st.number_input("Tenure", min_value=0, max_value=10, value=5, step=1)
Balance = st.number_input("Balance", min_value=0.0, value=50000.0, step=1000.0)
Num_Of_Products = st.number_input("Num Of Products", min_value=1, max_value=4, value=2, step=1)
Has_Credit_Card = st.selectbox("Has Credit Card", [0, 1], index=1)
Is_Active_Member = st.selectbox("Is Active Member", [0, 1], index=0)
Estimated_Salary = st.number_input("Estimated Salary", min_value=0.0, value=60000.0, step=1000.0)

payload = {
    "CreditScore": int(CreditScore),
    "Geography": Geography,
    "Gender": Gender,
    "Age": int(Age),
    "Tenure": int(Tenure),
    "Balance": float(Balance),
    "Num_Of_Products": int(Num_Of_Products),
    "Has_Credit_Card": int(Has_Credit_Card),
    "Is_Active_Member": int(Is_Active_Member),
    "Estimated_Salary": float(Estimated_Salary),
}

# ---- Predict button ----
if st.button("Predict"):
    try:
        r = requests.post(API_URL, json=payload, timeout=10)
        r.raise_for_status()
        result = r.json()
        churn = result.get("churn", None)

        if churn == 1:
            st.error("Prediction: Churn = YES (1)")
        elif churn == 0:
            st.success("Prediction: Churn = NO (0)")
        else:
            st.warning(f"Unexpected response: {result}")

    except requests.exceptions.RequestException as e:
        st.error(f"API request failed: {e}")


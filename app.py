import joblib
import pandas as pd
import streamlit as st

art = joblib.load("churn_model.pkl")

st.title("Bank Churn Prediction")

credit = st.number_input("Credit Score", 300, 900, 650)
gender = st.selectbox("Gender", ["Female", "Male"])
geo = st.selectbox("Geography", ["France", "Germany", "Spain"])
age = st.number_input("Age", 18, 100, 35)
tenure = st.number_input("Tenure (years)", 0, 10, 3)
balance = st.number_input("Balance", 0.0, value=50000.0)
products = st.selectbox("Number of Products", [1, 2, 3, 4])
card = st.checkbox("Has Credit Card")
active = st.checkbox("Active Member")
salary = st.number_input("Estimated Salary", 0.0, value=80000.0)

if st.button("Predict"):
    row = {
        "CreditScore": credit, "Gender": int(gender == "Male"),
        "Age": age, "Tenure": tenure, "Balance": balance,
        "NumOfProducts": products, "HasCrCard": int(card),
        "IsActiveMember": int(active), "EstimatedSalary": salary,
        "Geography_Germany": int(geo == "Germany"),
        "Geography_Spain": int(geo == "Spain"),
    }
    X = pd.DataFrame([row])[art["features"]]
    prob = art["model"].predict_proba(art["scaler"].transform(X))[0, 1]

    st.write(f"Churn probability: {prob:.1%}")
    if prob >= art["threshold"]:
        st.error("Customer likely to CHURN")
    else:
        st.success("Customer likely to STAY")

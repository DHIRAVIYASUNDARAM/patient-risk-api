import streamlit as st
import requests

st.title("Patient Risk Scoring")

age = st.number_input("Age", 1, 120, 50)
bp = st.number_input("Blood Pressure", 1, 200, 120)
chol = st.number_input("Cholesterol", 1, 300, 200)

if st.button("Predict"):
    data = {"age": age, "bp": bp, "chol": chol}

    try:
        res = requests.post("http://127.0.0.1:8000/predict", json=data)
        result = res.json()

        st.success(f"Risk Score: {result['risk_score']}")

        for p in result["similar_patients"]:
            st.write(p)

    except:
        st.error("Backend not running")
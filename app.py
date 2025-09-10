import streamlit as st
import pandas as pd
import joblib

model = joblib.load("model.pkl")

st.markdown("""
    <style>
    /* Title ko chota karo */
    .title-font {
        font-size:28px !important;
        font-weight:600;
        text-align:center;
    }
    /* Button center aur red */
    div.stButton > button:first-child {
        background-color: red;
        color: white;
        border-radius: 8px;
        padding: 10px 24px;
        font-size:16px;
        display:block;
        margin: auto;
    }
    </style>
""", unsafe_allow_html=True)

st.markdown('<p class="title-font">💊 Medical Insurance Cost Prediction</p>', unsafe_allow_html=True)

age = st.number_input("Age", 18, 100, 25)
sex = st.selectbox("Gender", ["Female", "Male"])
children = st.number_input("Children", 0, 10, 0)
bmi = st.number_input("BMI", 10.0, 50.0, 20.0)
smoker = st.selectbox("Smoker", ["Yes", "No"])

sex = 1 if sex.lower() == "male" else 0
smoker = 1 if smoker.lower() == "no" else 0

if st.button("Predict"):
    new_data = pd.DataFrame([[age, sex, children, bmi, smoker]],
                            columns=["age", "sex", "children", "bmi", "smoker"])
    pred = model.predict(new_data)
    st.success(f"Predicted Charges: {pred[0]:.2f}")

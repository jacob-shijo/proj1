import streamlit as st
import requests

st.title("Student Performance Prediction")

hours = st.number_input("Enter study hours", min_value=0)

if st.button("Predict"):
    response = requests.post(
        "http://127.0.0.1:5000/predict",
        json={"hours": hours}
    )
    st.success(f"Predicted Marks: {response.json()['predicted_marks']}")

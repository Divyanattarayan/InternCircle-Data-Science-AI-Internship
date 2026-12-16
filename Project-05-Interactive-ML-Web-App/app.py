import streamlit as st
import pandas as pd

# Load the trained machine learning model
import os
import joblib

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "model.joblib")

model = joblib.load(MODEL_PATH)

# Page configuration
st.set_page_config(
    page_title="Titanic Survival Prediction",
    page_icon="🚢",
    layout="centered"
)

# Application title
st.title("🚢 Titanic Survival Prediction")
st.write("Predict passenger survival using a Machine Learning model.")

st.divider()

# User inputs
st.subheader("Enter Passenger Details")

pclass = st.selectbox(
    "Passenger Class",
    [1, 2, 3]
)

gender = st.selectbox(
    "Gender",
    ["Female", "Male"]
)

age = st.slider(
    "Age",
    min_value=0,
    max_value=80,
    value=25
)

fare = st.slider(
    "Ticket Fare",
    min_value=0.0,
    max_value=512.0,
    value=50.0
)

# Convert gender into numerical value
sex = 1 if gender == "Female" else 0

# Prediction button
if st.button("Predict Survival"):

    # Prepare input data
    input_data = pd.DataFrame({
        'pclass': [pclass],
        'sex': [sex],
        'age': [age],
        'fare': [fare]
    })

    # Make prediction
    prediction = model.predict(input_data)[0]

    # Calculate prediction probability
    probability = model.predict_proba(input_data)[0]

    st.divider()

    st.subheader("Prediction Result")

    if prediction == 1:
        st.success("The model predicts: Passenger Survived!")
    else:
        st.error("The model predicts: Passenger Did Not Survive.")

    st.write(
        f"Survival Probability: {probability[1] * 100:.2f}%"
    )

    st.write(
        f"Non-Survival Probability: {probability[0] * 100:.2f}%"
    )

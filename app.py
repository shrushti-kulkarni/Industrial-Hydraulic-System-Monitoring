
import streamlit as st
import pandas as pd
import joblib

model = joblib.load("hydraulic_pump_model.pkl")
features = joblib.load("hydraulic_feature_names.pkl")

st.title("Industrial Hydraulic System Monitoring")
st.write("Machine Learning Based Pump Leakage Detection")

st.subheader("Upload Sensor Feature Data")

uploaded_file = st.file_uploader(
    "Upload CSV file containing 85 sensor features",
    type=["csv"]
)

if uploaded_file is not None:

    data = pd.read_csv(uploaded_file)

    if list(data.columns) != features:
        st.error("Please upload a CSV with the correct 85 features in the correct order.")

    else:
        predictions = model.predict(data)

        labels = {
            0: "No Leakage",
            1: "Weak Leakage",
            2: "Severe Leakage"
        }

        st.subheader("Prediction Results")

        for i, prediction in enumerate(predictions):
            st.write(f"Cycle {i+1}: {labels[prediction]}")

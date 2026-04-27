import streamlit as st
import numpy as np
import joblib

# Load trained model
model = joblib.load("xgb_model.pkl")

# Title
st.title("Concrete Compressive Strength Prediction")
st.write("Enter the material properties below:")

# Input fields
cement = st.number_input("Cement (kg/m³)", min_value=0.0)
slag = st.number_input("Blast Furnace Slag (kg/m³)", min_value=0.0)
fly_ash = st.number_input("Fly Ash (kg/m³)", min_value=0.0)
water = st.number_input("Water (kg/m³)", min_value=0.0)
superplasticizer = st.number_input("Superplasticizer (kg/m³)", min_value=0.0)
coarse_agg = st.number_input("Coarse Aggregate (kg/m³)", min_value=0.0)
fine_agg = st.number_input("Fine Aggregate (kg/m³)", min_value=0.0)
age = st.number_input("Age (days)", min_value=1)

# Prediction button
if st.button("Predict Strength"):
    input_data = np.array([[cement, slag, fly_ash, water,
                            superplasticizer, coarse_agg,
                            fine_agg, age]])

    prediction = model.predict(input_data)

    st.success(f"Predicted Concrete Strength: {prediction[0]:.2f} MPa")
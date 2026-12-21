
import streamlit as st
import pandas as pd
import joblib

model = joblib.load("house_price_model.pkl")

st.title("House Price Prediction System")
st.write("Enter House Details")

area = st.number_input("House Area (sq.ft)", min_value=100, value=1500)
bedrooms = st.number_input("Number of Bedrooms", min_value=1, value=2)
bathrooms = st.number_input("Number of Bathrooms", min_value=1, value=2)
age = st.number_input("House Age", min_value=0, value=5)

if st.button("Predict House Price"):
    input_data = pd.DataFrame({
        "Area": [area],
        "Bedrooms": [bedrooms],
        "Bathrooms": [bathrooms],
        "Age": [age]
    })

    prediction = model.predict(input_data)

    st.success(f"Predicted House Price: ₹{prediction[0]:,.2f}")

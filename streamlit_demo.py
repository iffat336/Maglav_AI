
import streamlit as st
import joblib
import numpy as np

model = joblib.load("models/rf_maglev_wheat.pkl")

st.title("MagLev Wheat Yield Predictor (Demo)")
mag = st.slider("Magnetic Field (Tesla)", 0.0, 2.0, 1.0)
hours = st.slider("Exposure Hours per day", 0.5, 8.0, 2.0)
height = st.slider("Levitation Height (mm)", 0.1, 5.0, 1.0)
lag = st.number_input("Previous year yield (tonnes/ha)", value=3.0)
roll = st.number_input("3-year rolling mean yield (tonnes/ha)", value=3.1)

pred = model.predict([[lag, roll, mag, hours, height]])
st.success(f"Predicted yield: {pred[0]:.2f} tonnes/ha")

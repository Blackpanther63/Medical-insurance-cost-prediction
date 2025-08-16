import streamlit as st
import pickle
import numpy as np

# Load model
model = pickle.load(open("medical_insurance_cost_pred.pkl", "rb"))

# Page config
st.set_page_config(page_title="Medical Insurance Prediction Using Machine Learning", page_icon="💊")

# Custom CSS
st.markdown(
    """
    <style>
    .main {
        background-color: #ffffff; /* White background */
    }
    h1 {
        color: #2E86C1; /* Blue heading */
        text-align: center;
        font-size: 40px;
        font-weight: bold;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# Title
st.markdown("<h1>💊 Medical Insurance Cost Prediction Machine Learning</h1>", unsafe_allow_html=True)

# Input fields
age = st.number_input("Age", min_value=1, max_value=100, value=25)
sex = st.selectbox("Sex", ["male", "female"])
bmi = st.number_input("BMI", min_value=10.0, max_value=50.0, value=25.0, format="%.2f")
children = st.number_input("Number of Children", min_value=0, max_value=10, value=0)
smoker = st.selectbox("Smoker", ["yes", "no"])
region = st.selectbox("Region", ["southeast", "southwest", "northwest", "northeast"])

# Encode inputs
sex = 1 if sex == "female" else 0
smoker = 1 if smoker == "yes" else 0
region_map = {"southeast": 1, "southwest": 2, "northwest": 3, "northeast": 4}
region = region_map[region]

input_data = np.array([[age, sex, bmi, children, smoker, region]])

# Prediction
if st.button("Predict Insurance Cost"):
    prediction = model.predict(input_data)
    st.success(f"💰 Predicted Insurance Cost: ${prediction[0]:.2f}")

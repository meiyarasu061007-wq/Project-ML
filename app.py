import streamlit as st
import joblib
import numpy as np

# -----------------------------
# Load Model
# -----------------------------
model = joblib.load("model.pkl")

st.set_page_config(
    page_title="Performance Index Predictor",
    page_icon="📊",
    layout="centered"
)

st.title("📊 Student Performance Index Predictor")
st.write("Enter the student details below to predict the Performance Index.")

st.divider()

# -----------------------------
# User Inputs
# -----------------------------
hours_studied = st.number_input(
    "Hours Studied",
    min_value=0.0,
    max_value=24.0,
    value=5.0,
    step=0.5
)

previous_scores = st.number_input(
    "Previous Scores",
    min_value=0.0,
    max_value=100.0,
    value=70.0,
    step=1.0
)

extracurricular = st.selectbox(
    "Extracurricular Activities",
    ["No", "Yes"]
)

sleep_hours = st.number_input(
    "Sleep Hours",
    min_value=0.0,
    max_value=24.0,
    value=7.0,
    step=0.5
)

sample_papers = st.number_input(
    "Sample Question Papers Practiced",
    min_value=0,
    max_value=20,
    value=5
)

# Convert Yes/No to 1/0
extra = 1 if extracurricular == "Yes" else 0

# -----------------------------
# Prediction
# -----------------------------
if st.button("Predict Performance"):

    input_data = np.array([
        [
            hours_studied,
            previous_scores,
            extra,
            sleep_hours,
            sample_papers
        ]
    ])

    prediction = model.predict(input_data)[0]

    st.success(f"Predicted Performance Index: **{prediction:.2f}**")

    if prediction >= 90:
        st.balloons()
        st.info("Excellent Performance 🎉")
    elif prediction >= 75:
        st.info("Very Good Performance 👍")
    elif prediction >= 60:
        st.warning("Average Performance")
    else:
        st.error("Needs Improvement")

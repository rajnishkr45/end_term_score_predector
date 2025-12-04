import streamlit as st
import pickle
import pandas as pd

# Load Model & Preprocessors
model = pickle.load(open("trained_model.pkl", "rb"))
scaler = pickle.load(open("scaler.pkl", "rb"))
label_encoders = pickle.load(open("label_encoders.pkl", "rb"))

# Page Config
st.set_page_config(page_title="End-Term Score Predictor", page_icon="🎯", layout="centered")

st.title("🎯 End-Term Score Predictor")
st.markdown("#### By - Ashish & Rajnish")


# Input Fields
gender = st.radio("Gender", ["Male", "Female"], horizontal=True)
relationship = st.selectbox("Relationship", ["No Relationship", "Good", "Complicated"])
sports = st.radio("Playing Sports?", ["Yes", "No"], horizontal=True)

social_media = st.slider("Social Media Hours", 0.0, 10.0, 2.0)
study_hours = st.slider("Self Study Hours", 0.0, 10.0, 4.0)
practice_hours = st.slider("Question Practice Hours", 0.0, 10.0, 2.0)
revision_hours = st.slider("Revision Hours", 0.0, 10.0, 2.0)
sleep = st.slider("Sleeping Hours", 0.0, 12.0, 7.0)

total_study = study_hours + practice_hours + revision_hours

# Prepare Input Data
input_df = pd.DataFrame([{
    "Gender": label_encoders["Gender"].transform([gender])[0],
    "Relationship": label_encoders["Relationship"].transform([relationship])[0],
    "Social_Media_Hours": social_media,
    "Self_Study_Hours": study_hours,
    "Question_Practice_Hours": practice_hours,
    "Revision_Hours": revision_hours,
    "Playing_Sports": label_encoders["Playing_Sports"].transform([sports])[0],
    "Sleeping_Hours": sleep,
    "Total_Study_Hours": total_study
}])

scaled_data = scaler.transform(input_df)

# Prediction Button
if st.button("Predict Score", use_container_width=True):
    prediction = model.predict(scaled_data)[0]
    st.success(f"📊 **Predicted End-Term Score:** {prediction:.2f}%")

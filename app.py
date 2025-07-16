import streamlit as st
from predict_page import show_predict_page



page = st.sidebar.selectbox("Predict", ("Predict"))

st.caption("Made with ❤️ by Khatavkar Dhruva Rajendra")
st.caption("From Jaypee Institued of Information Technology, Noida")
st.caption("AICTE ID:-  STU20241908E553D247")
st.caption("For EDUNET Foundation IBM Internship")

if page == "Predict":
    show_predict_page()


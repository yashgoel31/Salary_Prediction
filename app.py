import streamlit as st
from predict_page import show_predict_page



page = st.sidebar.selectbox("Predict", ("Predict"))

st.caption("Made with ❤️ by YASH GOEL")
st.caption("From Jaypee Institute of Information Technology, Noida")


if page == "Predict":
    show_predict_page()


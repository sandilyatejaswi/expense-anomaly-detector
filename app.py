import streamlit as st
from utils import predict_expense

st.title(" Smart Expense Anomaly Detector")

amount = st.number_input("Enter Expense Amount", min_value=0)
category = st.selectbox("Select Category", ["food", "travel", "electronics", "luxury", "shopping"])

if st.button("Check Expense"):
    result = predict_expense(amount, category)
    st.subheader(result)
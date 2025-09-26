import streamlit as st
import pandas as pd
from datetime import datetime

# Initialize session state
if "patients" not in st.session_state:
    st.session_state.patients = []

st.title("🧾 Patient Payment Tracker")

# Input fields
name = st.text_input("Patient Name")
amount = st.number_input("Amount Paid (₱)", min_value=0.0, format="%.2f")
date_input = st.date_input("Payment Date", value=datetime.today())

if st.button("Add Payment"):
    if name and amount > 0:
        date_today = date_input.strftime("%Y-%m-%d")
        st.session_state.patients.append({"Name": name, "Amount": amount, "Date": date_today})
        st.success(f"Added {name} - ₱{amount:.2f} on {date_today}")
    else:
        st.error("Please enter both patient name and amount.")

# Display patients
if st.session_state.patients:
    df = pd.DataFrame(st.session_state.patients)
    st.subheader("📋 Patient List")
    st.dataframe(df)
    total = df["Amount"].sum()
    st.subheader(f"💰 Total Collected: ₱{total:.2f}")

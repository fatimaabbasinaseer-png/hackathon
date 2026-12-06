import streamlit as st
import pandas as pd

st.set_page_config(page_title="Sahulat Dashboard", layout="wide")
st.title("🛒 Sahulat Dashboard")
st.write("Karachi ke Kiryana Stores ka Smart Dashboard")

try:
    customers = pd.read_csv("customers_cleaned.csv")
    payments = pd.read_csv("payments_cleaned.csv")
    st.success("Real Data Load Ho Gaya!")
except:
    st.warning("Sample Data dikhaya ja raha hai - CSV abhi folder me nahi hai")
    customers = pd.DataFrame({
        "Customer": ["Ayesha", "Bilal", "Fatima", "Ali", "Sara"],
        "City": ["Karachi", "Karachi", "Lahore", "Karachi", "Islamabad"],
        "Total_Spent": [5000, 3200, 4500, 2800, 6100]
    })
    payments = pd.DataFrame({
        "Method": ["Cash", "JazzCash", "Card", "Cash", "JazzCash"],
        "Amount": [5000, 3200, 4500, 2800, 6100]
    })

col1, col2, col3 = st.columns(3)
col1.metric("Total Customers", len(customers))
col2.metric("Total Payments", len(payments))
col3.metric("Total Sales", int(customers["Total_Spent"].sum()) if "Total_Spent" in customers.columns else 0)

st.subheader("Customers Data")
st.dataframe(customers)

st.subheader("Payments Data")
st.dataframe(payments)

st.subheader("Sales Chart")
if "Total_Spent" in customers.columns:
    st.bar_chart(customers["Total_Spent"])
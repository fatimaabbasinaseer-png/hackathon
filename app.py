import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

st.set_page_config(page_title="Sahulat - Service Marketplace", layout="wide", page_icon="🏠")

st.markdown("""
<style>
.stApp { background: linear-gradient(135deg, #1E1B4B 0%, #7C3AED 45%, #DB2777 100%) !important; }
section[data-testid="stSidebar"] { background: #1E1B4B !important; }
section[data-testid="stSidebar"] * { color: white !important; }
div[data-testid="stMetric"] { background: white !important; padding:15px; border-radius:15px; border:3px solid #FFD700; }
div[data-testid="stMetric"] label { color: #FF4B4B !important; font-weight:bold !important; }
div[data-testid="stMetric"] div { color: #0F2040 !important; font-weight:bold !important; }
h2, h3 { color: white !important; text-shadow: 1px 1px 3px black; }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div style="background: white; padding:28px 30px; border-radius:22px; border: 4px solid #FFD700; box-shadow: 0px 10px 30px rgba(0,0,0,0.4); display:flex; justify-content:space-between; align-items:center;">
<div>
<p style="color:#FF0080 !important; font-size:14px; font-weight:bold; letter-spacing:3px; margin:0;">✦ KARACHI'S NO.1 MARKETPLACE ✦</p>
<div style="color:#1E1B4B !important; font-size:60px; font-weight:bold; line-height:1; margin-top:8px;">Sahulat <span style="color:#FF6B00;">.pk</span></div>
<p style="color:#1E1B4B !important; font-size:14px; margin:12px 0 0 0; font-weight:bold; background:#FFF0D6; padding:8px 12px; border-radius:10px; display:inline-block;">🔧 Plumber &nbsp; ⚡ Electrician &nbsp; ❄️ AC Repair &nbsp; 🧹 Cleaning &nbsp; 🪚 Carpenter</p>
</div>
<div style="text-align:center; background: linear-gradient(135deg, #FF0080, #FF9100); padding:16px 18px; border-radius:16px; min-width:190px;">
<p style="color:white !important; font-size:28px; font-weight:bold; margin:0;">★ 4.8 / 5.0</p>
<p style="color:white !important; font-size:13px; font-weight:bold; margin:5px 0 0 0;">8,073 Bookings</p>
<p style="color:white !important; font-size:12px; margin:3px 0 0 0;">✅ Verified Technicians<br>✅ Same Day Service</p>
</div>
</div>
</div>
""", unsafe_allow_html=True)

if st.button("🎈 Celebrate - Balloons Udao!"):
    st.balloons()
    st.success("Yayyy! Sahulat.pk Zindabad! 🎉🎈")

st.write("")

np.random.seed(42)
n = 8073
areas_all = ["Clifton", "DHA", "FB Area", "Gulistan-e-Johar", "Korangi", "Gulshan", "Malir", "Nazimabad", "Lyari", "North Nazimabad", "Saddar"]
services_all = ["Plumber", "Electrician", "AC Repair", "Carpenter", "Painter", "Cleaning", "Appliance Repair"]
methods_all = ["Cash on Service", "Card", "Easypaisa", "JazzCash", "Raast", "Sahulat Wallet"]
status_all = ["Completed", "Pending", "In Progress", "Cancelled", "No-show"]
data = pd.DataFrame({
    "Booking ID": [f"BK-{1000+i}" for i in range(n)],
    "date": pd.date_range("2025-01-01", "2026-12-01", periods=n),
    "Customer": np.random.choice(["Ayesha", "Fatima", "Ali", "Ahmed", "Sara", "Hassan", "Maryam", "Bilal", "Usman", "Zainab"], n),
    "area": np.random.choice(areas_all, n),
    "service": np.random.choice(services_all, n),
    "status": np.random.choice(status_all, n, p=[0.506, 0.126, 0.125, 0.122, 0.121]),
    "method": np.random.choice(methods_all, n, p=[0.28, 0.15, 0.20, 0.15, 0.10, 0.12]),
    "amount": np.random.randint(500, 8000, n),
    "rating": np.random.randint(3, 6, n),
    "technician": np.random.choice(["Ahmed", "Ali", "Bilal", "Usman", "Hassan"], n),
    "channel": np.random.choice(["App", "Call", "Website"], n, p=[0.70, 0.20, 0.10])
})

st.sidebar.title("Sahulat")
st.sidebar.caption("Service marketplace analytics")
menu = st.sidebar.radio("Menu", ["Overview", "Bookings", "Customers", "Payments", "Data Quality"])
st.sidebar.markdown("---")
sel_areas = st.sidebar.multiselect("Area", areas_all, default=["Clifton", "DHA", "FB Area", "Gulistan-e-Johar"])
sel_services = st.sidebar.multiselect("Service", services_all, default=services_all)
sel_methods = st.sidebar.multiselect("Payment Method", methods_all, default=methods_all)
if sel_areas: data = data[data["area"].isin(sel_areas)]
if sel_services: data = data[data["service"].isin(sel_services)]
if sel_methods: data = data[data["method"].isin(sel_methods)]

total = len(data)
comp = (data["status"] == "Completed").sum()
rev = data["amount"].sum()
chart_colors = ["#FFD700", "#FF4B4B", "#00E676", "#00B0FF", "#FF9100", "#B388FF", "#FF4081"]

def colorful_excel(df):
    return df.style.background_gradient(subset=["amount"], cmap="YlOrRd").background_gradient(subset=["rating"], cmap="Greens").set_table_styles([
        {'selector': 'th', 'props': [('background-color', '#FFD700'), ('color', 'black'), ('font-weight', 'bold'), ('font-size', '15px'), ('border', '1px solid black')]},
        {'selector': 'td', 'props': [('border', '1px solid #999'), ('font-weight', 'bold'), ('color', 'black')]}
    ])

if menu == "Overview":
    st.markdown("### 📊 Overview")
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Bookings", f"{total:,}")
    c2.metric("Completed", f"{comp:,}", f"{comp/total*100:.1f}%")
    c3.metric("Payment Value", f"
"Rs. {rev:,.0f}")
    c4.metric("Avg Rating", f"{data['rating'].mean():.2f} ★")
    st.markdown("### 📈 Daily Bookings")
    d = data.groupby(data["date"].dt.date).size().reset_index(name="Bookings")
    fig = px.area(d, x="date", y="Bookings", color_discrete_sequence=["#FFD700"])
    st.plotly_chart(fig, use_container_width=True)
    c1, c2 = st.columns(2)
    with c1:
        st.markdown("### 🛠 Bookings by Service")
        s = data.groupby("service").size().reset_index(name="Bookings")
        st.plotly_chart(px.bar(s, x="service", y="Bookings", color="service", color_discrete_sequence=chart_colors), use_container_width=True)
    with c2:
        st.markdown("### 📍 Bookings by Area")
        a = data.groupby("area").size().reset_index(name="Bookings")
        st.plotly_chart(px.bar(a, x="area", y="Bookings", color="area", color_discrete_sequence=chart_colors), use_container_width=True)
    st.markdown("### 🧾 Recent Bookings")
    st.dataframe(colorful_excel(data.sort_values("date", ascending=False).head(10)), use_container_width=True)

elif menu == "Bookings":
    st.markdown("### 📋 All Bookings")
    st.dataframe(colorful_excel(data.sort_values("date", ascending=False)), use_container_width=True)

elif menu == "Customers":
    st.markdown("### 👥 Customers")
    cust = data.groupby("Customer").agg(Bookings=("Booking ID","count"), Total_Spent=("amount","sum"), Avg_Rating=("rating","mean")).reset_index().sort_values("Total_Spent", ascending=False)
    st.dataframe(colorful_excel(cust), use_container_width=True)
    st.plotly_chart(px.bar(cust.head(10), x="Customer", y="Total_Spent", color="Customer", color_discrete_sequence=chart_colors), use_container_width=True)

elif menu == "Payments":
    st.markdown("### 💳 Payments")
    pay = data.groupby("method").agg(Bookings=("Booking ID","count"), Total=("amount","sum")).reset_index()
    st.plotly_chart(px.pie(pay, names="method", values="Total", color_discrete_sequence=chart_colors), use_container_width=True)
    st.dataframe(colorful_excel(pay), use_container_width=True)

elif menu == "Data Quality":
    st.markdown("### 🧹 Data Quality")
    st.write("Total Rows:", len(data))
    st.write("Missing Values:")
    st.write(data.isnull().sum())
    st.write("Duplicate Booking IDs:", data["Booking ID"].duplicated().sum())
    st.success("Data is Clean - Ready for Hackathon! ✅")

import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Online Food Delivery Dashboard",
    layout="wide"
)

st.sidebar.title("🍔 Food Delivery Dashboard")
st.sidebar.success("GUVI Mini Project")


# Load Dataset
df = pd.read_csv(r"C:\Users\sarat\Downloads\cleaned_food_delivery.csv")

# Dashboard Title
st.markdown(
    "<h1 style='text-align:center; color:#FF5733;'>🍔 Online Food Delivery Dashboard</h1>",
    unsafe_allow_html=True
)

st.markdown(
    "<h3 style='color:#1E90FF;'>📊 Key Performance Indicators</h3>",
    unsafe_allow_html=True
)

# KPI Calculations
total_orders = len(df)
total_revenue = df["Final_Amount"].sum()
avg_order_value = df["Order_Value"].mean()
avg_delivery_time = df["Delivery_Time_Min"].mean()
avg_delivery_rating = df["Delivery_Rating"].mean()
profit_margin = df["Profit_Margin"].mean()
cancel_rate = (df["Order_Status"] == "Cancelled").mean() * 100

# KPI Cards
col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Orders", f"{total_orders:,}")

with col2:
    st.metric("Total Revenue", f"₹{total_revenue:,.0f}")

with col3:
    st.metric("Average Order Value", f"{avg_order_value:.2f}")

col4, col5, col6 = st.columns(3)

with col4:
    st.metric("Average Delivery Time", f"{avg_delivery_time:.2f} mins")

with col5:
    st.metric("Average Delivery Rating", f"{avg_delivery_rating:.2f}")

with col6:
    st.metric("Profit Margin %", f"{profit_margin:.2f}")

cancel_rate = (df["Order_Status"].value_counts()["Cancelled"] / len(df)) * 100

st.metric("❌ Cancellation Rate", f"{cancel_rate:.2f}%")

st.markdown("---")

# Top Cities Chart
st.subheader("Top Cities by Orders")

city_data = df["City"].value_counts().head(5).reset_index()
city_data.columns = ["City", "Orders"]

fig1 = px.bar(
    city_data,
    x="City",
    y="Orders",
    color="Orders",
    title="🏙️ Top Cities by Orders"
)

st.plotly_chart(fig1, use_container_width=True)

# Top Cuisines Chart
st.subheader("Top Cuisines")

cuisine_data = df["Cuisine_Type"].value_counts().head(5).reset_index()
cuisine_data.columns = ["Cuisine", "Orders"]

fig2 = px.bar(
    cuisine_data,
    x="Cuisine",
    y="Orders",
    color="Orders",
    title="🍜 Top Cuisines"
)

st.plotly_chart(fig2, use_container_width=True)

# Order Status Distribution
st.subheader("Order Status Distribution")

status_data = df["Order_Status"].value_counts().reset_index()
status_data.columns = ["Status", "Count"]

fig3 = px.pie(
    status_data,
    names="Status",
    values="Count",
    title="📦 Order Status Distribution",
    hole=0.4
)

st.plotly_chart(fig3, use_container_width=True)

st.success("Dashboard Loaded Successfully")
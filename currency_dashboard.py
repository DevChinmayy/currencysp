import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Currency Exchange Dashboard", layout="wide")

dataset = st.sidebar.selectbox(
    "Select Dataset",
    ["2025 Monthly Data", "20 Year Historical Data"]
)

if dataset == "2025 Monthly Data":
    data = pd.read_csv("currency_2025_monthly.csv")
    time_col = "Month"
else:
    data = pd.read_csv("currency_20_year_history.csv")
    time_col = "Year"

currency = st.sidebar.selectbox(
    "Select Currency",
    ["USD_INR", "EUR_INR", "GBP_INR", "JPY_INR"]
)

st.title("💱 Currency Exchange Rate Dashboard")
st.markdown("Short-term vs Long-term Currency Analysis")

tab1, tab2 = st.tabs(["📊 Overview", "📈 Trend Analysis"])

with tab1:
    latest = data[currency].iloc[-1]
    col1, col2 = st.columns(2)
    col1.metric("Latest Rate (₹)", latest)
    col2.metric("Dataset Used", dataset)

with tab2:
    fig, ax = plt.subplots()
    ax.plot(data[time_col], data[currency], marker="o")
    ax.set_xlabel(time_col)
    ax.set_ylabel("Exchange Rate (₹)")
    ax.set_title(f"{currency} Trend")
    st.pyplot(fig)

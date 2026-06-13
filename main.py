import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Air Quality Dashboard",
    layout="wide"
)

st.title("🌍 Air Quality Monitoring Dashboard")

df = pd.read_csv("data/air_quality_logs.csv")

st.metric(
    "Latest Gas Reading",
    df["Gas"].iloc[-1]
)

st.metric(
    "Latest Temperature",
    df["Temperature"].iloc[-1]
)

st.metric(
    "Latest Humidity",
    df["Humidity"].iloc[-1]
)

st.subheader("Gas Trend")

st.line_chart(df["Gas"])

st.subheader("Temperature Trend")

st.line_chart(df["Temperature"])

st.subheader("Humidity Trend")

st.line_chart(df["Humidity"])

st.subheader("Latest Records")

st.dataframe(df.tail(20))
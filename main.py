import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="IoT Air Quality Dashboard",
    page_icon="🌍",
    layout="wide"
)

st.title("🌍 IoT Air Quality & Pollution Monitoring Dashboard")

try:
    df = pd.read_csv("data/air_quality_logs.csv")

    latest = df.iloc[-1]

    gas = latest["Gas"]
    temp = latest["Temperature"]
    humidity = latest["Humidity"]
    status = latest["AQI_Status"]
    alert = latest["Alert"]

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Gas Value", gas)

    with col2:
        st.metric("Temperature (°C)", temp)

    with col3:
        st.metric("Humidity (%)", humidity)

    with col4:
        st.metric("AQI Status", status)

    st.divider()

    st.subheader("Air Quality Status")

    if status == "Good":
        st.success("🟢 Good Air Quality")

    elif status == "Moderate":
        st.warning("🟡 Moderate Air Quality")

    elif status == "Poor":
        st.error("🔴 Poor Air Quality")

    else:
        st.error("⚫ Hazardous Air Quality")

    st.divider()

    st.subheader("Alert System")

    if alert == "YES":
        st.error("🚨 ALERT: Pollution Level Exceeded Safe Threshold")

    else:
        st.success("✅ Air Quality Within Safe Limits")

    st.divider()

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Gas Trend")
        st.line_chart(df["Gas"])

    with col2:
        st.subheader("Temperature Trend")
        st.line_chart(df["Temperature"])

    st.subheader("Humidity Trend")
    st.line_chart(df["Humidity"])

    st.divider()

    st.subheader("Recent Air Quality Records")
    st.dataframe(df.tail(20), use_container_width=True)

    st.write(
        f"Last Updated: {latest['Timestamp']}"
    )

except FileNotFoundError:
    st.error(
        "air_quality_logs.csv not found. Run sensor_simulator.py first."
    )

except Exception as e:
    st.error(f"Error: {e}")
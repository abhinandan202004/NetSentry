import streamlit as st
import pandas as pd
import plotly.express as px

df = pd.read_csv("alert_report.csv")

st.title("NetSentry Dashboard")

st.subheader("Alert Data")
st.dataframe(df)

severity_counts = df["severity"].value_counts()

fig = px.bar(
    x=severity_counts.index,
    y=severity_counts.values,
    labels={"x": "Severity", "y": "Count"},
    title="Alert Severity Distribution"
)

st.plotly_chart(fig)

category_counts = df["category"].value_counts()

pie = px.pie(
    names=category_counts.index,
    values=category_counts.values,
    title="Alert Categories"
)

st.plotly_chart(pie)

anomalies = df[df["anomaly"] == "YES"]

st.subheader("Detected Anomalies")
st.dataframe(anomalies)
import streamlit as st
import pandas as pd
import plotly.express as px
from utils.processor import load_data

st.set_page_config(page_title="Layoff Pulse Tracker", layout="wide")

st.title("AI-Powered Layoff Pulse Tracker")

df = load_data()

st.sidebar.header("Filters")

country = st.sidebar.selectbox(
    "Select Country",
    ["All"] + sorted(df["country"].unique().tolist())
)

if country != "All":
    df = df[df["country"] == country]

st.subheader("Dataset Preview")
st.dataframe(df)

# Total layoffs metric
st.metric("Total Layoffs", int(df["total_laid_off"].sum()))

# Company layoffs
fig1 = px.bar(
    df,
    x="company",
    y="total_laid_off",
    title="Layoffs by Company"
)

st.plotly_chart(fig1, use_container_width=True)

# Country distribution
fig2 = px.pie(
    df,
    names="country",
    values="total_laid_off",
    title="Layoff Distribution by Country"
)

st.plotly_chart(fig2)

# Timeline
df["date"] = pd.to_datetime(df["date"])

timeline = df.groupby("date")["total_laid_off"].sum().reset_index()

fig3 = px.line(
    timeline,
    x="date",
    y="total_laid_off",
    title="Layoff Trend Over Time"
)

st.plotly_chart(fig3, use_container_width=True)

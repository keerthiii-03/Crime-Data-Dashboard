import streamlit as st
import pandas as pd
import plotly.express as px

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Crime Data Dashboard",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- LOAD DATA ----------------
df = pd.read_csv("crime_data.csv")

# ---------------- TITLE ----------------
st.title("🚔 Crime Data Analysis Dashboard")
st.markdown("Interactive dashboard for analyzing crime patterns across states, years, and crime types.")

# ---------------- SIDEBAR FILTERS ----------------
st.sidebar.header("🔍 Filter Options")

state_filter = st.sidebar.multiselect(
    "Select State",
    options=df["State"].unique(),
    default=df["State"].unique()
)

crime_filter = st.sidebar.multiselect(
    "Select Crime Type",
    options=df["Crime_Type"].unique(),
    default=df["Crime_Type"].unique()
)

year_filter = st.sidebar.multiselect(
    "Select Year",
    options=sorted(df["Year"].unique()),
    default=sorted(df["Year"].unique())
)

filtered_df = df[
    (df["State"].isin(state_filter)) &
    (df["Crime_Type"].isin(crime_filter)) &
    (df["Year"].isin(year_filter))
]

# ---------------- KPI METRICS ----------------
total_crimes = filtered_df["Crime_Count"].sum()
max_state = filtered_df.groupby("State")["Crime_Count"].sum().idxmax()
max_crime = filtered_df.groupby("Crime_Type")["Crime_Count"].sum().idxmax()

col1, col2, col3 = st.columns(3)
col1.metric("🚨 Total Crimes", f"{total_crimes}")
col2.metric("📍 Highest Crime State", max_state)
col3.metric("⚠️ Most Frequent Crime", max_crime)

st.markdown("---")

# ---------------- BAR CHART ----------------
st.subheader("📊 Crime Count by State")

bar_fig = px.bar(
    filtered_df,
    x="State",
    y="Crime_Count",
    color="Crime_Type",
    title="Crime Distribution by State",
    color_discrete_map={
        "Theft": "orange",
        "Murder": "red",
        "Robbery": "purple",
        "Assault": "blue"
    },
    template="plotly_dark"
)

st.plotly_chart(bar_fig, use_container_width=True)

# ---------------- LINE CHART ----------------
st.subheader("📈 Year-wise Crime Trend")

line_fig = px.line(
    filtered_df,
    x="Year",
    y="Crime_Count",
    color="Crime_Type",
    markers=True,
    title="Crime Trend Over Years",
    color_discrete_map={
        "Theft": "orange",
        "Murder": "red",
        "Robbery": "purple",
        "Assault": "blue"
    },
    template="plotly_dark"
)

st.plotly_chart(line_fig, use_container_width=True)

# ---------------- DATA TABLE ----------------
st.subheader("📋 Crime Data Table")
st.dataframe(filtered_df, use_container_width=True)

# ---------------- FOOTER ----------------
st.markdown("---")
st.markdown("✅ **Project:** Crime Data Dashboard | **Tools:** Python, Pandas, Plotly, Streamlit")
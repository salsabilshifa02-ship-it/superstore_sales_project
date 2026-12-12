import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="Superstore Sales & Profit Dashboard", layout="wide")
st.title("Superstore Sales & Profit Analytics")

@st.cache_data
def load_data():
    df = pd.read_csv("data_clean.csv")
    df["Order Date"] = pd.to_datetime(df["Order Date"], errors="coerce")
    df = df.dropna(subset=["Order Date", "Sales", "Profit"])
    if "Order Month" not in df.columns:
        df["Order Month"] = df["Order Date"].dt.to_period("M").astype(str)
    return df

df = load_data()

# Sidebar Filters
st.sidebar.header("Filters")
regions = st.sidebar.multiselect(
    "Region",
    options=sorted(df["Region"].dropna().unique()),
    default=sorted(df["Region"].dropna().unique()),
)
categories = st.sidebar.multiselect(
    "Category",
    options=sorted(df["Category"].dropna().unique()),
    default=sorted(df["Category"].dropna().unique()),
)

filtered_df = df[df["Region"].isin(regions) & df["Category"].isin(categories)]

# Top KPI Cards
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Sales", f"${filtered_df['Sales'].sum():,.0f}")
col2.metric("Total Profit", f"${filtered_df['Profit'].sum():,.0f}")
col3.metric("Total Orders", f"{len(filtered_df):,}")
avg_disc = filtered_df["Discount"].mean() * 100 if len(filtered_df) else 0
col4.metric("Avg. Discount", f"{avg_disc:.1f}%")

# Chart 1: Monthly Trend
monthly = (
    filtered_df.groupby("Order Month", as_index=False)[["Sales", "Profit"]]
    .sum()
    .sort_values("Order Month")
)
fig_trend = px.line(
    monthly,
    x="Order Month",
    y=["Sales", "Profit"],
    markers=True,
    title="Monthly Sales & Profit Trend",
)
st.plotly_chart(fig_trend, use_container_width=True)

# Charts 2 & 3
c1, c2 = st.columns(2)
reg_sales = (
    filtered_df.groupby("Region", as_index=False)["Sales"]
    .sum()
    .sort_values("Sales", ascending=False)
)
fig_reg = px.bar(reg_sales, x="Region", y="Sales", title="Sales by Region")
c1.plotly_chart(fig_reg, use_container_width=True)

cat_perf = (
    filtered_df.groupby("Category", as_index=False)[["Sales", "Profit"]]
    .sum()
    .sort_values("Profit", ascending=False)
)
fig_cat = px.bar(
    cat_perf, x="Category", y="Profit", color="Category", title="Profit by Category"
)
c2.plotly_chart(fig_cat, use_container_width=True)

# Charts 4 & 5
c3, c4 = st.columns(2)
subcat_profit = (
    filtered_df.groupby("Sub-Category", as_index=False)["Profit"]
    .sum()
    .sort_values("Profit", ascending=False)
    .head(10)
)
fig_sub = px.bar(
    subcat_profit,
    x="Profit",
    y="Sub-Category",
    orientation="h",
    title="Top 10 Sub-Categories by Profit",
)
c3.plotly_chart(fig_sub, use_container_width=True)

fig_disc = px.scatter(
    filtered_df,
    x="Discount",
    y="Profit",
    color="Category",
    hover_data=["Sub-Category", "Sales"],
    title="Discount vs. Profit",
)
c4.plotly_chart(fig_disc, use_container_width=True)

# CSV Download
st.download_button(
    label="Download Filtered Data (CSV)",
    data=filtered_df.to_csv(index=False).encode("utf-8"),
    file_name="filtered_superstore.csv",
    mime="text/csv",
)
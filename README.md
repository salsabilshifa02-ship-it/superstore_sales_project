# Superstore Sales & Profit Analytics

## Problem
Analyze Superstore sales, profit, discount impact, and regional/monthly trends to answer two business questions:
1. How do Category and Sub-Category affect Profit and Discount performance?
2. How do monthly Sales and Profit trend over time, and how much does each Region contribute?

## Data
- Source dataset: `Sample - Superstore.csv` (cleaned into `data_clean.csv`).

## Cleaning
- Removed duplicate rows and parsed `Order Date` and `Ship Date` as dates.
- Dropped rows missing key values (`Order Date`, `Sales`, `Profit`, `Category`, `Sub-Category`, `Region`).
- Created `Order Month` and `Profit Margin (%)`.

## Analysis & Dashboard
Built an interactive Streamlit dashboard with sidebar filters (`Region`, `Category`), KPI cards, CSV download, and 5 interactive Plotly charts:
1. Monthly Sales & Profit Trend
2. Sales by Region
3. Profit by Category
4. Top 10 Sub-Categories by Profit
5. Discount vs. Profit

## Insights
- Higher discounts often reduce profit margins or cause losses in certain sub-categories.
- Sales and profit show clear variations across regions, categories, and months.

## Tools
- Python, Pandas, Plotly, Streamlit, Google Colab, GitHub
import streamlit as st
import pandas as pd
from pathlib import Path

st.set_page_config(
    page_title="FinSight AI",
    page_icon="📊",
    layout="wide"
)

# Load transaction data
data_path = Path(__file__).parent / "data" / "transactions.csv"

df = pd.read_csv(data_path)
df["Date"] = pd.to_datetime(df["Date"])
df["Month"] = df["Date"].dt.strftime("%Y-%m")

st.title("FinSight AI")
st.caption("Personal Finance Analytics Dashboard")

# Month filter
st.sidebar.header("Dashboard Filters")

months = ["All Months"] + sorted(df["Month"].unique().tolist())

selected_month = st.sidebar.selectbox("Select Month", months)

if selected_month != "All Months":
    df = df[df["Month"] == selected_month]

# Financial calculations
income = df.loc[df["Amount"] > 0, "Amount"].sum()
expenses = abs(df.loc[df["Amount"] < 0, "Amount"].sum())
savings = income - expenses
savings_rate = savings / income * 100 if income > 0 else 0

# Financial overview
st.subheader("Financial Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Income", f"${income:,.2f}")
col2.metric("Total Expenses", f"${expenses:,.2f}")
col3.metric("Net Savings", f"${savings:,.2f}")
col4.metric("Savings Rate", f"{savings_rate:.1f}%")

# Spending chart
st.subheader("Spending by Category")

spending = df[df["Amount"] < 0].copy()
spending["Amount"] = spending["Amount"].abs()

category_totals = spending.groupby("Category")["Amount"].sum()

st.bar_chart(category_totals)

# Transaction table
st.subheader("Transaction History")
st.dataframe(df.drop(columns=["Month"]), hide_index=True)

st.caption("Synthetic financial data for demonstration purposes.")

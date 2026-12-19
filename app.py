import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path
import os
from database import load_transactions

st.set_page_config(
    page_title="FinSight AI",
    page_icon="📊",
    layout="wide"
)

# Load transaction data
if os.environ.get("FINSIGHT_DB_PASSWORD"):
    try:
        df = load_transactions()
        source = "PostgreSQL"
    except Exception:
        st.error("Unable to connect to PostgreSQL.")
        st.stop()
else:
    data_path = Path(__file__).parent / "data" / "transactions.csv"
    df = pd.read_csv(data_path)
    source = "Demo CSV"

st.sidebar.caption(f"Data source: {source}")
df["Date"] = pd.to_datetime(df["Date"])
df["Month"] = df["Date"].dt.strftime("%Y-%m")

all_transactions = df.copy()

# Sidebar
st.sidebar.title("FinSight AI")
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

# Header
st.title("FinSight AI")
st.caption("Personal Finance & Spending Intelligence")

st.subheader("Financial Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Income", f"${income:,.2f}", border=True)
col2.metric("Total Expenses", f"${expenses:,.2f}", border=True)
col3.metric("Net Savings", f"${savings:,.2f}", border=True)
col4.metric("Savings Rate", f"{savings_rate:.1f}%", border=True)

st.divider()

# Spending data
spending = df[df["Amount"] < 0].copy()
spending["Amount"] = spending["Amount"].abs()

category_totals = spending.groupby(
    "Category", as_index=False
)["Amount"].sum()

# Financial charts
left, right = st.columns(2)

with left:
    st.subheader("Spending Breakdown")

    donut = px.pie(
        category_totals,
        names="Category",
        values="Amount",
        hole=0.65,
        template="plotly_dark",
        color_discrete_sequence=[
            "#10B981", "#3B82F6", "#8B5CF6",
            "#F59E0B", "#EC4899", "#06B6D4"
        ]
    )

    donut.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)"
    )

    st.plotly_chart(donut, use_container_width=True)

with right:
    st.subheader("Spending by Category")

    bar = px.bar(
        category_totals.sort_values("Amount"),
        x="Amount",
        y="Category",
        orientation="h",
        template="plotly_dark"
    )

    bar.update_traces(marker_color="#10B981")

    bar.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)"
    )

    st.plotly_chart(bar, use_container_width=True)

# Monthly cash flow
st.subheader("Monthly Cash Flow")
st.caption("Full-year income and expense comparison")

monthly_data = all_transactions.assign(
    Income=all_transactions["Amount"].clip(lower=0),
    Expenses=-all_transactions["Amount"].clip(upper=0)
)

monthly = monthly_data.groupby("Month")[
    ["Income", "Expenses"]
].sum().reset_index()

cashflow = px.bar(
    monthly,
    x="Month",
    y=["Income", "Expenses"],
    barmode="group",
    template="plotly_dark",
    color_discrete_sequence=["#10B981", "#EF4444"]
)

cashflow.update_layout(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    yaxis_title="Amount ($)",
    legend_title=""
)

st.plotly_chart(cashflow, use_container_width=True)

# Transaction history
st.subheader("Transaction History")
st.caption(f"{len(df)} transactions")

st.dataframe(
    df.drop(columns=["Month"]),
    hide_index=True
)

st.sidebar.caption("Synthetic financial data | Demo")

st.caption("FinSight AI | Developed by Daniel Bierman")

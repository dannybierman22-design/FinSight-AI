import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path
import os
from database import load_transactions
from categorization import train_model, predict_category
from anomaly_detection import detect_anomalies
from forecasting import forecast_spending
from insights import generate_insights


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

col1, col2 = st.columns(2)
col3, col4 = st.columns(2)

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

st.plotly_chart(donut, width="stretch")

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

st.plotly_chart(bar, width="stretch")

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

st.plotly_chart(cashflow, width="stretch")
# Transaction history
st.subheader("Transaction History")
st.caption(f"{len(df)} transactions")

st.dataframe(
    df.drop(columns=["Month"]),
    hide_index=True
)

st.download_button(
    label="Download Transactions (CSV)",
    data=df.drop(
        columns=["Month"], errors="ignore"
    ).to_csv(index=False).encode("utf-8"),
    file_name="finsight_transactions.csv",
    mime="text/csv"
)
st.sidebar.caption("Synthetic financial data | Demo")

st.divider()

st.subheader("AI Transaction Classification")

st.caption(
    "Automatically predict transaction categories "
    "using machine learning."
)

description = st.text_input(
    "Transaction Description",
    placeholder="Example: Chipotle restaurant"
)

if st.button("Predict Category"):
    if description.strip():
        model = train_model()

        category, score = predict_category(
            model, description
        )

        col1, col2 = st.columns(2)

        col1.metric("Predicted Category", category)
        col2.metric("Model Score", f"{score:.1%}")

        if score < 0.50:
            st.warning(
                "Low model confidence. Verify the category."
            )
    else:
        st.warning("Please enter a transaction description.")

st.caption(
    "Experimental model trained on synthetic examples."
)


st.divider()

st.subheader("Unusual Spending Detection")

st.caption(
    "Identify unusually large expenses using "
    "category-based statistical analysis."
)

anomaly_data = all_transactions.copy()

if st.checkbox("Include simulated $500 unusual expense"):
    demo_month = (
        selected_month
        if selected_month != "All Months"
        else all_transactions["Month"].max()
    )

    simulated = pd.DataFrame([{
        "Transaction_ID": 9999,
        "Date": pd.Timestamp(f"{demo_month}-20"),
        "Month": demo_month,
        "Merchant": "Simulated Restaurant",
        "Category": "Dining",
        "Amount": -500.00
    }])

    anomaly_data = pd.concat(
        [anomaly_data, simulated],
        ignore_index=True
    )

anomalies = detect_anomalies(anomaly_data)

if selected_month != "All Months":
    anomalies = anomalies[
        anomalies["Month"] == selected_month
    ]

st.metric("Unusual Transactions", len(anomalies))

if anomalies.empty:
    st.success("No unusual spending detected.")
else:
    st.warning("Unusual transactions found for review.")

    st.dataframe(
        anomalies[[
            "Date", "Merchant", "Category",
            "Expense", "Upper_Limit"
        ]].round(2),
        hide_index=True
    )

st.caption(
    "Statistical outliers are not necessarily fraud. "
    "Simulated transactions are never saved."
)

st.divider()

st.subheader("Predictive Spending Forecast")

st.caption(
    "Forecast future monthly expenses using "
    "historical transaction data."
)

forecast_history, forecast_results, model_mae, baseline_mae = (
    forecast_spending(all_transactions)
)

col1, col2, col3 = st.columns(3)

col1.metric(
    "Next Month Forecast",
    f"${forecast_results['Spending'].iloc[0]:,.2f}"
)

col2.metric(
    "Model MAE",
    f"${model_mae:,.2f}"
)

col3.metric(
    "Baseline MAE",
    f"${baseline_mae:,.2f}"
)

forecast_chart_data = pd.concat([
    forecast_history.assign(Series="Historical"),
    forecast_results.assign(Series="Forecast")
], ignore_index=True)

forecast_chart = px.line(
    forecast_chart_data,
    x="Month",
    y="Spending",
    color="Series",
    line_dash="Series",
    markers=True,
    template="plotly_dark",
    color_discrete_map={
        "Historical": "#10B981",
        "Forecast": "#3B82F6"
    },
    line_dash_map={
        "Historical": "solid",
        "Forecast": "dash"
    }
)

forecast_chart.update_layout(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    yaxis_title="Monthly Spending ($)",
    xaxis_title="Month",
    legend_title=""
)

st.plotly_chart(forecast_chart, width="stretch")

forecast_table = forecast_results.copy()

forecast_table["Month"] = (
    forecast_table["Month"].dt.strftime("%B %Y")
)

st.dataframe(
    forecast_table,
    hide_index=True
)

st.caption(
    "Experimental linear regression forecast using "
    "the full synthetic dataset. MAE is evaluated "
    "on three historical test months."
)

st.divider()

st.subheader("Automated Financial Insights")

st.caption(
    "Automatically generated observations "
    "based on the selected financial data."
)

financial_insights = generate_insights(df)

if financial_insights:
    for insight in financial_insights:
        st.info(insight)
else:
    st.info("No financial insights available.")

st.caption(
    "Insights are generated through rule-based "
    "data analysis using synthetic financial data."
)
st.caption("FinSight AI | Developed by Daniel Bierman")
import pandas as pd
from pathlib import Path


def detect_anomalies(df):
    expenses = df[df["Amount"] < 0].copy()
    expenses["Expense"] = expenses["Amount"].abs()

    stats = expenses.groupby("Category")["Expense"].agg(
        Sample_Size="count",
        Q1=lambda x: x.quantile(0.25),
        Q3=lambda x: x.quantile(0.75)
    )

    stats["IQR"] = stats["Q3"] - stats["Q1"]

    stats["Upper_Limit"] = (
        stats["Q3"] + 1.5 * stats["IQR"]
    )

    expenses = expenses.join(stats, on="Category")

    anomalies = expenses[
        (expenses["Sample_Size"] >= 8)
        & (expenses["Expense"] > expenses["Upper_Limit"])
    ].copy()

    return anomalies.sort_values(
        "Expense", ascending=False
    )


if __name__ == "__main__":
    data_path = (
        Path(__file__).parent
        / "data"
        / "transactions.csv"
    )

    df = pd.read_csv(data_path)

    test_transaction = pd.DataFrame([{
        "Transaction_ID": 9999,
        "Date": "2025-12-20",
        "Merchant": "Simulated Restaurant",
        "Category": "Dining",
        "Amount": -500.00
    }])

    test_data = pd.concat(
        [df, test_transaction],
        ignore_index=True
    )

    anomalies = detect_anomalies(test_data)

    print("Anomaly Detection Results")
    print(f"Unusual transactions: {len(anomalies)}")

    print(anomalies[
        ["Merchant", "Category", "Expense"]
    ])
import pandas as pd
import numpy as np
from pathlib import Path
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error


def forecast_spending(df, months=3):

    data = df.copy()

    data["Month"] = (
        pd.to_datetime(data["Date"])
        .dt.to_period("M")
        .dt.to_timestamp()
    )

    data["Spending"] = data["Amount"].clip(
        upper=0
    ).abs()

    monthly = data.groupby(
        "Month", as_index=False
    )["Spending"].sum()

    if len(monthly) < 6:
        raise ValueError(
            "At least six months of data are required."
        )

    X = np.arange(len(monthly)).reshape(-1, 1)
    y = monthly["Spending"].to_numpy()

    # Evaluate using the last three historical months
    model = LinearRegression()
    model.fit(X[:-3], y[:-3])

    test_predictions = np.maximum(
        model.predict(X[-3:]), 0
    )

    mae = mean_absolute_error(
        y[-3:], test_predictions
    )

    # Compare against a simple average baseline
    baseline = np.repeat(y[-6:-3].mean(), 3)

    baseline_mae = mean_absolute_error(
        y[-3:], baseline
    )

    # Retrain using all historical data
    model.fit(X, y)

    future_X = np.arange(
        len(monthly),
        len(monthly) + months
    ).reshape(-1, 1)

    predictions = np.maximum(
        model.predict(future_X), 0
    )

    future_dates = pd.date_range(
        start=monthly["Month"].iloc[-1]
        + pd.offsets.MonthBegin(1),
        periods=months,
        freq="MS"
    )

    forecast = pd.DataFrame({
        "Month": future_dates,
        "Spending": predictions.round(2)
    })

    return monthly, forecast, mae, baseline_mae


if __name__ == "__main__":

    data_path = (
        Path(__file__).parent
        / "data"
        / "transactions.csv"
    )

    df = pd.read_csv(data_path)

    history, forecast, mae, baseline_mae = (
        forecast_spending(df)
    )

    print("FinSight AI - Spending Forecast")
    print(forecast)

    print(f"Model MAE: ${mae:,.2f}")
    print(f"Baseline MAE: ${baseline_mae:,.2f}")
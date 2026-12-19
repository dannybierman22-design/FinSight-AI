import pandas as pd


def generate_insights(df):

    insights = []

    income = df.loc[
        df["Amount"] > 0, "Amount"
    ].sum()

    expenses = df.loc[
        df["Amount"] < 0
    ].copy()

    expenses["Spending"] = expenses["Amount"].abs()

    total_expenses = expenses["Spending"].sum()

    savings = income - total_expenses

    if income > 0:
        savings_rate = savings / income * 100

        insights.append(
            f"Net savings were ${savings:,.2f}, "
            f"representing {savings_rate:.1f}% of income."
        )

    if total_expenses > 0:

        categories = expenses.groupby(
            "Category"
        )["Spending"].sum()

        top_category = categories.idxmax()
        top_amount = categories.max()

        percentage = top_amount / total_expenses * 100

        insights.append(
            f"{top_category} was the largest spending "
            f"category at ${top_amount:,.2f}, accounting "
            f"for {percentage:.1f}% of total expenses."
        )

        largest = expenses.loc[
            expenses["Spending"].idxmax()
        ]

        insights.append(
            f"The largest individual expense was "
            f"${largest['Spending']:,.2f} "
            f"at {largest['Merchant']}."
        )

        average = expenses["Spending"].mean()

        insights.append(
            f"The average expense was ${average:,.2f} "
            f"across {len(expenses)} spending transactions."
        )

    if savings > 0:
        insights.append(
            "Income exceeded expenses during "
            "the selected period."
        )

    elif savings < 0:
        insights.append(
            "Expenses exceeded income during "
            "the selected period."
        )

    return insights
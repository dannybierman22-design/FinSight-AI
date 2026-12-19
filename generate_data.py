import pandas as pd
import random
from pathlib import Path

random.seed(42)

transactions = []

categories = {
    "Groceries": ["Walmart", "Costco", "Target"],
    "Dining": ["Chipotle", "McDonald's", "Starbucks"],
    "Transportation": ["Shell", "Uber", "Exxon"],
    "Entertainment": ["Netflix", "Spotify", "AMC"],
    "Shopping": ["Amazon", "Nike", "Best Buy"]
}

for month in range(1, 13):

    # Monthly income
    for day in [1, 15]:
        transactions.append([
            f"2025-{month:02d}-{day:02d}",
            "Paycheck",
            "Income",
            1625.00
        ])

    # Monthly rent
    transactions.append([
        f"2025-{month:02d}-02",
        "Apartment Rent",
        "Housing",
        -850.00
    ])

    # Random expenses
    for i in range(30):
        category = random.choice(list(categories))
        merchant = random.choice(categories[category])
        day = random.randint(1, 28)
        amount = round(random.uniform(5, 100), 2)

        transactions.append([
            f"2025-{month:02d}-{day:02d}",
            merchant,
            category,
            -amount
        ])

df = pd.DataFrame(
    transactions,
    columns=["Date", "Merchant", "Category", "Amount"]
)

df = df.sort_values("Date").reset_index(drop=True)

df.insert(0, "Transaction_ID", range(1, len(df) + 1))

data_folder = Path(__file__).parent / "data"
data_folder.mkdir(exist_ok=True)

df.to_csv(data_folder / "transactions.csv", index=False)

print(f"Successfully generated {len(df)} transactions!")

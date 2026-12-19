import os
import pandas as pd
from sqlalchemy import create_engine, URL, text


def load_transactions():

    password = os.environ["FINSIGHT_DB_PASSWORD"]

    connection_url = URL.create(
        "postgresql+psycopg",
        username="finsight_reader",
        password=password,
        host="localhost",
        port=2005,
        database="finsight_db"
    )

    engine = create_engine(connection_url)

    query = text("""
        SELECT
            transaction_id AS "Transaction_ID",
            transaction_date AS "Date",
            merchant AS "Merchant",
            category AS "Category",
            amount AS "Amount"
        FROM public.transactions
        ORDER BY transaction_date, transaction_id
    """)

    try:
        with engine.connect() as connection:
            df = pd.read_sql_query(query, connection)

        return df

    finally:
        engine.dispose()


if __name__ == "__main__":
    df = load_transactions()

    print("Successfully connected to PostgreSQL!")
    print(f"Transactions loaded: {len(df)}")
    print(df.head())
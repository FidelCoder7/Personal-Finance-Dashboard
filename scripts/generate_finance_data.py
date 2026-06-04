import pandas as pd
import random
from datetime import datetime, timedelta

categories = [
    "Rent",
    "Food",
    "Transport",
    "Utilities",
    "Entertainment",
    "Healthcare",
    "Shopping",
    "Salary",
    "Freelance"
]

transaction_types = [
    "Income",
    "Expense"
]

rows = []

start_date = datetime(2025, 1, 1)

for transaction_id in range(1, 1001):

    date = start_date + timedelta(
        days=random.randint(0, 364)
    )

    t_type = random.choice(transaction_types)

    if t_type == "Income":

        category = random.choice(
            ["Salary", "Freelance"]
        )

        amount = random.randint(
            30000,
            250000
        )

    else:

        category = random.choice([
            "Rent",
            "Food",
            "Transport",
            "Utilities",
            "Entertainment",
            "Healthcare",
            "Shopping"
        ])

        amount = random.randint(
            500,
            50000
        )

    rows.append([
        transaction_id,
        date.strftime("%Y-%m-%d"),
        t_type,
        category,
        amount
    ])

df = pd.DataFrame(
    rows,
    columns=[
        "Transaction_ID",
        "Date",
        "Type",
        "Category",
        "Amount"
    ]
)

df.to_csv(
    "data/raw/finance_data.csv",
    index=False
)

print("Finance dataset generated.")

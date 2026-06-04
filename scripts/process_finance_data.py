import pandas as pd

df = pd.read_csv(
    "data/raw/finance_data.csv"
)

df["Date"] = pd.to_datetime(
    df["Date"]
)

df["Month"] = (
    df["Date"]
    .dt.strftime("%B")
)

df.to_csv(
    "data/processed/finance_data_clean.csv",
    index=False
)

print("Finance data processed.")

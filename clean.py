import pandas as pd

df = pd.read_csv("retail.csv", dtype={"Invoice": str, "StockCode": str})

df = df.drop_duplicates()
df = df[df["Price"] > 0]
df = df[df["StockCode"].str.match(r"\d{5}")]   # drops postage, fees, etc.
df["Revenue"] = df["Quantity"] * df["Price"]
df["Description"] = df.groupby("StockCode")["Description"].transform("max")

sales = df[df["Quantity"] > 0]
returns = df[df["Quantity"] < 0]

sales.to_csv("sales.csv", index=False)
returns.to_csv("returns.csv", index=False)

print("Sales rows:", len(sales))
print("Return rows:", len(returns))
print("Sales revenue:", round(sales["Revenue"].sum(), 2))
print("Returned value:", round(-returns["Revenue"].sum(), 2))
print("Missing descriptions:", df["Description"].isna().sum())
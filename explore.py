import pandas as pd

print("Loading... this can take a few minutes")
sheets = pd.read_excel("online_retail_II.xlsx", sheet_name=None)
df = pd.concat(sheets.values(), ignore_index=True)
df.to_csv("retail.csv", index=False)

df.info()
print(df.isna().sum())
print("Duplicates:", df.duplicated().sum())
print("Negative quantities:", (df["Quantity"] < 0).sum())
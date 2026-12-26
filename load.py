import pandas as pd
from sqlalchemy import create_engine

engine = create_engine("postgresql+psycopg://postgres:retail@localhost:5433/retail")

for name in ["sales", "returns"]:
    df = pd.read_csv(f"{name}.csv", dtype={"Invoice": str, "StockCode": str},
                     parse_dates=["InvoiceDate"])
    df.columns = df.columns.str.lower().str.replace(" ", "_")
    df.to_sql(name, engine, if_exists="replace", index=False, chunksize=10000)
    print(name, "loaded:", len(df))
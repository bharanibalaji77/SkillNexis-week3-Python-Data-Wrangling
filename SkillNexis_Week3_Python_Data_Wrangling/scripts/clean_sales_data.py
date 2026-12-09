import pandas as pd
from pathlib import Path

df = pd.read_csv("data/messy_sales_data.csv")
df["Quantity"] = df["Quantity"].fillna(df["Quantity"].median())
df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
df["City"] = df["City"].fillna(df["City"].mode()[0])
df = df.drop_duplicates()
df["Quantity"] = df["Quantity"].round().astype(int)
df["Order_Date"] = pd.to_datetime(df["Order_Date"])
df["Total_Sales"] = df["Quantity"] * df["Unit_Price"]
df["Order_Month"] = df["Order_Date"].dt.month_name()

Path("outputs").mkdir(exist_ok=True)
df.to_csv("outputs/cleaned_sales_data.csv", index=False)
print("Cleaning complete. See outputs/cleaned_sales_data.csv")

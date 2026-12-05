
import pandas as pd
import random

random.seed(42)

stores = ["Store A", "Store B", "Store C"]
categories = ["Electronics", "Clothing", "Food", "Furniture"]

data = []

for i in range(60):
    data.append([
        i + 1,
        random.choice(stores),
        random.choice(categories),
        random.randint(1, 10),
        random.randint(10, 500)
    ])

df = pd.DataFrame(data, columns=[
    "Transaction_ID",
    "Store",
    "Category",
    "Quantity",
    "Price"
])

df["Revenue"] = df["Quantity"] * df["Price"]

print("ALL SALES TRANSACTIONS")
print(df)

print("\nTOTAL REVENUE")
print(df["Revenue"].sum())

print("\nHIGH REVENUE TRANSACTIONS")
print(df[df["Revenue"] > 1000])

print("\nELECTRONICS SALES")
print(df[df["Category"] == "Electronics"])

print("\nSORTED SALES")
print(df.sort_values("Revenue", ascending=False))

print("\nREVENUE BY STORE")
store_revenue = df.groupby("Store")["Revenue"].sum()
print(store_revenue)

print("\nREVENUE BY CATEGORY")
category_revenue = df.groupby("Category")["Revenue"].sum()
print(category_revenue)

print("\nTOP PERFORMING STORE")
print(store_revenue.idxmax())

print("\nTOP PERFORMING CATEGORY")
print(category_revenue.idxmax())

def classify_sale(revenue):
    if revenue >= 2000:
        return "High"
    elif revenue >= 1000:
        return "Medium"
    else:
        return "Low"

df["Sales_Level"] = df["Revenue"].apply(classify_sale)

print("\nFINAL SALES DATA")
print(df)

print("\nSALES LEVEL COUNTS")
print(df["Sales_Level"].value_counts())

print("\nANALYSIS COMPLETE")

import numpy as np
import pandas as pd

np.random.seed(42)

N_CUSTOMERS = 300
products = ["Laptop", "Wireless Mouse", "Keyboard", "Monitor", "Webcam"]
prices = {"Laptop": 3500, "Wireless Mouse": 120, "Keyboard": 250, "Monitor": 900, "Webcam": 350}

rows = []
today = pd.Timestamp("2026-10-04")

for customer_id in range(1, N_CUSTOMERS + 1):
    n_orders = np.random.poisson(lam=4) + 1
    for _ in range(n_orders):
        days_ago = np.random.randint(0, 365)
        order_date = today - pd.Timedelta(days=days_ago)
        product = np.random.choice(products)
        quantity = np.random.randint(1, 5)
        rows.append({
            "customer_id": customer_id,
            "order_date": order_date,
            "product": product,
            "quantity": quantity,
            "total_amount": quantity * prices[product],
        })

df = pd.DataFrame(rows)
df.to_csv("synthetic_sales.csv", index=False)
print(df.head())
print("\nTotal rows:", len(df))
print("Total customers:", df["customer_id"].nunique())
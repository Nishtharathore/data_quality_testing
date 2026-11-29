from pathlib import Path
import pandas as pd

RAW = Path("data/raw")
OUT = Path("data/sample")
OUT.mkdir(parents=True, exist_ok=True)

orders = pd.read_csv(RAW / "olist_orders_dataset.csv").sample(n=2000, random_state=42)
customers = pd.read_csv(RAW / "olist_customers_dataset.csv")
payments = pd.read_csv(RAW / "olist_order_payments_dataset.csv")

customers = customers[customers["customer_id"].isin(orders["customer_id"])]
payments = payments[payments["order_id"].isin(orders["order_id"])]

orders.to_csv(OUT / "olist_orders_dataset.csv", index=False)
customers.to_csv(OUT / "olist_customers_dataset.csv", index=False)
payments.to_csv(OUT / "olist_order_payments_dataset.csv", index=False)
print(len(orders), len(customers), len(payments))
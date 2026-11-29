# import pandas as pd
#
# for name in ["customers", "orders", "order_payments"]:
#     df = pd.read_csv(f"data/raw/olist_{name}_dataset.csv")
#     print(f"\n=== {name} ===")
#     print(df.shape)
#     # print(df.head(3))
#     print(df.isnull().sum())
#     if name == "orders":
#         print(df["order_status"].unique())
#
# import pandas as pd
#
# orders = pd.read_csv("data/raw/olist_orders_dataset.csv")
# cols = ["order_approved_at", "order_delivered_carrier_date", "order_delivered_customer_date"]
#
# print(orders["order_status"].value_counts().to_string())
# print()
# print(orders.groupby("order_status")[cols].apply(lambda g: g.isnull().sum()).to_string())

# import sqlite3
# conn = sqlite3.connect("warehouse.db")
# for t in ["customers", "orders", "order_payments"]:
#     print(t, conn.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0])

import sqlite3

conn = sqlite3.connect("warehouse.db")
rows = conn.execute("""
    SELECT o.order_id, o.order_status FROM orders o
    LEFT JOIN order_payments p ON o.order_id = p.order_id
    WHERE p.order_id IS NULL
""").fetchall()
print(len(rows))
print(rows)
import json
import sqlite3

conn = sqlite3.connect("warehouse.db")
rows = conn.execute("""
    SELECT order_id FROM orders
    WHERE order_status = 'delivered'
      AND (order_approved_at IS NULL
           OR order_delivered_carrier_date IS NULL
           OR order_delivered_customer_date IS NULL)
""").fetchall()

ids = sorted(r[0] for r in rows)
print(len(ids), "delivered orders with missing dates")

with open("tests/known_issues.json", "w") as f:
    json.dump(ids, f, indent=2)


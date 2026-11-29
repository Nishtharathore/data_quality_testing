import json
import sqlite3

conn = sqlite3.connect("warehouse.db")
rows = conn.execute("""
    SELECT o.order_id, o.order_status FROM orders o
    LEFT JOIN order_payments p ON o.order_id = p.order_id
    WHERE p.order_id IS NULL
""").fetchall()
print(len(rows))
print(rows)

with open("tests/known_no_payment.json", "w") as f:
    json.dump(sorted(r[0] for r in rows), f, indent=2)
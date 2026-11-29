import shutil
import sqlite3

shutil.copy("db/warehouse.db", "db/corrupted.db")
conn = sqlite3.connect("db/corrupted.db")

# 1. Duplicate rows (uniqueness)
conn.execute("INSERT INTO customers SELECT * FROM customers LIMIT 1")
conn.execute("INSERT INTO orders SELECT * FROM orders LIMIT 1")

# 2. Null in a required column (completeness)
conn.execute("UPDATE orders SET customer_id = NULL WHERE rowid = 5")

# 3. Invalid status (validity)
conn.execute("UPDATE orders SET order_status = 'teleported' WHERE rowid = 10")

# 4. Negative payment (validity)
conn.execute("UPDATE order_payments SET payment_value = -50 WHERE rowid = 1")

# 5. Delivered order that lost its delivery date (lifecycle)
conn.execute("""
    UPDATE orders SET order_delivered_customer_date = NULL
    WHERE order_id = (
        SELECT order_id FROM orders
        WHERE order_status = 'delivered'
          AND order_approved_at IS NOT NULL
          AND order_delivered_carrier_date IS NOT NULL
          AND order_delivered_customer_date IS NOT NULL
        LIMIT 1)
""")

# 6. Shipped order that lost its carrier date (lifecycle)
conn.execute("""
    UPDATE orders SET order_delivered_carrier_date = NULL
    WHERE order_id = (SELECT order_id FROM orders WHERE order_status = 'shipped' LIMIT 1)
""")

# 7. Orphan payment: points to an order that doesn't exist (integrity)
conn.execute("""
    INSERT INTO order_payments
    (order_id, payment_sequential, payment_type, payment_installments, payment_value)
    VALUES ('fake_order_id', 1, 'credit_card', 1, 100.0)
""")

# 8. Order with no payment (integrity)
conn.execute("""
    INSERT INTO orders SELECT 'order_without_payment', customer_id, order_status,
        order_purchase_timestamp, order_approved_at, order_delivered_carrier_date,
        order_delivered_customer_date, order_estimated_delivery_date, delivery_days
    FROM orders LIMIT 1
""")

conn.commit()
conn.close()
print("corrupted.db created")
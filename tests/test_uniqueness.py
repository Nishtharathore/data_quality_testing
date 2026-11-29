def test_customer_id_is_unique(conn):
    dupes = conn.execute(
        "SELECT customer_id, COUNT(*) FROM customers "
        "GROUP BY customer_id HAVING COUNT(*) > 1"
    ).fetchall()
    assert dupes == []


def test_order_id_is_unique_in_orders(conn):
    dupes = conn.execute(
        "SELECT order_id, COUNT(*) FROM orders "
        "GROUP BY order_id HAVING COUNT(*) > 1"
    ).fetchall()
    assert dupes == []


def test_payment_rows_are_unique_per_order_and_sequence(conn):
    dupes = conn.execute(
        "SELECT order_id, payment_sequential, COUNT(*) FROM order_payments "
        "GROUP BY order_id, payment_sequential HAVING COUNT(*) > 1"
    ).fetchall()
    assert dupes == []
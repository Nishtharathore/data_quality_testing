import json
from pathlib import Path

KNOWN_NO_PAYMENT = set(
    json.loads((Path(__file__).parent / "known_no_payment.json").read_text())
)

def test_every_order_has_a_customer(conn):
    orphans = conn.execute("""
        SELECT o.order_id FROM orders o
        LEFT JOIN customers c ON o.customer_id = c.customer_id
        WHERE c.customer_id IS NULL
    """).fetchall()
    assert orphans == []


def test_every_payment_has_an_order(conn):
    orphans = conn.execute("""
        SELECT p.order_id FROM order_payments p
        LEFT JOIN orders o ON p.order_id = o.order_id
        WHERE o.order_id IS NULL
    """).fetchall()
    assert orphans == []


def test_every_order_has_a_payment(conn):
    orphans = conn.execute("""
        SELECT o.order_id FROM orders o
        LEFT JOIN order_payments p ON o.order_id = p.order_id
        WHERE p.order_id IS NULL
    """).fetchall()
    new_orphans = {r[0] for r in orphans} - KNOWN_NO_PAYMENT
    assert new_orphans == set()

import json
from pathlib import Path

ALLOWED_STATUSES = {
    "created", "approved", "invoiced", "processing",
    "shipped", "delivered", "canceled", "unavailable",
}

KNOWN_ISSUES = set(json.loads((Path(__file__).parent / "known_issues.json").read_text()))


def test_order_status_is_in_allowed_list(conn):
    statuses = {r[0] for r in conn.execute("SELECT DISTINCT order_status FROM orders")}
    assert statuses - ALLOWED_STATUSES == set()


def test_delivered_orders_have_all_dates(conn):
    rows = conn.execute("""
        SELECT order_id FROM orders
        WHERE order_status = 'delivered'
          AND (order_approved_at IS NULL
               OR order_delivered_carrier_date IS NULL
               OR order_delivered_customer_date IS NULL)
    """).fetchall()
    new_violations = {r[0] for r in rows} - KNOWN_ISSUES
    assert new_violations == set()


def test_shipped_orders_have_approval_and_carrier_dates(conn):
    count = conn.execute("""
        SELECT COUNT(*) FROM orders
        WHERE order_status = 'shipped'
          AND (order_approved_at IS NULL OR order_delivered_carrier_date IS NULL)
    """).fetchone()[0]
    assert count == 0


def test_payment_value_is_not_negative(conn):
    count = conn.execute(
        "SELECT COUNT(*) FROM order_payments WHERE payment_value < 0"
    ).fetchone()[0]
    assert count == 0
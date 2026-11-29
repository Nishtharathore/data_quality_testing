import pytest

REQUIRED = {
    "customers": ["customer_id", "customer_unique_id"],
    "orders": ["order_id", "customer_id", "order_status", "order_purchase_timestamp"],
    "order_payments": ["order_id", "payment_type", "payment_value"],
}

CASES = [(t, c) for t, cols in REQUIRED.items() for c in cols]


@pytest.mark.parametrize("table,column", CASES)
def test_required_column_has_no_nulls(conn, table, column):
    nulls = conn.execute(
        f"SELECT COUNT(*) FROM {table} WHERE {column} IS NULL"
    ).fetchone()[0]
    assert nulls == 0
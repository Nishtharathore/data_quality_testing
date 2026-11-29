import pandas as pd
import pytest

DATE_COLUMNS = [
    "order_purchase_timestamp",
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date",
    "order_estimated_delivery_date",
]


@pytest.mark.parametrize("column", DATE_COLUMNS)
def test_date_nulls_match_source(conn, source, column):
    """No date was lost or invented by the conversion."""
    db_nulls = conn.execute(
        f"SELECT COUNT(*) FROM orders WHERE {column} IS NULL"
    ).fetchone()[0]
    assert db_nulls == source["orders"][column].isnull().sum()


@pytest.mark.parametrize("column", DATE_COLUMNS)
def test_date_values_are_valid_timestamps(conn, column):
    bad = conn.execute(
        f"SELECT COUNT(*) FROM orders "
        f"WHERE {column} IS NOT NULL AND datetime({column}) IS NULL"
    ).fetchone()[0]
    assert bad == 0


def test_delivery_days_matches_recomputed_value(conn, source):
    src = source["orders"][["order_id", "order_purchase_timestamp", "order_delivered_customer_date"]].copy()
    delivered = pd.to_datetime(src["order_delivered_customer_date"])
    purchased = pd.to_datetime(src["order_purchase_timestamp"])
    src["expected"] = (delivered - purchased).dt.days

    db = pd.read_sql("SELECT order_id, delivery_days FROM orders", conn)
    merged = db.merge(src[["order_id", "expected"]], on="order_id")
    mismatch = merged[
        merged["delivery_days"].fillna(-999999) != merged["expected"].fillna(-999999)
    ]
    assert mismatch.empty


def test_delivery_days_is_null_when_not_delivered(conn):
    count = conn.execute(
        "SELECT COUNT(*) FROM orders "
        "WHERE order_delivered_customer_date IS NULL AND delivery_days IS NOT NULL"
    ).fetchone()[0]
    assert count == 0


def test_delivery_days_is_never_negative(conn):
    count = conn.execute(
        "SELECT COUNT(*) FROM orders WHERE delivery_days < 0"
    ).fetchone()[0]
    assert count == 0
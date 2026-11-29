import pandas as pd
import pytest

TABLES = ["customers", "orders", "order_payments"]
DERIVED = {"orders": ["delivery_days"]}


@pytest.mark.parametrize("table", TABLES)
def test_row_count_matches_source(conn, source, table):
    db_count = conn.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
    assert db_count == len(source[table])


@pytest.mark.parametrize("table", TABLES)
def test_columns_match_source(conn, source, table):
    db_cols = [row[1] for row in conn.execute(f"PRAGMA table_info({table})")]
    expected = list(source[table].columns) + DERIVED.get(table, [])
    assert db_cols == expected


def test_total_payment_value_matches_source(conn, source):
    db_total = conn.execute("SELECT SUM(payment_value) FROM order_payments").fetchone()[0]
    assert db_total == pytest.approx(source["order_payments"]["payment_value"].sum(), abs=0.01)
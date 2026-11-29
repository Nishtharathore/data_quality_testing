import os
import sqlite3
import pandas as pd
import pytest
from pathlib import Path

print("loading conftest.py")
RAW_DIR = Path(os.getenv("DQ_RAW", "data/raw"))
DB_PATH = Path(os.getenv("DQ_DB", "db/warehouse.db"))


CSV_FILES = {
    "customers": "olist_customers_dataset.csv",
    "orders": "olist_orders_dataset.csv",
    "order_payments": "olist_order_payments_dataset.csv",
}


@pytest.fixture(scope="session")
def conn():
    connection = sqlite3.connect(DB_PATH)
    yield connection
    connection.close()


@pytest.fixture(scope="session")
def source():
    return {name: pd.read_csv(RAW_DIR / f) for name, f in CSV_FILES.items()}
import os
import sqlite3
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = Path(os.getenv("DQ_RAW", ROOT / "data" / "raw"))
DB_PATH = Path(os.getenv("DQ_DB", ROOT / "db" / "warehouse.db"))

TABLES = {
    "customers": "olist_customers_dataset.csv",
    "orders": "olist_orders_dataset.csv",
    "order_payments": "olist_order_payments_dataset.csv",
}

DATE_COLUMNS = [
    "order_purchase_timestamp",
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date",
    "order_estimated_delivery_date",
]


def transform_orders(df):
    df = df.copy()
    for col in DATE_COLUMNS:
        df[col] = pd.to_datetime(df[col], errors="coerce")
    df["delivery_days"] = (
        df["order_delivered_customer_date"] - df["order_purchase_timestamp"]
    ).dt.days.astype("Int64")
    for col in DATE_COLUMNS:
        df[col] = df[col].dt.strftime("%Y-%m-%d %H:%M:%S")
    return df


TRANSFORMS = {"orders": transform_orders}


def run(raw_dir=RAW_DIR, db_path=DB_PATH):
    Path(db_path).parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(db_path) as conn:
        for table, filename in TABLES.items():
            df = pd.read_csv(Path(raw_dir) / filename)
            df = TRANSFORMS.get(table, lambda d: d)(df)
            df.to_sql(table, conn, if_exists="replace", index=False)

if __name__ == "__main__":
    run()
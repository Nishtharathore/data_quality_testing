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


def run(raw_dir=RAW_DIR, db_path=DB_PATH):
    Path(db_path).parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(db_path) as conn:
        for table, filename in TABLES.items():
            df = pd.read_csv(Path(raw_dir) / filename)
            df.to_sql(table, conn, if_exists="replace", index=False)

if __name__ == "__main__":
    run()
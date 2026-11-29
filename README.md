# Data Quality Testing: Olist E-commerce Pipeline

A pytest suite that validates a small ETL pipeline (CSV → pandas transform → SQLite) built on the public Olist e-commerce dataset, and is proven to catch bad data.


## Checks (39 tests)

| Dimension | Verifies |
|---|---|
| Reconciliation | Row counts, columns and total payment value match the source CSVs |
| Uniqueness | No duplicate customer, order or payment keys |
| Completeness | Required columns have no nulls |
| Validity and lifecycle | Allowed order statuses, no negative payments, delivered and shipped orders have the dates their status requires |
| Integrity | Every order has a customer and a payment; every payment has an order |
| Transformation | Dates convert without loss; derived `delivery_days` matches an independent recomputation, is NULL when undelivered and never negative |

## Findings and proof

- The real data has **23 delivered orders** with missing lifecycle dates and **1 delivered order** with no payment. They are baselined in `tests/*.json`, so the suite fails only on new problems.
- `scripts/corrupt.py` plants several kinds of damage in a copy of the database, and the suite catches them.

## Run it

```bash
pip install -r requirements.txt
# Download the Olist CSVs from Kaggle into data/raw/, or use the bundled sample:
export DQ_RAW=data/sample DQ_DB=db/sample.db   # PowerShell: $env:DQ_RAW="data/sample"; $env:DQ_DB="db/sample.db"
python -m pipeline.load
pytest -v
```

For the corrupted run: `python scripts/corrupt.py`, then `DQ_DB=db/corrupted.db pytest -q` (with the full data loaded).

## CI

GitHub Actions (manual trigger) loads a 2,000-order sample, runs the suite and publishes the Allure report to GitHub Pages.

## Data

[Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce), CC BY-NC-SA 4.0.
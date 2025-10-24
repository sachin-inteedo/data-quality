# 🧠 GE Data Quality Framework

This project provides a **reusable, configuration-driven data-quality validation layer** using **Great Expectations** on top of **PySpark**.

## Features
- Data-type–specific expectation suites (JSON)
- Auto-detection of column types
- Configurable null thresholds
- JSON result outputs
- Ready for orchestration via Airflow or Databricks

## Usage
```bash
spark-submit scripts/run_validation.py data/transactions.csv

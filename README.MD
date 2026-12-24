# Microsoft (MSFT) Financial Analytics & Automation Pipeline

Automated Data Analyst workflow built on Microsoft's FY2026 Annual Report disclosures, starting from a consolidated Excel workbook (`Microsoft_DCF_Model.xlsx`) and turning it into a reproducible ETL, QA, SQL, and visualization pipeline.

## Project Structure

```text
msft-financial-analytics/
├── data/
│   ├── raw/
│   │   └── Microsoft_DCF_Model.xlsx
│   └── processed/
│       ├── msft_financials_tidy.csv
│       └── msft_finance.db
├── outputs/
│   ├── qa_report.txt
│   ├── msft_income_margins.png
│   └── msft_balance_health.png
├── src/
│   ├── inspect_excel.py
│   ├── build_tidy_table.py
│   ├── validate_checks.py
│   ├── load_and_query_sql.py
│   ├── run_pipeline.py
│   └── make_charts.py
└── README.md
```

## Charts

![MSFT Income Scale & Operating Margin](outputs/msft_income_margins.png)
![MSFT Balance Sheet Health](outputs/msft_balance_health.png)

## What's Implemented

- **Raw Baseline:** Consolidated `INCOME STATEMENT` (FY2024–FY2026) and `BALANCE SHEET` (FY2025–FY2026) in `data/raw/Microsoft_DCF_Model.xlsx`, with `CASH FLOW STATEMENT` scaffolded for future ingestion.
- **Tidy ETL (`src/build_tidy_table.py`):** Melts wide statement sheets into 79 normalized rows (`statement`, `fiscal_year`, `line_item`, `amount_usd_millions`).
- **Automated QA (`src/validate_checks.py`):** Verifies zero missing/duplicate keys, `Revenue - Cost of Revenue = Gross Profit` (FY2024–FY2026), and `Total Assets = Total Liabilities + Stockholders' Equity` (FY2025–FY2026), writing `outputs/qa_report.txt`.
- **SQLite Layer (`src/load_and_query_sql.py`):** Loads `fact_financials` and exposes `v_income_margins` and `v_balance_health` views.
- **One-Button Runner (`src/run_pipeline.py`):** Executes ETL, QA checks, and SQLite refresh sequentially.
- **Visual Exports (`src/make_charts.py`):** Generates `outputs/msft_income_margins.png` and `outputs/msft_balance_health.png`.

## Key Takeaways (Verified)

- **Operating Leverage:** Operating margin expanded from `44.64%` (FY2024) to `45.62%` (FY2025) to `46.78%` (FY2026), while gross margin moved from `69.76%` to `68.82%` to `67.94%`.
- **Liquidity & Leverage:** Current ratio moved from `1.35` (FY2025) to `1.23` (FY2026), and liabilities-to-equity improved from `0.80` to `0.71`.

## How to Run

```bash
python src/run_pipeline.py
python src/make_charts.py
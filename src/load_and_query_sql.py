from pathlib import Path
import sqlite3
import pandas as pd

csv_path = Path("data/processed/msft_financials_tidy.csv")
db_path = Path("data/processed/msft_finance.db")

df = pd.read_csv(csv_path)

conn = sqlite3.connect(db_path)
try:
    df.to_sql("fact_financials", conn, if_exists="replace", index=False)

    conn.execute("DROP VIEW IF EXISTS v_balance_health;")
    conn.execute("""
        CREATE VIEW v_balance_health AS
        SELECT
            fiscal_year,
            MAX(CASE WHEN line_item = 'Total Current Assets' THEN amount_usd_millions END) AS current_assets_m,
            MAX(CASE WHEN line_item = 'Total Current Liabilities' THEN amount_usd_millions END) AS current_liabilities_m,
            MAX(CASE WHEN line_item = 'Total Assets' THEN amount_usd_millions END) AS total_assets_m,
            MAX(CASE WHEN line_item = 'Total Liabilities' THEN amount_usd_millions END) AS total_liabilities_m,
            MAX(CASE WHEN line_item = 'Total Stockholders'' Equity' THEN amount_usd_millions END) AS equity_m,
            ROUND(
                1.0 * MAX(CASE WHEN line_item = 'Total Current Assets' THEN amount_usd_millions END)
                / MAX(CASE WHEN line_item = 'Total Current Liabilities' THEN amount_usd_millions END),
                2
            ) AS current_ratio,
            ROUND(
                1.0 * MAX(CASE WHEN line_item = 'Total Liabilities' THEN amount_usd_millions END)
                / MAX(CASE WHEN line_item = 'Total Stockholders'' Equity' THEN amount_usd_millions END),
                2
            ) AS debt_to_equity
        FROM fact_financials
        WHERE statement = 'balance_sheet'
        GROUP BY fiscal_year
        ORDER BY fiscal_year;
    """)

    bs_summary = pd.read_sql("SELECT * FROM v_balance_health;", conn)
    print("\n" + bs_summary.to_string(index=False))
finally:
    conn.close()
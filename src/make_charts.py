from pathlib import Path
import sqlite3
import matplotlib.pyplot as plt
import pandas as pd

db_path = Path("data/processed/msft_finance.db")
out_dir = Path("outputs")
out_dir.mkdir(parents=True, exist_ok=True)

conn = sqlite3.connect(db_path)
try:
    inc = pd.read_sql("SELECT * FROM v_income_margins;", conn)
    bs = pd.read_sql("SELECT * FROM v_balance_health;", conn)
finally:
    conn.close()

# Chart 1: Revenue & Operating Income ($B) + Operating Margin (%)
fig, ax1 = plt.subplots(figsize=(8, 4.5))
x = inc["fiscal_year"]
rev_b = inc["revenue_m"] / 1000.0
op_b = inc["operating_income_m"] / 1000.0

ax1.bar(x, rev_b, width=0.45, label="Revenue ($B)")
ax1.bar(x, op_b, width=0.45, label="Operating Income ($B)")
ax1.set_ylabel("USD Billions")
ax1.set_title("MSFT Income Scale & Operating Margin (FY2024–FY2026)")

ax2 = ax1.twinx()
ax2.plot(x, inc["operating_margin_pct"], marker="o", linewidth=2, label="Operating Margin (%)")
ax2.set_ylabel("Operating Margin (%)")

fig.tight_layout()
plt.savefig(out_dir / "msft_income_margins.png", dpi=150)
plt.close()

# Chart 2: Current Ratio & Debt-to-Equity (FY2025–FY2026)
fig, ax = plt.subplots(figsize=(6.5, 4))
width = 0.35
idx = range(len(bs))
ax.bar([i - width / 2 for i in idx], bs["current_ratio"], width=width, label="Current Ratio")
ax.bar([i + width / 2 for i in idx], bs["debt_to_equity"], width=width, label="Debt-to-Equity")
ax.set_xticks(list(idx))
ax.set_xticklabels(bs["fiscal_year"])
ax.axhline(1.0, linestyle="--", linewidth=1, label="1.0x Benchmark")
ax.set_title("MSFT Balance Sheet Health (FY2025–FY2026)")
ax.legend()

fig.tight_layout()
plt.savefig(out_dir / "msft_balance_health.png", dpi=150)
plt.close()

print("Saved charts to outputs/msft_income_margins.png and outputs/msft_balance_health.png")
from pathlib import Path
import pandas as pd

csv_path = Path("data/processed/msft_financials_tidy.csv")
df = pd.read_csv(csv_path)

errors = []

# 1. Check for missing or duplicate statement/year/line_item rows
if df["amount_usd_millions"].isna().any():
    errors.append("Found blank/NaN amounts in tidy CSV.")

dupes = df.duplicated(subset=["statement", "fiscal_year", "line_item"]).sum()
if dupes > 0:
    errors.append(f"Found {dupes} duplicate statement/year/line_item rows.")

# Pivot for easy math checks
piv = df.pivot_table(
    index=["statement", "line_item"],
    columns="fiscal_year",
    values="amount_usd_millions",
    aggfunc="first",
)

def get_val(statement, line_item, year):
    return float(piv.loc[(statement, line_item), year])

# 2. Income Statement check: Revenue - Cost of Revenue == Gross Profit
for fy in ["FY2024", "FY2025", "FY2026"]:
    rev = get_val("income_statement", "Revenue", fy)
    cor = get_val("income_statement", "Cost of Revenue", fy)
    gp = get_val("income_statement", "Gross Profit", fy)
    diff = (rev - cor) - gp
    print(f"[IS {fy}] Rev - COR - GP = {diff}")
    if abs(diff) > 1e-6:
        errors.append(f"Income Statement mismatch in {fy}: diff={diff}")

# 3. Balance Sheet check: Total Assets == Total Liabilities and Stockholders' Equity
for fy in ["FY2025", "FY2026"]:
    ta = get_val("balance_sheet", "Total Assets", fy)
    tl_eq = get_val("balance_sheet", "Total Liabilities and Stockholders' Equity", fy)
    diff = ta - tl_eq
    print(f"[BS {fy}] Assets - (L+E) = {diff}")
    if abs(diff) > 1e-6:
        errors.append(f"Balance Sheet out of balance in {fy}: diff={diff}")

# Save a simple QA report
report_path = Path("outputs/qa_report.txt")
report_path.parent.mkdir(parents=True, exist_ok=True)

if errors:
    report_text = "QA STATUS: FAIL\n" + "\n".join(f"- {e}" for e in errors)
    report_path.write_text(report_text, encoding="utf-8")
    print("\n" + report_text)
    raise SystemExit(1)
else:
    report_text = "QA STATUS: PASS (all Gross Profit and Balance Sheet checks = 0)"
    report_path.write_text(report_text, encoding="utf-8")
    print("\n" + report_text)
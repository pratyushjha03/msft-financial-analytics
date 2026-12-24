from pathlib import Path
import pandas as pd

raw_path = Path("data/raw/Microsoft_DCF_Model.xlsx")
out_path = Path("data/processed/msft_financials_tidy.csv")

sheets_to_melt = ["INCOME STATEMENT", "BALANCE SHEET"]
tidy_frames = []

for sheet in sheets_to_melt:
    df = pd.read_excel(raw_path, sheet_name=sheet)
    id_col = df.columns[0]  # First column: Particulars

    # Clean up extra spaces in column names (like "Particulars ( $ Millions )")
    df = df.rename(columns={c: str(c).strip() for c in df.columns})
    id_col = str(id_col).strip()

    melted = df.melt(
        id_vars=[id_col],
        var_name="fiscal_year",
        value_name="amount_usd_millions",
    )
    melted = melted.rename(columns={id_col: "line_item"})
    melted["statement"] = sheet.lower().replace(" ", "_")
    melted["line_item"] = melted["line_item"].astype(str).str.strip()
    melted["fiscal_year"] = melted["fiscal_year"].astype(str).str.strip()
    melted["amount_usd_millions"] = pd.to_numeric(
        melted["amount_usd_millions"], errors="coerce"
    )

    melted = melted.dropna(subset=["amount_usd_millions"])
    tidy_frames.append(
        melted[["statement", "fiscal_year", "line_item", "amount_usd_millions"]]
    )

tidy_df = pd.concat(tidy_frames, ignore_index=True)
out_path.parent.mkdir(parents=True, exist_ok=True)
tidy_df.to_csv(out_path, index=False)

print(f"Saved {len(tidy_df)} tidy rows to {out_path}")
print(tidy_df.head(8))
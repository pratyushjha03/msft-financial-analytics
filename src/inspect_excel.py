from pathlib import Path
import pandas as pd

file_path = Path("data/raw/Microsoft_DCF_Model.xlsx")
excel_file = pd.ExcelFile(file_path)

print("Sheets found:", excel_file.sheet_names)

for sheet in excel_file.sheet_names:
    df = pd.read_excel(file_path, sheet_name=sheet)
    print(f"\n--- {sheet} (rows: {len(df)}, cols: {len(df.columns)}) ---")
    print(df.head(3))
import subprocess
import sys
from pathlib import Path

py = sys.executable
root = Path(__file__).resolve().parent

scripts = [
    root / "build_tidy_table.py",
    root / "validate_checks.py",
    root / "load_and_query_sql.py",
]

for script in scripts:
    print(f"\n=== Running {script.name} ===")
    result = subprocess.run([py, str(script)], check=False)
    if result.returncode != 0:
        print(f"Pipeline stopped: {script.name} failed.")
        raise SystemExit(result.returncode)

print("\nPipeline complete: tidy CSV -> QA checks -> SQLite views.")
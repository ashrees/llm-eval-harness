"""Print a pass rate table for the newest results file."""

import csv
from pathlib import Path


newest = max(Path("results").glob("*.csv"))
rows = list(csv.DictReader(newest.open(encoding="utf-8")))

print(f"Model: {rows[0]['model']}, prompt version: {rows[0]['prompt_version']}, run: {rows[0]['date']}\n")
print("| Case | Passed | Failed checks |")
print("| --- | --- | --- |")
for case_id in dict.fromkeys(row["id"] for row in rows):
    runs = [row for row in rows if row["id"] == case_id]
    passed = [row for row in runs if row["result"] == "pass"]
    failed = sorted({row["failed_checks"] for row in runs} - {""})
    print(f"| {case_id} | {len(passed)} of {len(runs)} | {', '.join(failed)} |")

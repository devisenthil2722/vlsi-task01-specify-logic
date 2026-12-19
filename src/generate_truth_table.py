"""Original -> output workflow.

Reads  data/practice-data.csv   (original input, never modified)
Writes output/truth_table.csv   (working output, computed from the spec)
        output/truth_table.md   (human-readable table)
"""
import csv, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from spec import controller

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = os.path.join(ROOT, "data", "practice-data.csv")
out_csv = os.path.join(ROOT, "output", "truth_table.csv")
out_md = os.path.join(ROOT, "output", "truth_table.md")

with open(src, newline="") as f:
    rows = list(csv.DictReader(f))

result = []
for r in rows:
    y = controller(r["reset"], r["enable"], r["input_a"], r["input_b"])
    result.append({**r, "computed_output": y,
                   "match": "PASS" if str(y) == r["expected_output"] else "FAIL"})

cols = ["case_id", "reset", "enable", "input_a", "input_b",
        "expected_output", "computed_output", "match"]
with open(out_csv, "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=cols)
    w.writeheader()
    w.writerows(result)

with open(out_md, "w") as f:
    f.write("| " + " | ".join(cols) + " |\n")
    f.write("|" + "---|" * len(cols) + "\n")
    for r in result:
        f.write("| " + " | ".join(str(r[c]) for c in cols) + " |\n")

print(f"{len(result)} rows written; mismatches: {sum(r['match']=='FAIL' for r in result)}")

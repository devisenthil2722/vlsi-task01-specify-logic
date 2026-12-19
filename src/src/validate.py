"""Validation: runs 3+ cases and records expected vs observed vs evidence."""
import csv, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from spec import controller

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
results = []


def record(vid, kind, inputs, expected, observed, evidence):
    status = "PASS" if expected == observed else "FAIL"
    results.append([vid, kind, inputs, expected, observed, status, evidence])
    print(f"{vid} [{kind}] inputs={inputs} expected={expected} observed={observed} -> {status}")


# V01 normal case: whole practice file (16 records) vs spec
rows = list(csv.DictReader(open(os.path.join(ROOT, "data", "practice-data.csv"), newline="")))
bad = [r["case_id"] for r in rows
       if str(controller(r["reset"], r["enable"], r["input_a"], r["input_b"])) != r["expected_output"]]
record("V01", "normal", "all 16 rows of practice-data.csv",
       "0 mismatches", f"{len(bad)} mismatches" + (f" ({bad})" if bad else ""),
       "output/truth_table.csv (match column), validation/validation-log.txt")

# V02 normal case, key row: only reset=0,enable=1,a=1,b=1 drives output high
ones = [r["case_id"] for r in rows if r["expected_output"] == "1"]
record("V02", "normal", "rows with expected_output=1",
       "['T08']", str(ones), "T08 in output/truth_table.csv")

# V03 reset priority: reset=1 with enable=a=b=1 must give 0
record("V03", "constraint (reset priority)", "reset=1,enable=1,a=1,b=1",
       "0", str(controller(1, 1, 1, 1)), "case T16 in practice-data.csv")

# V04 missing input: must be rejected, not silently replaced with 0
try:
    controller(0, 1, "", 1)
    observed = "accepted (silent replacement)"
except ValueError as e:
    observed = "rejected: " + str(e)
record("V04", "empty/missing input", "reset=0,enable=1,input_a=<empty>,input_b=1",
       "rejected: missing value for 'input_a'", observed, "src/spec.py ValueError")

# V05 constraint violation: non-binary value must be rejected
try:
    controller(0, 1, 1, 2)
    observed = "accepted"
except ValueError as e:
    observed = "rejected: " + str(e)
record("V05", "constraint violation", "reset=0,enable=1,input_a=1,input_b=2",
       "rejected: illegal value 2 for 'input_b' (allowed: 0 or 1)",
       observed, "src/spec.py ValueError")

with open(os.path.join(ROOT, "validation", "validation-results.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["validation_id", "type", "inputs", "expected_result",
                "observed_result", "status", "evidence"])
    w.writerows(results)

fails = [r for r in results if r[5] == "FAIL"]
print(f"\n{len(results)-len(fails)}/{len(results)} validation cases passed")
sys.exit(1 if fails else 0)

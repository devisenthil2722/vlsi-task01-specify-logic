# Task 01 – Specify Logic (VLSI Design Internship, Swynex)

> **All data in this repo is synthetic / fictional practice data.** No credentials, personal data or real client information is included.

## 1. Objective
Write the **truth table** and the **clock/reset assumptions** for a simulated digital controller, using `data/practice-data.csv` as input.

## 2. Logic specification
Inputs: `reset`, `enable`, `input_a`, `input_b` (all 1-bit). Output: 1-bit.

```
output = (NOT reset) AND enable AND input_a AND input_b
```

The output is 1 only for `reset=0, enable=1, input_a=1, input_b=1` (case **T08**). This matches all 16 practice rows.

## 3. Truth table

| reset | enable | input_a | input_b | output |
|:-----:|:------:|:-------:|:-------:|:------:|
| 0 | 0 | X | X | 0 |
| 0 | 1 | 0 | X | 0 |
| 0 | 1 | X | 0 | 0 |
| 0 | 1 | 1 | 1 | **1** |
| 1 | X | X | X | 0 |

(X = don't care. Expanded, this is exactly the 16 rows T01–T16.)

## 4. Clock / reset assumptions
The practice CSV has no clock column, so these are documented assumptions:

| Item | Assumption |
|---|---|
| Clock | Single clock `clk`, rising-edge triggered |
| Sampling | Inputs stable around the clock edge; each CSV row is one stable input vector sampled at an edge |
| Reset type | Synchronous, active-high (`reset=1` forces output to 0) |
| Reset priority | Reset overrides enable, input_a, input_b (T09–T16 all = 0) |
| Output timing | Output is registered; truth table shows the steady-state value |
| Input values | Only 0 or 1 are legal; empty or other values are rejected, never silently replaced |
| Power-up | Output undefined until the first reset (assumption) |

## 5. Original-to-output workflow
```
data/practice-data.csv  (original, untouched)
   -> src/generate_truth_table.py (uses src/spec.py)
   -> output/truth_table.csv / .md
   -> src/validate.py
   -> validation/validation-results.csv + validation-log.txt
```

## 6. Validation (expected vs observed vs evidence)

| ID | Type | Expected | Observed | Status |
|---|---|---|---|---|
| V01 | Normal – all 16 rows | 0 mismatches | 0 mismatches | PASS |
| V02 | Normal – only T08 high | ['T08'] | ['T08'] | PASS |
| V03 | Reset priority (reset=1, others=1) | 0 | 0 | PASS |
| V04 | Empty `input_a` | rejected | rejected: missing value for 'input_a' | PASS |
| V05 | Illegal `input_b=2` | rejected | rejected: illegal value 2 for 'input_b' | PASS |

## 7. How to reproduce
Python 3.8+ (standard library only).
```
python3 src/generate_truth_table.py
python3 src/validate.py
```

## 8. Limitations
- Clock/reset behaviour is an assumption; the CSV has no timing information.
- Data files were re-typed from the task material.
- Python validation checks the logic spec, not timing.

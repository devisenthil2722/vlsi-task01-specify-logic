"""Logic specification for the practice controller (single source of truth).

Spec: output = (NOT reset) AND enable AND input_a AND input_b
Reset is active-high and has priority over everything else.
"""

FIELDS = ["reset", "enable", "input_a", "input_b"]


def controller(reset, enable, input_a, input_b):
    """Return the output bit for one set of 1-bit inputs.

    Raises ValueError for missing / non-binary values (no silent replacement).
    """
    values = {"reset": reset, "enable": enable, "input_a": input_a, "input_b": input_b}
    for name, v in values.items():
        if v is None or str(v).strip() == "":
            raise ValueError(f"missing value for '{name}'")
        if str(v).strip() not in ("0", "1"):
            raise ValueError(f"illegal value {v!r} for '{name}' (allowed: 0 or 1)")
    r, e, a, b = (int(str(values[f]).strip()) for f in FIELDS)
    return int((not r) and e and a and b)

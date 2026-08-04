"""Demo stubs for OrderHub billing (Japan sales demo)."""

KNOWN = {
    "E-402": "tax rounding master mismatch",
    "E-517": "pay export batch failure",
}


def describe(code: str) -> str:
    return KNOWN.get(code, "unknown")

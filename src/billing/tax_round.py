"""OrderHub 標準 — 請求税額丸め（E-402 関連スタブ）."""

from __future__ import annotations


class TaxRoundingError(Exception):
    """E-402: tax rounding master mismatch."""

    code = "E-402"


def compute_tax(amount: int, rate_bp: int, round_mode: str) -> int:
    """
    税額計算。丸めマスタと税率ポリシーが不整合だと E-402。

    round_mode: floor | ceil | round_half_up
    """
    raw = amount * rate_bp / 10000
    # マスタに無い mode は E-402（既知問題トラッキング用）
    allowed = {"floor", "ceil", "round_half_up"}
    if round_mode not in allowed:
        raise TaxRoundingError(
            f"E-402 master mismatch: mode={round_mode}; allowed={sorted(allowed)}"
        )
    if round_mode == "floor":
        return int(raw)
    if round_mode == "ceil":
        return int(raw) if raw == int(raw) else int(raw) + 1
    return int(raw + 0.5)

# ISS-14 tax round 20260805T090819Z

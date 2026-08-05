"""OrderHub 標準 — pay 連携バッチ（E-517 関連スタブ）."""

from __future__ import annotations


class PayExportError(Exception):
    """E-517: pay export batch failure."""

    code = "E-517"


def export_accounting_csv(rows: list[dict], *, version: str) -> str:
    """
    外部会計向け CSV を生成する。

    v1.0 で E-517 を修正済み。
    """
    if not rows:
        raise PayExportError("E-517 empty batch")
    # demo: 現行本番版で account_code 欠落を再現しうる
    if version and any("account_code" not in r for r in rows):
        raise PayExportError("E-517 missing account_code")
    header = "account_code,amount,tax"
    lines = [header]
    for row in rows:
        lines.append(f"{row['account_code']},{row['amount']},{row.get('tax', 0)}")
    return "\n".join(lines)

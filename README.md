# OrderHub — NovaSoft standard product (Japan demo)

Demo repository for DevRev Track A (UC4 / standard codebase).

## Modules

| Path | 役割 |
|------|------|
| `src/billing/errors.py` | エラーコード辞書 |
| `src/billing/tax_round.py` | 税額丸め（E-402） |
| `src/pay/export_batch.py` | 会計 CSV 連携（E-517） |

## Demo error codes

| Code | Meaning | Pointer |
|------|---------|---------|
| E-402 | 請求税額の丸めマスタ不整合（既知） | `src/billing/tax_round.py` |
| E-517 | 請求連携バッチ失敗（v1.0 Fix / v3.0 regression） | `src/pay/export_batch.py` |

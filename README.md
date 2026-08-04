# OrderHub — NovaSoft standard product (Japan demo)

Demo repository for DevRev Track A (UC4 / standard codebase).

Do not use real customer names or production credentials.

## Modules

- `src/billing/` — tax / invoice batch
- `src/pay/` — payment export

## Demo error codes

| Code | Meaning |
|------|---------|
| E-402 | 請求税額の丸めマスタ不整合（既知） |
| E-517 | 請求連携バッチ失敗（v3.0 regression 候補） |

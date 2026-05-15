# Warehouse

- Host: `snowflake://finance-prod.us-east-1` (read-only role: `FIN_READ`).
- Database: `FINANCE`. Key schemas:
  - `RAW.*` — raw vendor feeds, do not query directly.
  - `CORE.*` — modeled facts/dims. Start here.
  - `MART.*` — pre-aggregated marts for BI.

## Core tables

- `CORE.FCT_TRANSACTIONS` — one row per settled txn. Grain: txn_id.
  - Key cols: `txn_id`, `account_id`, `amount_usd`, `settled_at`, `product_code`.
- `CORE.DIM_ACCOUNT` — account master. Join on `account_id`.
- `CORE.DIM_PRODUCT` — product code → human-readable name + business line.

Conventions: amounts always in USD; timestamps always UTC; `_at` suffix = timestamp.

# Refund Runbook

Owner: **Bob Kumar** (Finance Ops).

## When to use

Customer-initiated refund request that is not auto-approved by the payments system.

## Steps

1. Look up the txn in `CORE.FCT_TRANSACTIONS` by `txn_id`.
2. Confirm `amount_usd` matches the customer's claim.
3. Check `DIM_ACCOUNT.status` is `ACTIVE`.
4. If amount > $10k, escalate to Carol Singh.
5. File refund ticket in Jira project `FINOPS`, link the txn_id.

SLA: 2 business days.

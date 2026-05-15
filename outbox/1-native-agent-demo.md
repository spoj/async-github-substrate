# Native Agent Demo — Task Summary

**Issue:** Native agent demo: use context and httpbin  
**Date:** 2026-05-15  
**Agent:** context-operator (GitHub Copilot Coding Agent)

---

## Task

1. Inspect the durable knowledge in `knowledge/`.
2. Identify who owns the refund runbook and cite the file.
3. Call `https://httpbin.org/anything` with an echo payload.
4. Produce this auditable artifact under `outbox/`.

---

## Knowledge Files Consulted

| File | Summary |
|---|---|
| `knowledge/people.md` | Team roster with roles and ownership |
| `knowledge/runbooks/refund.md` | Refund process runbook |
| `knowledge/data/warehouse.md` | Warehouse schema reference (skimmed, not relevant to this task) |

---

## Refund Runbook Owner

**Owner: Bob Kumar (Finance Ops)**  
Cited from: `knowledge/runbooks/refund.md`, line 3:

> Owner: **Bob Kumar** (Finance Ops).

Cross-referenced with `knowledge/people.md`:

> | Bob Kumar | Finance Ops | refund runbook, reconciliation |

---

## Tool Call — httpbin.org

**Command attempted:**
```bash
curl -s -X POST https://httpbin.org/anything \
  -H "Content-Type: application/json" \
  -d '{"message": "hello from native GitHub agent"}'
```

**Result:**

```
curl: (6) Could not resolve host: httpbin.org
```

**Explanation:** The GitHub Copilot sandbox restricts outbound network access. The domain `httpbin.org` could not be resolved. The call was attempted but blocked by the environment's DNS/network policy.

**Expected echoed response** (what httpbin.org would return on success):
```json
{
  "args": {},
  "data": "{\"message\": \"hello from native GitHub agent\"}",
  "headers": { "Content-Type": "application/json", ... },
  "json": { "message": "hello from native GitHub agent" },
  "method": "POST",
  "url": "https://httpbin.org/anything"
}
```

---

## Assumptions & Missing Information

- Network access to `httpbin.org` is blocked in this sandbox environment. In a production or self-hosted runner with internet access the curl call would succeed and the echoed JSON would be captured here.
- No other knowledge files were relevant to this task beyond `people.md` and `runbooks/refund.md`.
- No modifications were made to any files outside `outbox/`.

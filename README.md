# async-github-substrate

POC: a GitHub repo as a **context layer** for both sync and async agents.

## Concept

The repository itself is the durable context substrate:

- `knowledge/` — long-lived team knowledge in markdown: people, data schemas, runbooks, business rules.
- `.github/agents/context-operator.agent.md` — a native GitHub Copilot cloud-agent profile that tells the async agent how to use the repo.
- `outbox/` — generated task artifacts for human review.

## Sync use

Clone the repo and point a local coding agent at it. The repo acts like a portable team skill pack.

Example questions:

- Who owns the refund runbook?
- Which warehouse tables should I query for settled transactions?
- What is the escalation path for refunds over $10k?

## Async native GitHub use

This POC uses **GitHub Copilot cloud agent**, not a custom LLM workflow.

Flow:

1. Human opens an Issue with a task.
2. The issue is assigned to `copilot-swe-agent[bot]`, optionally with the custom agent `context-operator`.
3. Copilot cloud agent works in the background.
4. It reads `knowledge/`, optionally calls tools such as shell/curl, writes a markdown artifact under `outbox/`, and opens a PR.
5. Human reviews/approves via the PR.

## Demo task

Ask Copilot to:

1. Read `knowledge/runbooks/refund.md` and identify the refund owner.
2. Call `https://httpbin.org/anything` with an echo payload.
3. Write an auditable result to `outbox/`.
4. Open a PR.

This demonstrates the core idea without real email, SQL, or finance-system access.

## Notes

Native Copilot cloud agent is excellent for async GitHub-native work and PR review. For future issue-thread HITL, we may add a tiny bridge workflow that reassigns/starts Copilot tasks when humans comment, or use the agent tasks API directly.

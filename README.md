# async-github-substrate

POC: a GitHub repo as the **context layer** for both sync and async agents.

## Idea

- `knowledge/` — durable team knowledge in markdown (org, data warehouse, runbooks).
- **Sync use:** clone the repo, point any local coding agent at it. The repo is a portable "skill pack".
- **Async use:** GitHub Actions runs an agent on demand. Humans talk to it via **Issues**.
  - Open an issue tagged `agent`, or `@mention` the bot in a comment.
  - The agent can call tools (POC tool: `httpbin_echo`; later: email, SQL, etc.).
  - HITL: agent can ask clarifying questions in-thread; human replies; agent resumes.

## Demo flow

1. Open issue with the `agent` label, body describes a task.
2. Workflow fires → `agent/run.py` reads the issue thread + knowledge → calls Gemini in a tool loop.
3. Agent either replies with the answer, or posts a question marked `<!-- agent:awaiting-human -->` and stops.
4. Human comments → workflow re-fires → agent reads full thread (its prior state lives in the comments themselves) and continues.

## Layout

```
knowledge/        # team brain, markdown
agent/run.py      # single-file agent (PEP 723, run via `uv run`)
.github/workflows/agent.yml
```

## Local sync use

```bash
uv run agent/run.py --local "who owns the refund runbook?"
```

(Set `GEMINI_API_KEY` in env.)

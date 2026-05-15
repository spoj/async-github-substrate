# /// script
# requires-python = ">=3.11"
# dependencies = [
#     "pydantic-ai-slim[google]>=0.0.20",
#     "requests>=2.31",
#     "PyGithub>=2.3",
# ]
# ///
"""
Async-agent for the async-github-substrate POC.

Modes:
  uv run agent/run.py --local "your task"
  uv run agent/run.py --issue <number>
"""
from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path
from typing import Literal

import requests
from github import Github
from pydantic import BaseModel, Field
from pydantic_ai import Agent

REPO_ROOT = Path(__file__).resolve().parent.parent
KNOWLEDGE_DIR = REPO_ROOT / "knowledge"
MODEL = "google-gla:gemini-2.5-flash"
AWAITING_MARKER = "<!-- agent:awaiting-human -->"
BOT_SIG = "<!-- agent:bot -->"

SYSTEM_PROMPT = """\
You are an async ops agent for a finance team, running inside GitHub Actions
and talking to humans via GitHub issue comments.

You have a `knowledge/` directory of markdown (team, warehouse, runbooks).
Always consult it before answering domain questions.

Rules:
- Use `list_knowledge` / `read_knowledge` to gather context first.
- Return `kind="ask"` if essential info is missing. The `text` should be one precise question. Do NOT guess.
- Return `kind="final"` when you have completed the task. The `text` should be a concise markdown answer. Cite which knowledge files you used.
- The `httpbin_echo` tool is a stand-in for real external tools (email, SQL).
"""


class AgentResult(BaseModel):
    kind: Literal["final", "ask"] = Field(description="Use 'ask' only when human input is required; otherwise use 'final'.")
    text: str = Field(description="Markdown message to post back to the issue.")


agent = Agent(MODEL, system_prompt=SYSTEM_PROMPT, output_type=AgentResult)


@agent.tool_plain
def list_knowledge() -> str:
    """List all markdown files under knowledge/."""
    files = sorted(p.relative_to(REPO_ROOT).as_posix()
                   for p in KNOWLEDGE_DIR.rglob("*.md"))
    return "\n".join(files) if files else "(empty)"


@agent.tool_plain
def read_knowledge(path: str) -> str:
    """Read a file inside knowledge/. Path must start with 'knowledge/'."""
    p = (REPO_ROOT / path).resolve()
    if not str(p).startswith(str(KNOWLEDGE_DIR)) or not p.is_file():
        return f"ERROR: refusing to read {path!r}"
    return p.read_text(encoding="utf-8")


@agent.tool_plain
def httpbin_echo(message: str) -> str:
    """POST a message to httpbin.org and return what it echoed back. Stand-in for real tools."""
    r = requests.post("https://httpbin.org/anything",
                      json={"message": message}, timeout=15)
    r.raise_for_status()
    return r.json().get("json", {}).get("message", "")


# ---------- GitHub I/O ----------

def build_issue_prompt(issue) -> str:
    parts = [f"# Issue #{issue.number}: {issue.title}", "", issue.body or "(no body)",
             "\n---\n## Comment thread\n"]
    for c in issue.get_comments():
        parts.append(f"### @{c.user.login} ({c.created_at:%Y-%m-%d %H:%M}):\n{c.body}\n")
    parts.append(
        "\nRespond to the latest human request. If the most recent bot comment "
        "ended with an awaiting-human question, treat the latest human comment "
        "as the answer and continue."
    )
    return "\n".join(parts)


def post_result(issue, result: AgentResult) -> None:
    if result.kind == "ask":
        body = f"❓ {result.text}\n\n{AWAITING_MARKER}"
    else:
        body = f"{result.text}\n\n{BOT_SIG}"
    issue.create_comment(body)


def run_issue_mode(issue_number: int) -> None:
    gh = Github(os.environ["GITHUB_TOKEN"])
    repo = gh.get_repo(os.environ["GITHUB_REPOSITORY"])
    issue = repo.get_issue(issue_number)
    prompt = build_issue_prompt(issue)
    print(f"--- prompt ---\n{prompt}\n--------------", file=sys.stderr)
    out = agent.run_sync(prompt)
    print(f"--- result ---\n{out.output}\n--------------", file=sys.stderr)
    post_result(issue, out.output)


def main():
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--local", help="Run locally with the given prompt.")
    g.add_argument("--issue", type=int, help="Run against a GitHub issue number.")
    args = ap.parse_args()

    if args.local:
        out = agent.run_sync(args.local)
        print(f"\n[{out.output.kind}]\n{out.output.text}")
    else:
        run_issue_mode(args.issue)


if __name__ == "__main__":
    main()

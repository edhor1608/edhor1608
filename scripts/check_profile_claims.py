#!/usr/bin/env python3

from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class ClaimCheck:
    label: str
    pattern: str
    reason: str


REQUIRED = (
    ClaimCheck("current-role", r"Software Engineer.*AI & Data.*\[vivenu\]\(https://vivenu\.com\)", "Name the current role and employer."),
    ClaimCheck("website", r"\]\(https://edhor\.me/\)", "Link the personal website."),
    ClaimCheck("linkedin", r"\]\(https://www\.linkedin\.com/in/jonas-rohde/\)", "Link the LinkedIn profile."),
    ClaimCheck("agent-tooling", r"\]\(https://github\.com/edhor1608/edhor-stack(?:/[^)]*)?\)", "Link the agent tooling."),
    ClaimCheck("agent-usage", r"\]\(docs/agent-usage\.md\)", "Link the usage breakdown."),
    ClaimCheck("photography", r"\]\(https://github\.com/edhor1608/passepartout(?:/[^)]*)?\)", "Link the photography project."),
    ClaimCheck("writing", r"\]\(https://edhor\.me/blog/[^)]+\)", "Include a published field report."),
)

BANNED = (
    ClaimCheck("private-work", r"github\.com/vivenu/|/Users/|/home/", "Keep private work links and local paths out of the public profile."),
    ClaimCheck("stale-telemetry", r"952 tracked Codex|17\.47B|2026-05-21", "Remove the old usage snapshot."),
)


def check_required(text: str) -> list[ClaimCheck]:
    return [check for check in REQUIRED if not re.search(check.pattern, text, flags=re.I | re.S)]


def check_banned(text: str) -> list[ClaimCheck]:
    return [check for check in BANNED if re.search(check.pattern, text, flags=re.I | re.S)]


def render_results(missing: list[ClaimCheck], stale: list[ClaimCheck]) -> str:
    lines = ["# Profile Claim Check", ""]
    if not missing and not stale:
        lines.append("OK: all required current-workflow claims are present and no stale claims were found.")
        return "\n".join(lines)

    if missing:
        lines.extend(["Missing required claims:", ""])
        for check in missing:
            lines.append(f"- `{check.label}`: {check.reason}")
        lines.append("")

    if stale:
        lines.extend(["Stale or banned claims:", ""])
        for check in stale:
            lines.append(f"- `{check.label}`: {check.reason}")

    return "\n".join(lines).rstrip()


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("readme", nargs="?", default="README.md")
    args = parser.parse_args()

    text = Path(args.readme).read_text()
    missing = check_required(text)
    stale = check_banned(text)
    print(render_results(missing, stale))
    if missing or stale:
        sys.exit(1)


if __name__ == "__main__":
    main()

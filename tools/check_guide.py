"""Check that every bullet in GUIDE.md cites a known fact with its exact URL."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REF = re.compile(r"\[(F\d{2,3})\]\(([^)]+)\)")
UNCONFIRMED = "## What we could not confirm"


def check(guide: str, facts: list[dict]) -> list[str]:
    known = {fact["id"]: fact["url"] for fact in facts}
    problems = []
    used = set()
    in_unconfirmed = False
    for number, line in enumerate(guide.splitlines(), start=1):
        if line.startswith("## "):
            in_unconfirmed = line.strip() == UNCONFIRMED
        if not line.startswith("- ") or in_unconfirmed:
            continue
        refs = REF.findall(line)
        if not refs:
            problems.append(f"line {number}: bullet without a source")
        for fid, url in refs:
            used.add(fid)
            if fid not in known:
                problems.append(f"line {number}: unknown fact {fid}")
            elif url != known[fid]:
                problems.append(f"line {number}: {fid} links to {url}, facts.json has {known[fid]}")
    for fid in known:
        if fid not in used:
            problems.append(f"{fid} is in facts.json but the guide never cites it")
    return problems


def main() -> int:
    facts = json.loads((ROOT / "facts.json").read_text(encoding="utf-8"))
    guide = (ROOT / "GUIDE.md").read_text(encoding="utf-8")
    problems = check(guide, facts)
    for problem in problems:
        print(f"✗ {problem}")
    bullets = sum(1 for line in guide.splitlines() if line.startswith("- "))
    if problems:
        return 1
    print(f"✓ {bullets} bullets in GUIDE.md, every one cites one of {len(facts)} facts")
    return 0


if __name__ == "__main__":
    sys.exit(main())

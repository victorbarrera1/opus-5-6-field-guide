import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

from check_guide import check

FACTS = [{"id": "F01", "url": "https://platform.claude.com/docs/en/a"}]


def test_bullet_with_source_passes():
    assert check("## A\n- Fact.[F01](https://platform.claude.com/docs/en/a)", FACTS) == []


def test_bullet_without_source_fails():
    problems = check("## A\n- Fact with no link.\n- Ok [F01](https://platform.claude.com/docs/en/a)", FACTS)
    assert problems == ["line 2: bullet without a source"]


def test_wrong_url_and_unknown_id_fail():
    problems = check("- A [F01](https://example.com)\n- B [F02](https://x)", FACTS)
    assert any("links to https://example.com" in p for p in problems)
    assert any("unknown fact F02" in p for p in problems)


def test_unused_fact_is_reported():
    assert check("## A\ntext", FACTS) == ["F01 is in facts.json but the guide never cites it"]


def test_unconfirmed_section_needs_no_source():
    text = "- A [F01](https://platform.claude.com/docs/en/a)\n## What we could not confirm\n- Unknown thing."
    assert check(text, FACTS) == []


def test_real_guide_is_clean():
    facts = json.loads((ROOT / "facts.json").read_text(encoding="utf-8"))
    assert check((ROOT / "GUIDE.md").read_text(encoding="utf-8"), facts) == []


def test_three_digit_fact_ids_are_checked():
    facts = [{"id": "F105", "url": "https://code.claude.com/docs/en/b"}]
    assert check("- A [F105](https://code.claude.com/docs/en/b)", facts) == []
    assert any("links to" in p for p in check("- A [F105](https://x)", facts))

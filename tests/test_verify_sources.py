import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

from verify_sources import check_shape, page_url, slug, verify

URL = "https://platform.claude.com/docs/en/build-with-claude/effort#levels"


def test_page_url_drops_anchor_and_adds_md():
    assert page_url(URL) == "https://platform.claude.com/docs/en/build-with-claude/effort.md"
    assert slug(URL) == "build-with-claude_effort.md"


def test_quote_found_in_saved_page(tmp_path):
    (tmp_path / "build-with-claude_effort.md").write_text("Start with `medium`,\n the default.")
    facts = [{"id": "F01", "claim": "c", "url": URL, "quote": "Start with `medium`, the default."}]
    assert verify(facts, tmp_path) == []


def test_missing_quote_is_reported(tmp_path):
    (tmp_path / "build-with-claude_effort.md").write_text("Something else")
    facts = [{"id": "F01", "claim": "c", "url": URL, "quote": "not there"}]
    assert verify(facts, tmp_path) == [f"F01: quote not found on {page_url(URL)}"]


def test_non_official_url_and_duplicates_are_rejected():
    facts = [
        {"id": "F01", "claim": "c", "url": "https://example.com/x", "quote": "q"},
        {"id": "F01", "claim": "c", "url": URL, "quote": "q"},
    ]
    problems = check_shape(facts)
    assert "F01: not an official Anthropic docs URL" in problems
    assert "F01: duplicate id" in problems


def test_every_fact_in_repo_is_well_formed():
    facts = json.loads((ROOT / "facts.json").read_text(encoding="utf-8"))
    assert check_shape(facts) == []
    assert len(facts) >= 70

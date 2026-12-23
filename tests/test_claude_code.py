import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KIT = ROOT / "claude-code"
SKILLS = sorted((KIT / "skills").iterdir())
LINK = re.compile(r"https://[^\s)\]>,]+")
OFFICIAL = ("https://platform.claude.com/docs/", "https://code.claude.com/docs/")


def frontmatter(path: Path) -> dict[str, str]:
    lines = path.read_text(encoding="utf-8").splitlines()
    assert lines[0] == "---", f"{path} must start with ---"
    end = lines.index("---", 1)
    fields = {}
    for line in lines[1:end]:
        key, _, value = line.partition(":")
        fields[key.strip()] = value.strip()
    return fields


def test_there_are_five_skills():
    assert [p.name for p in SKILLS] == [
        "opus56-api-review",
        "opus56-check",
        "opus56-claudemd",
        "opus56-guard",
        "opus56-prompts",
    ]


def test_each_skill_has_valid_frontmatter():
    for folder in SKILLS:
        fields = frontmatter(folder / "SKILL.md")
        assert fields["name"] == folder.name
        assert len(fields["description"]) > 40
        assert fields["disable-model-invocation"] == "true"


def test_kit_links_only_to_checked_pages_or_own_repos():
    checked = {fact["url"].split("#")[0] for fact in json.loads((ROOT / "facts.json").read_text("utf-8"))}
    for path in [*KIT.glob("*.md"), *KIT.glob("skills/*/SKILL.md")]:
        for url in LINK.findall(path.read_text(encoding="utf-8")):
            if url.startswith(OFFICIAL):
                assert url.split("#")[0] in checked, f"{path.name}: {url} is not a page in facts.json"
            else:
                assert url.startswith("https://github.com/victorbarrera1/"), f"{path.name}: {url}"


def test_setup_prompt_lists_every_step_in_both_languages():
    text = (KIT / "setup-prompt.md").read_text(encoding="utf-8")
    blocks = re.findall(r"```text\n(.*?)```", text, re.DOTALL)
    assert len(blocks) == 2
    for block in blocks:
        assert [line[:2] for line in block.splitlines() if re.match(r"\d\. ", line)] == [
            "1.",
            "2.",
            "3.",
            "4.",
            "5.",
            "6.",
            "7.",
            "8.",
        ]
        assert "2.1.354" in block and "claude update" in block and "~/.claude/skills/" in block


def test_setup_prompt_points_to_files_that_exist():
    text = (KIT / "setup-prompt.md").read_text(encoding="utf-8")
    for path in set(re.findall(r"claude-code/[\w./-]+\.md", text)):
        assert (ROOT / path).is_file(), path


def test_guard_hook_json_is_valid():
    text = (KIT / "skills" / "opus56-guard" / "SKILL.md").read_text(encoding="utf-8")
    block = re.search(r"```json\n(.*?)```", text, re.DOTALL).group(1)
    hooks = json.loads(block)["hooks"]
    assert hooks["PostModelSwitch"][0]["matcher"] == "claude-opus-5-6"
    assert hooks["SessionStart"][0]["matcher"] == "compact"

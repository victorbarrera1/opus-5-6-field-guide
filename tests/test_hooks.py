import json
import shutil
import subprocess
from pathlib import Path

import pytest

HOOKS = Path(__file__).resolve().parent.parent / "claude-code" / "skills" / "opus56-claudemd" / "hooks"
pytestmark = pytest.mark.skipif(
    shutil.which("jq") is None or shutil.which("bash") is None, reason="needs bash and jq"
)


def run(script: str, payload: dict, cwd: Path | None = None) -> int:
    result = subprocess.run(
        ["bash", str(HOOKS / script)],
        input=json.dumps(payload),
        capture_output=True,
        text=True,
        cwd=cwd,
        check=False,
    )
    return result.returncode


def bash(command: str, cwd: Path | None = None) -> int:
    return run("block-push-main.sh", {"tool_name": "Bash", "tool_input": {"command": command}}, cwd)


@pytest.fixture
def repo(tmp_path):
    def make(branch: str) -> Path:
        path = tmp_path / branch.replace("/", "-")
        subprocess.run(["git", "init", "-q", "-b", branch, str(path)], check=True)
        return path

    return make


@pytest.mark.parametrize(
    "command",
    [
        "git push origin main",
        "git push -u origin main",
        "git push --force origin main",
        "git push origin +main",
        "git push origin HEAD:main",
        "git push origin feature/x:refs/heads/main",
        "git -C /tmp/app push origin main",
        "cd app && git push origin main",
        "git fetch && git push origin main; echo done",
    ],
)
def test_push_to_main_is_blocked(command, repo):
    assert bash(command, repo("feature/x")) == 2


@pytest.mark.parametrize(
    "command",
    [
        "git push origin feature/login",
        "git push -u origin mainline",
        "docker push registry.local/main",
        "git commit -m 'push to main later'",
        "echo git push origin main is not allowed > notes.txt",
        "git status",
    ],
)
def test_other_commands_pass(command, repo):
    assert bash(command, repo("feature/x")) == 0


def test_bare_push_depends_on_current_branch(repo):
    assert bash("git push", repo("main")) == 2
    assert bash("git push origin", repo("main")) == 2
    assert bash("git push", repo("feature/y")) == 0


def test_protected_branch_can_be_changed(repo, monkeypatch):
    monkeypatch.setenv("PROTECTED_BRANCH", "develop")
    assert bash("git push origin develop", repo("feature/x")) == 2
    assert bash("git push origin main", repo("feature/x")) == 0


def env_edit(path: str) -> int:
    return run("protect-env.sh", {"tool_name": "Edit", "tool_input": {"file_path": path}})


def env_bash(command: str) -> int:
    return run("protect-env.sh", {"tool_name": "Bash", "tool_input": {"command": command}})


def test_env_files_are_protected_from_edits():
    assert env_edit("/app/.env") == 2
    assert env_edit("/app/.env.local") == 2
    assert env_edit("/app/.ENV") == 2
    assert env_edit("/app/.env.example") == 0
    assert env_edit("/app/.envrc") == 0
    assert env_edit("/app/src/env.ts") == 0


@pytest.mark.parametrize(
    "command",
    [
        "echo KEY=1 >> .env",
        "sed -i 's/a/b/' .env",
        "cp .env.example .env",
        "rm .env",
        "tee .env < x",
        "echo x > app/.env.local",
        "echo x > .env && touch .env.example",
        "echo X > .ENV",
        "dd if=/dev/zero of=.env count=1",
        "ln -sf /tmp/x .env",
    ],
)
def test_env_writes_from_bash_are_blocked(command):
    assert env_bash(command) == 2


@pytest.mark.parametrize(
    "command", ["cat .env", "grep KEY .env", "cp .env .env.example", "echo x > .envrc", "ls -a"]
)
def test_env_reads_and_other_files_pass(command):
    assert env_bash(command) == 0


def test_bad_input_blocks():
    result = subprocess.run(
        ["bash", str(HOOKS / "protect-env.sh")], input="not json", capture_output=True, text=True, check=False
    )
    assert result.returncode == 2


def test_push_of_head_follows_current_branch(repo):
    on_main = repo("main")
    for command in [
        "git push origin HEAD",
        "git push -u origin HEAD",
        "git push origin @",
        "git push origin +HEAD",
    ]:
        assert bash(command, on_main) == 2, command
    assert bash("git push -u origin HEAD", repo("feature/z")) == 0


def test_push_all_and_mirror_are_blocked(repo):
    assert bash("git push --all origin", repo("feature/x")) == 2
    assert bash("git push --mirror backup", repo("feature/x")) == 2

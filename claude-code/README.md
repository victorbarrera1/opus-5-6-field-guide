# Claude Code kit for Opus 5.6

A setup prompt, a CLAUDE.md checklist and five skills for Claude Code users moving to Claude
Opus 5.6. Everything here is built from the facts in this guide, each linked to Anthropic's
documentation.

| File | What it is |
| ---- | ---------- |
| [setup-prompt.md](setup-prompt.md) | A prompt to paste into Claude Code, in Spanish and English. It restores your effort, enforces must-hold rules, sets up reminder hooks and installs the skills, asking before each change. |
| [claude-md-checklist.md](claude-md-checklist.md) | What a CLAUDE.md should hold, what to move out and what not to add, with sources. |
| `skills/` | Five skills for `~/.claude/skills`. |

## The skills

Each one runs only when you type it (`disable-model-invocation: true`), and none edits a file
without your yes.

| Command | What it does |
| ------- | ------------ |
| `/opus56-check` | Checks your version, model and the effort Opus 5.6 really uses, and offers to copy your Opus 5.5 level. |
| `/opus56-claudemd [path]` | Reviews a CLAUDE.md, shows each change next to your text, and installs a tested hook for each rule that must always hold. |
| `/opus56-guard` | Adds hooks that repeat your key rules when the session switches to Opus 5.6 and after compaction. |
| `/opus56-api-review [path]` | Finds Claude API settings that return a 400 or behave differently on Opus 5.6. Uses [opus-5-6-lint](https://github.com/victorbarrera1/opus-5-6-lint) if you have it. |
| `/opus56-prompts [behavior or file]` | Matches a behavior in an API app to one of Anthropic's documented Opus 5.6 prompts. Uses [opus-5-6-prompt-kit](https://github.com/victorbarrera1/opus-5-6-prompt-kit) if you have it. |

## Tested hooks

`skills/opus56-claudemd/hooks/` has two `PreToolUse` hooks with tests in `tests/test_hooks.py`:

- `block-push-main.sh` blocks `git push` to `main` (or `PROTECTED_BRANCH`), including `+main`,
  `HEAD:main`, `git -C`, `--all`, `--mirror`, and a plain `git push`, `git push origin HEAD` or
  `@` while on `main`.
- `protect-env.sh` blocks edits and shell writes to `.env` files (in any letter case), and leaves
  `.env.example`, `.env.sample` and `.env.template` alone.

Both need `jq`, and both block the call if `jq` is missing, so a rule never stops holding without
notice. A hook sees only the command as written, so a command wrapped in `bash -c` or a script can
still get around it.

## Install by hand

```bash
git clone https://github.com/victorbarrera1/opus-5-6-field-guide
mkdir -p ~/.claude/skills
cp -R opus-5-6-field-guide/claude-code/skills/opus56-* ~/.claude/skills/
```

`cp -R` replaces skills with the same names. Personal skills work in all your projects on that
machine, but not in Cowork or cloud sessions ([source](https://code.claude.com/docs/en/skills)).

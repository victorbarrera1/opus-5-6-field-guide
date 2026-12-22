# Claude Code kit for Opus 5.6

A setup prompt, a CLAUDE.md checklist and four skills for Claude Code users moving to Claude
Opus 5.6. Everything here is built from the facts in this guide, each linked to Anthropic's
documentation.

| File | What it is |
| ---- | ---------- |
| [setup-prompt.md](setup-prompt.md) | A prompt to paste into Claude Code, in English and Spanish. It installs the skills and reviews your setup, asking before it changes anything. |
| [claude-md-checklist.md](claude-md-checklist.md) | What a CLAUDE.md should hold, what to move out and what not to add, with sources. |
| `skills/` | Four skills for `~/.claude/skills`. |

## The skills

Each one runs only when you type it (`disable-model-invocation: true`), and none edits a file
without your yes.

| Command | What it does |
| ------- | ------------ |
| `/opus56-check` | Checks your Claude Code version, model and saved effort for Opus 5.6, and says what to run. Read-only. |
| `/opus56-claudemd [path]` | Reviews a CLAUDE.md against the checklist and shows each change next to your text. |
| `/opus56-api-review [path]` | Finds Claude API settings that return a 400 or behave differently on Opus 5.6. Uses [opus-5-6-lint](https://github.com/victorbarrera1/opus-5-6-lint) if you have it. |
| `/opus56-prompts [behavior or file]` | Matches a behavior in an API app to one of Anthropic's documented Opus 5.6 prompts. Uses [opus-5-6-prompt-kit](https://github.com/victorbarrera1/opus-5-6-prompt-kit) if you have it. |

## Install by hand

```bash
git clone https://github.com/victorbarrera1/opus-5-6-field-guide
mkdir -p ~/.claude/skills
cp -R opus-5-6-field-guide/claude-code/skills/opus56-* ~/.claude/skills/
```

`cp -R` replaces skills with the same names. Personal skills work in all your projects on that
machine, but not in Cowork or cloud sessions ([source](https://code.claude.com/docs/en/skills)).

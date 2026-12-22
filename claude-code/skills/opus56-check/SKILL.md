---
name: opus56-check
description: Checks whether this Claude Code setup is ready for Claude Opus 5.6 (version, model and saved effort) and says what to change. Read-only.
disable-model-invocation: true
allowed-tools: Bash(claude --version) Read
---

Check this machine's Claude Code setup for Claude Opus 5.6. Change nothing. Answer in the user's language.

1. Run `claude --version`. If it is older than 2.1.354, tell the user to run `claude update`: 2.1.354 added Opus 5.6, starts it at `medium` effort, and updated the `/claude-api` skill with migration and prompting guidance for it.
2. Read `~/.claude/settings.json`, and `.claude/settings.json` and `.claude/settings.local.json` in the current project, where they exist.
   - Report the `model` field, if any. `/model claude-opus-5-5` goes back to Opus 5.5.
   - Report whether `modelSettings` has an `effortLevel` for `claude-opus-5-6`. A level saved for Opus 5.5 doesn't carry over, so Opus 5.6 starts at `medium`.
   - A top-level `effortLevel` in `~/.claude/settings.json` is ignored for Opus 5.5 and newer. In project or local settings it still applies.
3. If the `CLAUDE_CODE_EFFORT_LEVEL` environment variable is set, report it: it wins over `/effort`, `--effort` and settings.
4. End with two short lists: what is fine, and what the user can run (`claude update`, `/model`, `/effort <level>` while on Opus 5.6). Don't edit any settings file.

Sources: https://code.claude.com/docs/en/changelog (2.1.354), https://code.claude.com/docs/en/model-config#adjust-effort-level, https://code.claude.com/docs/en/settings-reference#effortlevel

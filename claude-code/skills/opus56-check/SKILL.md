---
name: opus56-check
description: Checks whether this Claude Code setup is ready for Claude Opus 5.6 (version, model and saved effort), and offers to restore the effort level you had on Opus 5.5. Edits only after the user says yes.
disable-model-invocation: true
allowed-tools: Bash(claude --version) Read
---

Check this machine's Claude Code setup for Claude Opus 5.6. Answer in the user's language.

1. Run `claude --version`. If it is older than 2.1.354, tell the user to run `claude update`: 2.1.354 added Opus 5.6, starts it at `medium` effort, and updated the `/claude-api` skill with migration and prompting guidance for it.
2. Read `~/.claude/settings.json`, and `.claude/settings.json` and `.claude/settings.local.json` in the current project, where they exist.
   - Report the `model` field, if any. `/model claude-opus-5-5` goes back to Opus 5.5.
   - Report whether `modelSettings` has an `effortLevel` for `claude-opus-5-6`. A level saved for Opus 5.5 doesn't carry over, so Opus 5.6 starts at `medium`.
   - A top-level `effortLevel` in `~/.claude/settings.json` is ignored for Opus 5.5 and newer. In project or local settings it still applies.
3. If the `CLAUDE_CODE_EFFORT_LEVEL` environment variable is set, report it: it wins over `/effort`, `--effort` and settings.
4. If `claude-opus-5-6` has no saved level but an earlier Opus does, offer to copy that level to `modelSettings` → `claude-opus-5-6` in `~/.claude/settings.json`. Show the file before and after, and write it only after the user says yes, keeping every other key. `max` can't be saved there: for `max`, the user runs `/effort max` in each session or sets `CLAUDE_CODE_EFFORT_LEVEL`.
5. End with two short lists: what is fine, and what changed or is left for the user (`claude update`, `/model`, `/effort <level>`).

Sources: https://code.claude.com/docs/en/changelog (2.1.354), https://code.claude.com/docs/en/model-config#adjust-effort-level, https://code.claude.com/docs/en/settings-reference#effortlevel, https://code.claude.com/docs/en/settings-reference#modelsettings

---
name: opus56-check
description: Finds out which effort Claude Opus 5.6 really uses in this Claude Code setup, checks the version and model, and offers to restore the effort level you had on Opus 5.5. Edits only after the user says yes.
disable-model-invocation: true
allowed-tools: Bash(claude --version) Read
---

Check this machine's Claude Code setup for Claude Opus 5.6. Answer in the user's language, and open your answer with the effort Opus 5.6 really uses.

1. Run `claude --version`. If it is older than 2.1.354, tell the user to run `claude update` and stop: 2.1.354 added Opus 5.6, starts it at `medium` effort, and updated the `/claude-api` skill with migration and prompting guidance for it.
2. Work out the effort Opus 5.6 will use, in Claude Code's order, and name the source that decides it:
   1. the `CLAUDE_CODE_EFFORT_LEVEL` environment variable;
   2. a level picked in the session or `--effort` at launch (you can't see these: say so);
   3. `modelSettings` → `claude-opus-5-6` → `effortLevel`, or a top-level `effortLevel`, in project or local settings (`.claude/settings.json`, `.claude/settings.local.json`);
   4. `modelSettings` → `claude-opus-5-6` → `effortLevel` in `~/.claude/settings.json`. A top-level `effortLevel` there is ignored for Opus 5.5 and newer;
   5. otherwise the default, `medium`.
   Managed settings or an organization effort cap can also set or limit the level: mention it if you find one.
3. Report the `model` field in each settings file. `/model claude-opus-5-5` goes back to Opus 5.5.
4. If Opus 5.6 lands on `medium` only because the level saved for an earlier Opus didn't carry over, offer to copy that level to `modelSettings` → `claude-opus-5-6` in `~/.claude/settings.json`. Use the level saved for the newest earlier Opus, and say which one you picked. Say that higher levels spend more tokens. If a top-level `effortLevel` in `~/.claude/settings.json` is being ignored, offer to remove it so it stops looking active, and say that it may still set the level for older models that have no saved level. Show the file before and after, and write only after the user says yes, changing nothing else. `max` can't be saved in settings: for `max`, the user runs `/effort max` in each session or sets `CLAUDE_CODE_EFFORT_LEVEL`.
5. End with what was fine, what changed, and what's left for the user (`claude update`, `/model`, `/effort`).

Sources: https://code.claude.com/docs/en/changelog (2.1.354), https://code.claude.com/docs/en/model-config#adjust-effort-level, https://code.claude.com/docs/en/settings-reference#effortlevel, https://code.claude.com/docs/en/settings-reference#modelsettings

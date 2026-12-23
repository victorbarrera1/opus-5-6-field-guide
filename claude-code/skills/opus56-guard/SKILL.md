---
name: opus56-guard
description: Sets up two Claude Code hooks so Claude gets this project's key rules again when the session switches to Claude Opus 5.6 and after compaction. Writes files only after the user says yes.
disable-model-invocation: true
allowed-tools: Read Glob
---

Set up a rules reminder for the current project. Answer in the user's language.

Why: a `PostModelSwitch` hook runs after the session's model changes, also when Claude Code changes it on its own, and its plain-text output is added to Claude's context. Compaction can lose details, and a `SessionStart` hook with the `compact` matcher puts them back. Both need Claude Code 2.1.251 or later.

It doesn't fire when a session starts on Opus 5.6: CLAUDE.md loads then anyway.

1. Read `./CLAUDE.md`, `./.claude/CLAUDE.md` and `~/.claude/CLAUDE.md` as they are now, after any edits earlier in this conversation. Pick at most 10 rules that matter most, such as build and test commands, conventions and things never to do. Show the list and let the user add, remove or reword rules.
2. Ask where to save the hooks: `.claude/settings.json` (shared with the team) or `.claude/settings.local.json` (only this user). If the user already chose earlier in this conversation, use that answer. With the local choice, check that `.gitignore` covers `.claude/settings.local.json` and suggest adding `.claude/opus56-reminder.md` too.
3. Show both changes, and write them only after the user says yes:
   - `.claude/opus56-reminder.md`: a first line that says, in the user's language, that these are the project's key rules from CLAUDE.md, then the confirmed rules.
   - In the chosen settings file, add these entries to `hooks`, keeping every key and hook already there:

     ```json
     {
       "hooks": {
         "PostModelSwitch": [
           { "matcher": "claude-opus-5-6", "hooks": [ { "type": "command", "command": "cat \"$CLAUDE_PROJECT_DIR\"/.claude/opus56-reminder.md" } ] }
         ],
         "SessionStart": [
           { "matcher": "compact", "hooks": [ { "type": "command", "command": "cat \"$CLAUDE_PROJECT_DIR\"/.claude/opus56-reminder.md" } ] }
         ]
       }
     }
     ```
4. Run `cat .claude/opus56-reminder.md` to show what Claude will receive, and check that the settings file is still valid JSON.
5. Tell the user to update `.claude/opus56-reminder.md` when those rules change in CLAUDE.md, or run `/opus56-guard` again.
6. Tell the user how to test it: open `/model`, press `s` on another model and then `s` on Opus 5.6 (both for this session only), then ask Claude which project rules it was just reminded of.

Sources: https://code.claude.com/docs/en/hooks#postmodelswitch, https://code.claude.com/docs/en/hooks-guide

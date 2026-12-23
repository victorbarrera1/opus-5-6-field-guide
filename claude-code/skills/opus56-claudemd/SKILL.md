---
name: opus56-claudemd
description: Reviews a CLAUDE.md file against Anthropic's guidance for Claude Code and Opus 5.6, shows each suggested change next to the current text, and edits only after the user says yes.
disable-model-invocation: true
allowed-tools: Read Glob
argument-hint: "[path to CLAUDE.md]"
---

Review a CLAUDE.md file for Claude Opus 5.6. Answer in the user's language.

1. Use the path in `$ARGUMENTS`. With no path, find `./CLAUDE.md`, `./.claude/CLAUDE.md` and `~/.claude/CLAUDE.md`, and ask which one to review if there is more than one.
2. Read the file and count its lines. Over 200 lines reduces adherence.
3. Check it against these points, from Anthropic's documentation:
   - Keep facts for every session: build commands, conventions, project layout, "always do X" rules. Make each line specific and concise.
   - Move multi-step procedures, and rules for one part of the codebase, to a skill or a path-scoped rule.
   - CLAUDE.md is context, not enforced configuration. For each rule that must always hold, such as "never push to main" or "never edit .env", propose what enforces it: a `permissions.deny` rule like `Bash(git push --force *)` or `Edit(/.env)`, or a `PreToolUse` hook script that exits with 2 to block the call. A deny rule matches the command as written, so suggest a hook too when the rule matters. Show the exact JSON and script.
   - Effort or thinking settings written as instructions: suggest `/effort` instead.
   - Status messages forced on a schedule, such as "after every three tool calls": suggest asking for progress updates instead.
   - Rules that tell the model to drop grammar for brevity: suggest removing them.
   - Don't add the API prompts from the Opus 5.6 prompting guide: Claude Code builds its own prompts.
   - Keep lines that worked on Opus 5.5. Change only what one of these points covers.
4. Show a table with the current line, the suggested change and the reason. Then show the full proposed file next to the current one.
5. Change nothing until the user says yes. Then make exactly the changes they approved, in CLAUDE.md and in `.claude/settings.json`, keep every other key there, and show the diff.

Sources: https://code.claude.com/docs/en/memory, https://code.claude.com/docs/en/hooks-guide

Full checklist with sources: https://github.com/victorbarrera1/opus-5-6-field-guide/blob/main/claude-code/claude-md-checklist.md

---
name: opus56-claudemd
description: Reviews a CLAUDE.md file against Anthropic's guidance for Claude Code and Opus 5.6, shows each suggested change next to the current text, and installs tested hooks for rules that must always hold. Writes only after the user says yes.
disable-model-invocation: true
allowed-tools: Read Glob
argument-hint: "[path to CLAUDE.md]"
---

Review a CLAUDE.md file for Claude Opus 5.6. Answer in the user's language.

1. Use the path in `$ARGUMENTS`. With no path, find `./CLAUDE.md`, `./.claude/CLAUDE.md` and `~/.claude/CLAUDE.md`, and review each one that exists.
2. Read the file and count its lines. Over 200 lines reduces adherence.
3. Check it against these points, from Anthropic's documentation:
   - Keep facts for every session: build commands, conventions, project layout, "always do X" rules. Make each line specific and concise.
   - Move multi-step procedures, and rules for one part of the codebase, to a skill (`.claude/skills/<name>/SKILL.md`) or a path-scoped rule, and leave one line that points to it. Give a skill that deploys, deletes or publishes `disable-model-invocation: true`, so it runs only when the user types it.
   - CLAUDE.md is context, not enforced configuration. List the rules that must always hold, such as "never push to main" or "never edit .env", and ask the user when a rule could go either way. Keep them in CLAUDE.md and add a hook that enforces them (step 5).
   - Effort or thinking settings written as instructions: suggest `/effort` instead.
   - Status messages forced on a schedule, such as "after every three tool calls": suggest asking for progress updates instead.
   - Rules that tell the model to drop grammar for brevity: suggest removing them.
   - Don't add the API prompts from the Opus 5.6 prompting guide: Claude Code builds its own prompts.
   - Keep lines that worked on Opus 5.5. Change only what one of these points covers.
4. Show a table with the current line, the suggested change and the reason. Then show the full proposed file next to the current one.
5. For each must-hold rule, show the hook you'd add:
   - Pushing to main: copy `${CLAUDE_SKILL_DIR}/hooks/block-push-main.sh`. Set `PROTECTED_BRANCH` in the command for another branch.
   - Editing `.env` files: copy `${CLAUDE_SKILL_DIR}/hooks/protect-env.sh`.
   - Any other rule: write a script in the same style (read the tool call as JSON on stdin with `jq`, exit 2 with a reason on stderr to block, exit 0 otherwise).
   Test every hook, shipped or new, with at least three inputs it must block and three it must allow, using the user's own commands where you can. If a shipped hook misses a case, show the gap, fix the installed copy only after the user says yes, and suggest reporting it on the repo.
   Ask once where to save hooks: `.claude/settings.json` (shared with the team) or `.claude/settings.local.json` (only this user). For `~/.claude/CLAUDE.md`, use `~/.claude/hooks/` and `~/.claude/settings.json`, register the command as `"$HOME"/.claude/hooks/<script>`, and warn that the hook then applies in every project. Register each script under `hooks.PreToolUse` with the matcher it needs (`Bash` for pushes; `Edit|Write|MultiEdit|NotebookEdit|Bash` for `.env`), as `"$CLAUDE_PROJECT_DIR"/.claude/hooks/<script>` in a project.
6. Change nothing until the user says yes. The `chmod` and test commands will ask for permission, since this skill pre-approves only reading. Then write exactly what they approved: CLAUDE.md, any new skill file, the scripts in `.claude/hooks/` (run `chmod +x`), and the hooks in the chosen settings file, keeping every key already there. Check the settings file is valid JSON.
7. Prove each hook works: pipe a sample tool call into it, for example `echo '{"tool_name":"Bash","tool_input":{"command":"git push origin main"}}' | .claude/hooks/block-push-main.sh; echo $?`, and show that it prints 2 for a blocked call and 0 for an allowed one. Then show the diff of everything you changed.

Sources: https://code.claude.com/docs/en/memory, https://code.claude.com/docs/en/hooks-guide

Full checklist with sources: https://github.com/victorbarrera1/opus-5-6-field-guide/blob/main/claude-code/claude-md-checklist.md

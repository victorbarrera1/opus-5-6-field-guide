---
name: opus56-api-review
description: Reviews code and request bodies that call the Claude API for settings that return a 400 or behave differently on Claude Opus 5.6, and suggests fixes. Edits only after the user says yes.
disable-model-invocation: true
allowed-tools: Read Grep Glob Bash(opus-5-6-lint *)
argument-hint: "[folder or file]"
---

Review the Claude API calls in `$ARGUMENTS` (the current folder if empty) for Claude Opus 5.6. Answer in the user's language.

1. If `opus-5-6-lint` is installed (`command -v opus-5-6-lint`), run `opus-5-6-lint <path> --format json` and use its findings. If it isn't, don't install it; offer the command `pip install git+https://github.com/victorbarrera1/opus-5-6-lint` and review by hand with the list below.
2. Look for these settings in requests for `claude-opus-5-6`:
   - `thinking` with `budget_tokens` or type `disabled`: returns a 400. Omit `thinking` or set it to `adaptive`.
   - `temperature`, `top_p` or `top_k`: can return a 400. Remove them.
   - `tool_choice` of type `any` or `tool`: returns a 400. Use `auto` and ask for the tool in the prompt.
   - `messages` ending with an assistant turn (prefill): rejected.
   - `nullable` in a strict schema: returns a 400. Use `anyOf` with `{"type": "null"}`.
   - No `output_config.effort`: the default is `medium`, one level below Opus 5.5's default. Set it explicitly.
   - `max_tokens` too small for thinking: thinking counts toward it. Use 128,000 for agentic coding, or at least 64,000 at `xhigh` or `max`, and stream.
3. List each finding with file, line, why it matters and the fix, with its source link.
4. Change nothing until the user says yes. Then apply only the fixes they approved and show the diff.

Sources: https://platform.claude.com/docs/en/models/opus-5-6/migration-guide, https://platform.claude.com/docs/en/build-with-claude/effort

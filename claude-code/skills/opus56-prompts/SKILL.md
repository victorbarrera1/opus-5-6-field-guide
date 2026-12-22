---
name: opus56-prompts
description: Suggests one of Anthropic's documented Claude Opus 5.6 prompts for a behavior the user describes in an app that calls the API, with where it goes and its trade-off. Not for Claude Code's own prompts.
disable-model-invocation: true
allowed-tools: Read Bash(opus-prompt-kit *)
argument-hint: "[behavior you see, or path to a system prompt]"
---

Help with prompts for an app that calls Claude Opus 5.6 through the API. Answer in the user's language.

These prompts are for apps that call the API directly. Claude Code builds its own prompts, so don't add them to CLAUDE.md.

1. If `$ARGUMENTS` is a file, read it. If `opus-prompt-kit` is installed, run `opus-prompt-kit check <file>`; otherwise look for rules that drop grammar for brevity and status messages forced on a schedule.
2. If the user describes a behavior, match it to one documented prompt. If `opus-prompt-kit` is installed, show it with `opus-prompt-kit show <id>`. Otherwise give the prompt's name, link the guide and don't write the text from memory.
   - Reads more than the task needs (not for coding): `research-focus`
   - Calls tools before saying its plan: `progress-updates`
   - Stops to ask about minor side effects: `check-ins` (it made the model follow some system prompt and tool instructions less often, so test it)
   - Slow builds or tests: `slow-commands`
   - Written work too terse: `full-detail`
   - Goes over a strict word limit: `word-limits`
   - Wrong numbers at low or medium effort: `calculations`
3. Say where the prompt goes and its measured trade-off. Suggest one prompt per behavior, only for a behavior the user has seen.
4. Don't edit any file unless the user asks.

Sources: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6, https://github.com/victorbarrera1/opus-5-6-prompt-kit

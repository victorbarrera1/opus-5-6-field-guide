# CLAUDE.md checklist for Claude Opus 5.6

Use this list to review a CLAUDE.md file. Each point comes from Anthropic's documentation and
links to its source. The `/opus56-claudemd` skill and the setup prompt use it, and they change
nothing until you say yes.

## What a CLAUDE.md should hold

- **Facts for every session.** Build commands, conventions, project layout and "always do X"
  rules. ([source](https://code.claude.com/docs/en/memory))
- **Specific, concise lines.** The more specific and concise the instructions, the more
  consistently Claude follows them. ([source](https://code.claude.com/docs/en/memory))
- **Under 200 lines per file.** Longer files consume more context and reduce adherence.
  ([source](https://code.claude.com/docs/en/memory))

## What to move out

- **Multi-step procedures, and rules for one part of the codebase.** Move them to a skill or a
  path-scoped rule. ([source](https://code.claude.com/docs/en/memory))
- **Rules that must always hold.** CLAUDE.md is context, not enforced configuration. To block an
  action whatever Claude decides, use a PreToolUse hook.
  ([source](https://code.claude.com/docs/en/memory))
- **Rules that get lost mid-project.** Compaction can lose details. A `SessionStart` hook with the
  `compact` matcher puts critical context back, and a `PostModelSwitch` hook can repeat it when a
  session moves to Opus 5.6. `/opus56-guard` sets both up.
  ([source](https://code.claude.com/docs/en/hooks-guide), [source](https://code.claude.com/docs/en/hooks#postmodelswitch))
- **Effort or thinking settings written as instructions.** Effort is the main control, levels are
  calibrated, and prompts are sensitive to exact words. Set effort with `/effort` instead.
  ([source](https://platform.claude.com/docs/en/build-with-claude/thinking-steering-and-cost#best-practices))
- **Status messages forced on a schedule**, such as "after every three tool calls". The migration
  guide suggests asking for progress updates instead.
  ([source](https://platform.claude.com/docs/en/models/opus-5-6/migration-guide))
- **Rules that tell the model to drop grammar for brevity.** Anthropic suggests removing outdated
  style rules like these.
  ([source](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6#writing-style))

## What not to add

- **The API prompts from the Opus 5.6 prompting guide.** Claude Code builds its own requests and
  prompts, so you don't need to add that page's prompts to Claude Code itself.
  ([source](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6))
- **Changes for their own sake.** Keep what worked on Opus 5.5 and change it only where you see a
  behavior the prompting guide describes.
  ([source](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6))

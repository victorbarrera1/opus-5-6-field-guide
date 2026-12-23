# Claude Opus 5.6 field guide

How to get good results from Claude Opus 5.6 (`claude-opus-5-6`), using only what Anthropic's
documentation states. Every bullet ends with the IDs of the facts behind it. Each ID links to the
page, and [SOURCES.md](SOURCES.md) lists them all with the exact quote kept in `facts.json`.

Read on 22 December 2026. The model was released on 21 December 2026, so check the linked pages
before you rely on a detail.

## 1. Start here

- Use the model ID `claude-opus-5-6`, with no date suffix. [F01](https://platform.claude.com/docs/en/models/opus-5-6/overview)
- It has a 1M token context window and up to 128K output tokens. [F02](https://platform.claude.com/docs/en/models/opus-5-6/overview)
- Anthropic suggests starting with this model for most workloads, then trying a lower effort or a cheaper model and comparing the cost per completed task. [F72](https://platform.claude.com/docs/en/about-claude/pricing)
- Its reliable knowledge cutoff is October 2026. [F70](https://platform.claude.com/docs/en/models/opus-5-6/overview)

A request that follows every rule in this guide:

```python
import anthropic

client = anthropic.Anthropic()

with client.messages.stream(
    model="claude-opus-5-6",
    max_tokens=128000,                      # agentic coding: the model's maximum
    output_config={"effort": "medium"},     # the default, set explicitly
    messages=[{"role": "user", "content": "Refactor the billing module and run the tests."}],
) as stream:
    response = stream.get_final_message()

for block in response.content:              # read blocks by type, not position
    if block.type == "text":
        print(block.text)
```

## 2. Effort is the main control

- Adaptive thinking is always on. Effort decides how deep it goes. [F06](https://platform.claude.com/docs/en/models/opus-5-6/overview)
- The default effort is `medium`. Set it explicitly and test other levels on your own tasks. [F07](https://platform.claude.com/docs/en/build-with-claude/effort#recommended-effort-levels)
- Use `low` where quality holds, and a higher level only where the gain is worth the cost. [F08](https://platform.claude.com/docs/en/build-with-claude/effort#recommended-effort-levels)
- Lower effort tends to make fewer, combined tool calls with less preamble. [F57](https://platform.claude.com/docs/en/build-with-claude/effort#effort-with-tool-use)
- To change effort partway through a conversation, use per-message effort. Changing the top-level value between requests can invalidate the prompt cache. [F58](https://platform.claude.com/docs/en/build-with-claude/effort#change-effort-mid-conversation)
- Don't send `thinking: {"type": "disabled"}`. It returns a 400 at every effort level. Omit `thinking` or set it to `adaptive`. [F09](https://platform.claude.com/docs/en/build-with-claude/effort#recommended-effort-levels) [F10](https://platform.claude.com/docs/en/models/opus-5-6/migration-guide#request-requirements)

## 3. Size `max_tokens` for the thinking too

- Thinking counts toward `max_tokens` even when its text is not returned. [F12](https://platform.claude.com/docs/en/build-with-claude/effort#recommended-effort-levels)
- Use 128,000 for agentic coding, and start at 64,000 for other work at `xhigh` or `max`. [F11](https://platform.claude.com/docs/en/build-with-claude/effort#recommended-effort-levels)
- With limits this large, stream the response. [F13](https://platform.claude.com/docs/en/build-with-claude/effort#recommended-effort-levels)
- If a response fills the context window it stops with `model_context_window_exceeded`, so handle that stop reason. [F69](https://platform.claude.com/docs/en/models/opus-5-6/migration-guide)

## 4. Requests that return a 400

- `tool_choice` accepts only `auto` (the default) and `none`. Ask for the tool in the prompt instead of forcing it. [F14](https://platform.claude.com/docs/en/models/opus-5-6/migration-guide#request-requirements)
- Leave out `temperature`, `top_p` and `top_k`. [F15](https://platform.claude.com/docs/en/models/opus-5-6/migration-guide#request-requirements)
- Don't end `messages` with a prefilled assistant turn. [F16](https://platform.claude.com/docs/en/models/opus-5-6/migration-guide#request-requirements)
- Computer use needs the `computer_toolset_20260801` toolset. `computer_20251124` is rejected, also on Amazon Bedrock. [F17](https://platform.claude.com/docs/en/models/opus-5-6/migration-guide#request-requirements)
- MCP connector server names should be short ASCII letters, digits, hyphens and underscores. A name like `localhost:8080` fails. [F27](https://platform.claude.com/docs/en/models/opus-5-6/whats-new-opus-5-6#mcp-server-names)
- Fast mode for this model is listed only on Claude Models on Google Cloud. Elsewhere `speed: "fast"` can return an error. [F28](https://platform.claude.com/docs/en/build-with-claude/fast-mode)
- The `output-300k-2026-03-24` batch beta has no effect, so keep batch `max_tokens` within 128K. [F29](https://platform.claude.com/docs/en/models/opus-5-6/whats-new-opus-5-6#extended-batch-output)
- When you send thinking blocks back, editing earlier turns returns a 400. Dropping an empty thinking block or changing an MCP server's tool list counts as an edit. [F19](https://platform.claude.com/docs/en/models/opus-5-6/whats-new-opus-5-6#editing-earlier-turns)
- Change the system prompt only in new conversations. In a running one, add the instruction as a new message. [F20](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6) [F64](https://platform.claude.com/docs/en/build-with-claude/mid-conversation-system-messages)

## 5. Structured outputs and strict tools

- Output can end with `stop_reason: "schema_enforcement_failed"` and HTTP 200. Discard it and retry a limited number of times. [F21](https://platform.claude.com/docs/en/models/opus-5-6/migration-guide#schema-checks)
- Use JSON output only at `end_turn`, and run tool calls only at `tool_use`. [F22](https://platform.claude.com/docs/en/models/opus-5-6/migration-guide#schema-checks)
- Read the JSON from the last `text` block. [F23](https://platform.claude.com/docs/en/models/opus-5-6/migration-guide#schema-checks)
- Leave about twice the output you expect in `max_tokens`. [F24](https://platform.claude.com/docs/en/models/opus-5-6/migration-guide#schema-checks)
- Replace `nullable` with `anyOf` plus `{"type": "null"}`. Non-standard keywords return a 400. [F25](https://platform.claude.com/docs/en/models/opus-5-6/migration-guide#schema-keywords)
- Retry 429 and 529 errors that can arrive while a schema compiles. [F78](https://platform.claude.com/docs/en/models/opus-5-6/migration-guide#schema-checks)
- On a stream, allow up to 30 seconds between events. [F79](https://platform.claude.com/docs/en/models/opus-5-6/migration-guide#schema-checks)
- A request can carry up to 256 strict tools. [F26](https://platform.claude.com/docs/en/models/opus-5-6/migration-guide#schema-keywords)

## 6. Tools and agent loops

- Return one `tool_result` per `tool_use`, all in the next user message and before any text. [F65](https://platform.claude.com/docs/en/agents-and-tools/tool-use/parallel-tool-use)
- A separate user message for each result teaches the model to stop calling tools in parallel. [F66](https://platform.claude.com/docs/en/agents-and-tools/tool-use/parallel-tool-use#troubleshooting)
- The model calls server and client tools in the same turn more often. Reply to those turns with only `tool_result` blocks. [F37](https://platform.claude.com/docs/en/models/opus-5-6/migration-guide#recommended-changes)
- With tools, the API adds a 285-token tool-use system prompt to each request. [F68](https://platform.claude.com/docs/en/about-claude/pricing)
- Thinking summaries arrive after their reasoning ends, and the API sends an empty `thinking_delta` about once a second. Reset idle timeouts on any event. [F30](https://platform.claude.com/docs/en/models/opus-5-6/whats-new-opus-5-6) [F31](https://platform.claude.com/docs/en/models/opus-5-6/whats-new-opus-5-6)
- To show progress, `display: "titles"` (beta) streams short titles of what the model is doing. [F32](https://platform.claude.com/docs/en/models/opus-5-6/whats-new-opus-5-6)
- To show the longer updates the model writes between tool calls, send `display: "updates"` with the `thinking-display-updates-2026-08-18` beta. [F41](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6#user-facing-progress-updates)

## 7. Prompt caching and cost

- Prices per million tokens: $4 input, $20 output, $5 and $8 for 5-minute and 1-hour cache writes, $0.20 for cache reads. [F03](https://platform.claude.com/docs/en/about-claude/pricing)
- Batch requests cost half: $2 input and $10 output. [F04](https://platform.claude.com/docs/en/about-claude/pricing) [F05](https://platform.claude.com/docs/en/build-with-claude/batch-processing)
- Cache reads cost 0.05x the input price. Writes cost 1.25x for 5 minutes and 2x for 1 hour. [F63](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) [F62](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)
- The minimum cacheable prompt is 512 tokens, and a request can set up to 4 breakpoints. [F60](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) [F61](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)
- The cache prefix runs `tools` → `system` → `messages`. A change at one level invalidates it and everything after it. [F59](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)
- Add mid-conversation instructions as a `{"role": "system"}` message, which keeps the cached prefix. [F64](https://platform.claude.com/docs/en/build-with-claude/mid-conversation-system-messages)
- If your commands or tests outlast 5 minutes, the 1-hour cache cut cost by about 20–25% in Anthropic's testing. [F46](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6#cache-for-long-commands)
- When you mix durations, 1-hour entries must come before 5-minute entries. [F80](https://platform.claude.com/docs/en/build-with-claude/prompt-caching#1-hour-cache-duration)

## 8. Long-running agents

- With compaction, set `max_tokens` to at least 16,000 (64,000 at `xhigh` or `max`), or the summary can come back cut off or missing. [F35](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6#compaction-summaries)
- Context editing clears old tool results without warning the model first. Make sure the agent saves what it needs. [F36](https://platform.claude.com/docs/en/models/opus-5-6/whats-new-opus-5-6)
- When a command takes over 15 seconds, send the documented slow-commands reminder as a system message, at most once a minute, and leave each copy in the history. [F44](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6#slow-commands)
- That reminder cut average time by about 15% with similar quality. [F45](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6#slow-commands)
- Task budgets (beta) need a `total` of at least 20,000 tokens. [F67](https://platform.claude.com/docs/en/build-with-claude/task-budgets)
- Thinking blocks don't carry over to other models, and they work only in the account that produced them. Keep sending the full history. [F33](https://platform.claude.com/docs/en/models/opus-5-6/whats-new-opus-5-6) [F34](https://platform.claude.com/docs/en/models/opus-5-6/whats-new-opus-5-6)

## 9. Prompts to add only when you see the behavior

The model-specific prompts are for apps that call the API directly, not for Claude Code. The
[opus-5-6-prompt-kit](https://github.com/victorbarrera1/opus-5-6-prompt-kit) repository has the text of each one.

- Prompts are for apps that call the API directly. Claude Code builds its own. [F73](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6)
- If research reads more than it needs, the focused-research prompt cut cost by 10–33%. It is not recommended for coding. [F38](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6#keep-research-focused) [F39](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6#keep-research-focused)
- If a coding agent acts before saying its plan, the progress-update prompt fixes that for about 10% more output tokens. [F40](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6#user-facing-progress-updates)
- If the agent checks in too often, the check-ins prompt helps with little change in cost. Test it on tasks where it should stop. [F42](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6#unnecessary-check-ins)
- A prompt is not a guarantee. Enforce must-hold rules in your application too. [F43](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6#unnecessary-check-ins)
- If written work is too terse, the full-detail prompt makes answers 25–35% longer and 15–25% more expensive, so don't add it by default. [F47](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6#full-detail-in-written-work)
- Remove outdated style rules, such as dropping grammar for brevity. [F48](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6#writing-style)
- Add the word-limit prompt only when the limit is strict. [F49](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6#word-limits)
- If numeric answers at `low` or `medium` are sometimes wrong, add the calculation prompt. [F50](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6#quick-calculations)
- If quotes or code blocks split a bulleted list, add the indent prompt. [F51](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6#blocks-in-bulleted-lists)
- For polished visuals, "Make visuals look better." in the user message helped, for about 15–40% more output tokens. [F52](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6#visual-quality)
- Time estimates usually assume the model does the work. Say so if people will. [F53](https://platform.claude.com/docs/en/models/opus-5-6/whats-new-opus-5-6)

## 10. Refusals and fallback

- A safety classifier stop is a normal response with `stop_reason: "refusal"`, and `stop_details.category` names it. [F54](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6#safeguard-refusals)
- After a stop, send the documented note in a `user` message so the model doesn't call the refusal a mistake. [F55](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6#after-a-classifier-stop)
- Server-side fallback (beta) can retry on Opus 5.5, Opus 5 or Opus 4.8, but never retries `general_harms` or `reasoning_extraction`. [F56](https://platform.claude.com/docs/en/models/opus-5-6/whats-new-opus-5-6)

## 11. Platforms and data retention

- The model requires 30-day data retention unless your organization is eligible for zero data retention. [F18](https://platform.claude.com/docs/en/models/opus-5-6/overview)
- On Microsoft Foundry it needs the Hosted on Anthropic option. On Amazon Bedrock the ID is `global.anthropic.claude-opus-5-6` on `bedrock-runtime`. [F71](https://platform.claude.com/docs/en/models/opus-5-6/overview)

## 12. Claude Code

- Use Claude Code v2.1.354 or later with this model. [F74](https://code.claude.com/docs/en/model-config)
- It is the default Opus for Pro, Max, Ultra, Team and API users. Enterprise organizations must allow it. [F75](https://code.claude.com/docs/en/model-config)
- `CLAUDE_CODE_EFFORT_LEVEL` wins over `/effort`, `--effort` and settings. [F76](https://code.claude.com/docs/en/model-config#adjust-effort-level)
- `max` effort lasts for the current session only, unless you set it with that variable. [F77](https://code.claude.com/docs/en/model-config#adjust-effort-level)
- Version 2.1.354 starts Opus 5.6 at `medium`. A level or auto-compact window you saved for Opus 5.5 doesn't carry over, so set it again with `/effort` or `/autocompact`. [F117](https://code.claude.com/docs/en/changelog)
- The same version moved Opus 5.5 picks saved to your account to Opus 5.6. `/model claude-opus-5-5` takes you back. [F118](https://code.claude.com/docs/en/changelog)
- It also updated the built-in `/claude-api` skill with migration and prompting guidance for Opus 5.6. [F119](https://code.claude.com/docs/en/changelog)
- CLAUDE.md is context, not enforced configuration. Keep instructions specific and concise, and use a PreToolUse hook for anything that must always hold. [F120](https://code.claude.com/docs/en/memory)
- Keep each CLAUDE.md under 200 lines. Longer files reduce adherence. [F121](https://code.claude.com/docs/en/memory)
- Move multi-step procedures, and rules for one part of the codebase, into a skill or a path-scoped rule. [F122](https://code.claude.com/docs/en/memory)
- Personal skills live in `~/.claude/skills/<skill-name>/SKILL.md` and work in all your projects on that machine. [F123](https://code.claude.com/docs/en/skills)
- A saved effort level can be edited by hand in `modelSettings`, so you can copy your Opus 5.5 level to `claude-opus-5-6`. [F129](https://code.claude.com/docs/en/settings-reference#modelsettings)
- A `PostModelSwitch` hook runs after the session's model changes, also when Claude Code changes it on its own. Use it to remind Claude of your key rules when a session moves to Opus 5.6. [F126](https://code.claude.com/docs/en/hooks#postmodelswitch)
- Its plain-text output is added to Claude's context. [F127](https://code.claude.com/docs/en/hooks#exit-code-0)
- Compaction can lose details. A `SessionStart` hook with the `compact` matcher puts critical context back after every compaction. [F128](https://code.claude.com/docs/en/hooks-guide)

## 13. Coming from Opus 5.5

If Opus 5.6 seems to ignore instructions right after you switch, check these first. Most of them
change the model's behavior without returning an error.

- The API default effort drops from `high` to `medium`. Set `high` to keep the level you had. [F107](https://platform.claude.com/docs/en/models/opus-5-6/migration-guide)
- In Claude Code, an effort level saved with `/effort` belongs to one model. A level you saved for Opus 5.5 doesn't carry over, so set it again for Opus 5.6. [F106](https://code.claude.com/docs/en/model-config#adjust-effort-level)
- In Claude Code, a top-level `effortLevel` in `~/.claude/settings.json` is ignored for Opus 5.5 and newer models. Use `/effort` or `modelSettings` instead. [F105](https://code.claude.com/docs/en/settings-reference#effortlevel)
- In Claude Code, `/model` with Enter changes the default for new sessions. Press `s` in the picker to try a model in this session only. [F108](https://code.claude.com/docs/en/model-config)
- To stay on Opus 5.5 while you test, pin it by its full name, `claude-opus-5-5`. [F109](https://code.claude.com/docs/en/model-config)
- When a conversation switches models, keep sending its full history. Reasoning from Opus 5.5 carries over to Opus 5.6. [F110](https://platform.claude.com/docs/en/models/opus-5-6/migration-guide)
- Keep your Opus 5.5 prompts, and change them only where you see a behavior the prompting guide describes. [F111](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6)
- Expect shorter writing, and tool calls that can start before the model states a plan. The progress-update prompt in section 9 addresses the second. [F112](https://platform.claude.com/docs/en/models/opus-5-6/migration-guide)
- The check-ins prompt made the model follow some system prompt and tool instructions less often, so test it before you keep it. [F113](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6#unnecessary-check-ins)
- A decision or handoff note in a system message right after tool results can be ignored. Open it with a line that introduces it. [F114](https://platform.claude.com/docs/en/models/opus-5-6/migration-guide)
- If you force status messages on a schedule, such as every three tool calls, ask for progress updates instead. [F115](https://platform.claude.com/docs/en/models/opus-5-6/migration-guide)
- Prefer effort to wording when the model thinks too little. Effort levels are calibrated, and prompts are sensitive to exact words. [F124](https://platform.claude.com/docs/en/build-with-claude/thinking-steering-and-cost#best-practices)
- Thinking per request tends to drop as a conversation grows, which matters when you switch models deep into a project. Steer a late, hard turn from the prompt. [F125](https://platform.claude.com/docs/en/build-with-claude/thinking-steering-and-cost#best-practices)

## What we could not confirm

These came up while writing the guide, but no official page states them, so they are left out:

- How many thinking tokens each effort level spends. The docs only say a level doesn't mean the same amount of thinking as on Opus 5.5.
- Benchmark scores against other vendors' models. The docs compare only Anthropic models.
- Whether fast mode will reach the Claude API for this model. Today the docs list it only on Google Cloud.
- Exact latency numbers. The overview lists the model's latency only as "Moderate".

# opus-5-6-field-guide

![Facts](https://img.shields.io/badge/facts-104%20sourced-blue)
![License](https://img.shields.io/badge/license-MIT-green)

**How to use Claude Opus 5.6 well, with a source for every line.**

![opus-5-6-field-guide demo](docs/demo.gif)

Claude Opus 5.6 came out on 21 December 2026, and most of what you read about a new model is
guesswork. This guide only repeats what Anthropic's own documentation says. Each bullet in
[GUIDE.md](GUIDE.md) ends with fact IDs that link to the page, and `facts.json` keeps the exact
quote from that page, so anyone can check it.

## What's inside

| File | What it is |
| ---- | ---------- |
| [GUIDE.md](GUIDE.md) | The guide: effort, `max_tokens`, requests that return a 400, structured outputs, tools, caching, long-running agents, prompts, refusals, platforms, Claude Code and moving from Opus 5.5 |
| [SOURCES.md](SOURCES.md) | All 104 facts with their pages |
| `facts.json` | Each fact with its URL and the exact quote from the page |
| [claude-code/](claude-code/) | A setup prompt to paste into Claude Code, a CLAUDE.md checklist, five skills and two tested hooks |
| `tools/check_guide.py` | Fails if a bullet has no source, cites an unknown fact, or links to the wrong page |
| `tools/verify_sources.py` | Fetches every page and checks that each quote is still there |

## The ten things that matter most

1. Set `output_config.effort` yourself. The default is `medium`, and effort is the main control.
2. Don't send `thinking: {"type": "disabled"}` or a thinking budget. Both return a 400.
3. Give `max_tokens` room for thinking: 128,000 for agentic coding, and stream.
4. Use `tool_choice` `auto` or `none` only, and ask for the tool in the prompt.
5. Leave out `temperature`, `top_p`, `top_k` and assistant prefill.
6. Check `stop_reason` before you parse JSON: `schema_enforcement_failed` is a 200.
7. Never edit earlier turns once you send thinking blocks back. Add a system message instead.
8. Return all tool results in one user message.
9. Cache reads cost 0.05x. Use the 1-hour cache when commands outlast 5 minutes.
10. Add the model-specific prompts only when you see the behavior they fix.

The sources for each point are in [GUIDE.md](GUIDE.md).

## Switched from Opus 5.5 and it stopped following instructions?

Start with [section 13](GUIDE.md#13-coming-from-opus-55). Most of what changes returns no error:

- The API default effort drops from `high` to `medium`.
- In Claude Code, the effort you saved for Opus 5.5 stays with Opus 5.5, and a top-level
  `effortLevel` in `~/.claude/settings.json` is ignored for Opus 5.5 and newer. Run `/effort`
  again on Opus 5.6.
- `/model` with Enter changes your default for new sessions. Press `s` to try a model in the
  current session only.
- Anthropic's advice is to keep your Opus 5.5 prompts and change them only where you see a
  behavior its prompting guide describes.

## Use Claude Code? Paste this

Copy one of the prompts in [claude-code/setup-prompt.md](claude-code/setup-prompt.md) into Claude
Code. It starts from the instructions Opus 5.6 ignored and ends by naming the cause of each. On
the way it checks your version, tells you which effort Opus 5.6 really uses and offers to restore
your Opus 5.5 level, installs tested hooks for the rules that must always hold, and repeats your
key rules after a model switch or compaction. It shows every change and waits for your yes. It
also installs five skills:

| Command | What it does |
| ------- | ------------ |
| `/opus56-check` | Tells you the effort Opus 5.6 really uses and offers to restore your Opus 5.5 level. |
| `/opus56-claudemd` | Reviews a CLAUDE.md and installs tested hooks for rules that must always hold. |
| `/opus56-guard` | Repeats your key rules when a session switches to Opus 5.6 and after compaction. |
| `/opus56-api-review` | Finds Claude API settings that return a 400 or behave differently on Opus 5.6. |
| `/opus56-prompts` | Matches a behavior in an API app to one of Anthropic's documented prompts. |

## Check it yourself

```bash
python tools/check_guide.py       # every bullet cites a fact
python tools/verify_sources.py    # every quote is still on its page (needs network)
python -m pip install pytest && python -m pytest -q
```

## Related

- [opus-5-6-prompt-kit](https://github.com/victorbarrera1/opus-5-6-prompt-kit): the prompts from section 9, ready to paste.
- [opus-5-6-lint](https://github.com/victorbarrera1/opus-5-6-lint): finds the requests in section 4 in your code.
- [opus-5-6-cost](https://github.com/victorbarrera1/opus-5-6-cost): prices a workload with the numbers in section 7.
- [opus-5-6-cookbook](https://github.com/victorbarrera1/opus-5-6-cookbook): runnable Python for sections 1 to 10.

## Disclaimer

This is an unofficial project and is not affiliated with Anthropic. When the docs change, they win.
Open an issue with the page that shows the new information.

## License

[MIT](LICENSE)

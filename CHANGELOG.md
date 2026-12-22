# Changelog

All notable changes to this project are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project uses
[Semantic Versioning](https://semver.org/).

## [0.3.0] - 2026-12-22

### Added

- `claude-code/`: a setup prompt for Claude Code in English and Spanish, a CLAUDE.md checklist with sources, and four skills (`/opus56-check`, `/opus56-claudemd`, `/opus56-api-review`, `/opus56-prompts`).
- Nine facts (F117 to F125) on Claude Code 2.1.354, CLAUDE.md, skills and steering thinking, cited in sections 12 and 13.
- Tests for the skills' frontmatter, the kit's links and the setup prompt.

## [0.2.0] - 2026-12-22

### Added

- Section 13 of `GUIDE.md`, for people moving from Opus 5.5: default effort, effort saved per model in Claude Code, switching models, and prompts. It cites 11 new facts (F105 to F115).

### Fixed

- `tools/check_guide.py` now reads fact IDs with three digits.

## [0.1.0] - 2026-12-22

### Added

- `GUIDE.md`: a field guide to Claude Opus 5.6 in twelve sections, where every bullet cites a fact.
- `facts.json` and `SOURCES.md`: 80 facts from Anthropic's documentation, each with its page and exact quote.
- `tools/check_guide.py`: fails when a bullet has no source or cites the wrong page.
- `tools/verify_sources.py`: fetches each page and checks that every quote is still there.
- Issue and pull request templates, and a CI workflow that runs only when started by hand.


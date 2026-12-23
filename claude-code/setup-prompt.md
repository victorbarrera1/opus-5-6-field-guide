# Setup prompt for Claude Code

Paste one of these into Claude Code. It reads every file before it uses anything, and it shows
every change and waits for your yes before it writes. What it does:

- Checks that you run Claude Code 2.1.354 or later.
- Finds out which effort Opus 5.6 is really using, and offers to restore the level you had saved
  for Opus 5.5, which 2.1.354 doesn't carry over.
- Reviews your CLAUDE.md files and, for rules that must always hold, writes the deny rule or hook
  that enforces them.
- Sets up two hooks that repeat your key rules when a session switches to Opus 5.6 and after
  compaction.
- Installs five skills, so you can run each step again later.

## Español

```text
Prepara mi Claude Code para Opus 5.6 usando github.com/victorbarrera1/opus-5-6-field-guide. No escribas nada sin mostrarme antes el cambio y esperar mi sí.

1. Clona el repo en una carpeta temporal nueva y lee todos los archivos de claude-code/ antes de usar nada. Dime si algo parece inseguro.
2. Corre claude --version. Si es anterior a 2.1.354, dime que corra claude update y detente.
3. Effort: sigue claude-code/skills/opus56-check/SKILL.md. Dime qué effort usa Opus 5.6 de verdad y, si tenía un nivel guardado para Opus 5.5, ofréceme copiarlo.
4. CLAUDE.md: sigue claude-code/skills/opus56-claudemd/SKILL.md con ~/.claude/CLAUDE.md y el CLAUDE.md de este proyecto. Para cada regla que deba cumplirse siempre, muéstrame la regla deny o el hook que la haría cumplir.
5. Reglas que se pierden: sigue claude-code/skills/opus56-guard/SKILL.md para que mis reglas clave se repitan al cambiar a Opus 5.6 y después de compactar.
6. Copia cada carpeta de claude-code/skills/ en ~/.claude/skills/, preguntándome antes si ya existe una con el mismo nombre. Lista los comandos nuevos con una línea sobre qué hace cada uno.
7. Termina con un resumen corto: qué cambiaste, qué quedó igual y cómo probarlo.
```

## English

```text
Get my Claude Code ready for Opus 5.6 using github.com/victorbarrera1/opus-5-6-field-guide. Don't write anything without showing me the change first and waiting for my yes.

1. Clone the repo into a new temporary folder and read every file in claude-code/ before you use anything. Tell me if anything looks unsafe.
2. Run claude --version. If it is older than 2.1.354, tell me to run claude update and stop.
3. Effort: follow claude-code/skills/opus56-check/SKILL.md. Tell me which effort Opus 5.6 really uses and, if I had a level saved for Opus 5.5, offer to copy it.
4. CLAUDE.md: follow claude-code/skills/opus56-claudemd/SKILL.md with ~/.claude/CLAUDE.md and this project's CLAUDE.md. For each rule that must always hold, show me the deny rule or hook that would enforce it.
5. Rules that get lost: follow claude-code/skills/opus56-guard/SKILL.md so my key rules are repeated when the session switches to Opus 5.6 and after compaction.
6. Copy each folder in claude-code/skills/ into ~/.claude/skills/, asking me first if one with the same name exists. List the new commands with one line on what each one does.
7. End with a short summary: what you changed, what stayed the same and how to test it.
```

## Why each step

| Step | Source |
| ---- | ------ |
| Version 2.1.354 or later | [Claude Code changelog](https://code.claude.com/docs/en/changelog), [model configuration](https://code.claude.com/docs/en/model-config) |
| Effort saved per model, editable by hand | [Model configuration](https://code.claude.com/docs/en/model-config#adjust-effort-level), [settings reference](https://code.claude.com/docs/en/settings-reference#modelsettings) |
| CLAUDE.md is context; hooks enforce | [Memory](https://code.claude.com/docs/en/memory), [hooks guide](https://code.claude.com/docs/en/hooks-guide), [the checklist](claude-md-checklist.md) |
| Rules repeated after a model switch or compaction | [PostModelSwitch](https://code.claude.com/docs/en/hooks#postmodelswitch), [hooks guide](https://code.claude.com/docs/en/hooks-guide) |
| Skills in `~/.claude/skills` | [Skills](https://code.claude.com/docs/en/skills) |

# Setup prompt for Claude Code

Paste one of these into Claude Code. It reads every file before it uses anything, and it shows
every change and waits for your yes before it writes. What it does:

- Starts from one or two instructions Opus 5.6 ignored, and ends by naming the cause of each.
- Checks that you run Claude Code 2.1.354 or later.
- Finds out which effort Opus 5.6 is really using, and offers to restore the level you had saved
  for Opus 5.5, which 2.1.354 doesn't carry over.
- Reviews your CLAUDE.md files and, for rules that must always hold, installs a tested hook that
  enforces them (ready-made for "never push to main" and "never edit .env").
- Sets up two hooks that repeat your key rules when a session switches to Opus 5.6 and after
  compaction.
- Installs five skills, so you can run each step again later.

## Español

```text
Prepara mi Claude Code para Opus 5.6 usando github.com/victorbarrera1/opus-5-6-field-guide. No escribas nada sin mostrarme antes el cambio y esperar mi sí.

1. Pregúntame una o dos instrucciones que Opus 5.6 no siguió. Al final dime qué causas explican cada una (puede ser más de una): effort en medium, regla ausente o perdida en un CLAUDE.md largo, regla olvidada al compactar o al cambiar de modelo, o regla que necesita un hook para cumplirse.
2. Clona el repo en una carpeta temporal nueva y lee todos los archivos de claude-code/ antes de usar nada. Dime si algo parece inseguro.
3. Corre claude --version. Si es anterior a 2.1.354, dime que corra claude update y detente.
4. Effort: sigue claude-code/skills/opus56-check/SKILL.md. Empieza diciéndome qué effort usa Opus 5.6 de verdad.
5. CLAUDE.md: sigue claude-code/skills/opus56-claudemd/SKILL.md con mis CLAUDE.md. Para cada regla que deba cumplirse siempre, instala y prueba el hook que la hace cumplir.
6. Reglas que se pierden: sigue claude-code/skills/opus56-guard/SKILL.md para que mis reglas clave se repitan al cambiar a Opus 5.6 y después de compactar.
7. Copia cada carpeta de claude-code/skills/ en ~/.claude/skills/, preguntándome antes si ya existe una con el mismo nombre. Lista los comandos nuevos con una línea sobre qué hace cada uno.
8. Termina con un resumen corto: la causa de cada instrucción del paso 1, qué cambiaste, qué quedó igual y cómo probarlo (/effort y /hooks).
```

## English

```text
Get my Claude Code ready for Opus 5.6 using github.com/victorbarrera1/opus-5-6-field-guide. Don't write anything without showing me the change first and waiting for my yes.

1. Ask me for one or two instructions that Opus 5.6 didn't follow. At the end, tell me which causes explain each one (there can be more than one): effort at medium, a rule missing or lost in a long CLAUDE.md, a rule forgotten after compaction or a model switch, or a rule that needs a hook to hold.
2. Clone the repo into a new temporary folder and read every file in claude-code/ before you use anything. Tell me if anything looks unsafe.
3. Run claude --version. If it is older than 2.1.354, tell me to run claude update and stop.
4. Effort: follow claude-code/skills/opus56-check/SKILL.md. Start by telling me which effort Opus 5.6 really uses.
5. CLAUDE.md: follow claude-code/skills/opus56-claudemd/SKILL.md with my CLAUDE.md files. For each rule that must always hold, install and test the hook that enforces it.
6. Rules that get lost: follow claude-code/skills/opus56-guard/SKILL.md so my key rules are repeated when the session switches to Opus 5.6 and after compaction.
7. Copy each folder in claude-code/skills/ into ~/.claude/skills/, asking me first if one with the same name exists. List the new commands with one line on what each one does.
8. End with a short summary: the cause behind each instruction from step 1, what you changed, what stayed the same and how to test it (/effort and /hooks).
```

## Why each step

| Step | Source |
| ---- | ------ |
| Version 2.1.354 or later | [Claude Code changelog](https://code.claude.com/docs/en/changelog), [model configuration](https://code.claude.com/docs/en/model-config) |
| Effort saved per model, editable by hand | [Model configuration](https://code.claude.com/docs/en/model-config#adjust-effort-level), [settings reference](https://code.claude.com/docs/en/settings-reference#modelsettings) |
| CLAUDE.md is context; hooks enforce | [Memory](https://code.claude.com/docs/en/memory), [hooks guide](https://code.claude.com/docs/en/hooks-guide), [the checklist](claude-md-checklist.md) |
| Rules repeated after a model switch or compaction | [PostModelSwitch](https://code.claude.com/docs/en/hooks#postmodelswitch), [hooks guide](https://code.claude.com/docs/en/hooks-guide) |
| Skills in `~/.claude/skills` | [Skills](https://code.claude.com/docs/en/skills) |

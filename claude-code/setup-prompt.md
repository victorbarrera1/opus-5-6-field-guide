# Setup prompt for Claude Code

Paste one of these into Claude Code. It reads every file before it copies anything, checks your
version and effort, shows suggested CLAUDE.md changes next to your text, and changes nothing in
your CLAUDE.md or settings without your yes. It only copies the four skills into
`~/.claude/skills`, and asks first if a folder with the same name exists.

## English

```text
Set up github.com/victorbarrera1/opus-5-6-field-guide for me.

1. Clone it into a new temporary folder. Read every file in claude-code/ before you run or copy anything, and tell me if anything looks unsafe.
2. Run claude --version. If it is older than 2.1.354, tell me to run claude update: that version added Opus 5.6, starts it at medium effort, and updated the /claude-api skill with migration and prompting guidance for it.
3. Read ~/.claude/settings.json and the CLAUDE_CODE_EFFORT_LEVEL variable. Tell me which effort Opus 5.6 will use, and whether a level I saved for Opus 5.5 is being left behind. Don't change my settings.
4. Review my CLAUDE.md files (~/.claude/CLAUDE.md and ./CLAUDE.md) against claude-code/claude-md-checklist.md. Show each suggested change next to my current text, and change nothing until I say yes.
5. Copy each folder in claude-code/skills/ into ~/.claude/skills/. Ask me first if a folder with the same name already exists. Then show me the list of new commands with one line on what each one does.
```

## Español

```text
Instala github.com/victorbarrera1/opus-5-6-field-guide para mí.

1. Clónalo en una carpeta temporal nueva. Lee todos los archivos de claude-code/ antes de ejecutar o copiar algo, y avísame si algo parece inseguro.
2. Corre claude --version. Si es anterior a 2.1.354, dime que corra claude update: esa versión agregó Opus 5.6, lo hace partir en effort medium y actualizó la skill /claude-api con guía de migración y prompting para 5.6.
3. Lee ~/.claude/settings.json y la variable CLAUDE_CODE_EFFORT_LEVEL. Dime qué effort va a usar Opus 5.6 y si quedó atrás un nivel que guardé para Opus 5.5. No cambies mis ajustes.
4. Revisa mis CLAUDE.md (~/.claude/CLAUDE.md y ./CLAUDE.md) con claude-code/claude-md-checklist.md. Muéstrame cada cambio sugerido al lado de mi texto actual y no cambies nada hasta que te diga que sí.
5. Copia cada carpeta de claude-code/skills/ en ~/.claude/skills/. Pregúntame antes si ya existe una carpeta con el mismo nombre. Después muéstrame la lista de comandos nuevos con una línea sobre qué hace cada uno.
```

## Why each step

| Step | Source |
| ---- | ------ |
| Version 2.1.354 or later | [Claude Code changelog](https://code.claude.com/docs/en/changelog), [model configuration](https://code.claude.com/docs/en/model-config) |
| Effort saved per model, top-level `effortLevel` ignored in user settings | [Model configuration](https://code.claude.com/docs/en/model-config#adjust-effort-level), [settings reference](https://code.claude.com/docs/en/settings-reference#effortlevel) |
| CLAUDE.md review | [Memory](https://code.claude.com/docs/en/memory), [the checklist](claude-md-checklist.md) |
| Skills in `~/.claude/skills` | [Skills](https://code.claude.com/docs/en/skills) |

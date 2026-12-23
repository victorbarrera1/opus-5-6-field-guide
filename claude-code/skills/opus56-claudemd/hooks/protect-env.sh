#!/usr/bin/env bash
# PreToolUse hook for Edit, Write, MultiEdit, NotebookEdit and Bash: blocks changes to .env files.
# .env.example and .env.sample stay editable. Reading .env is not blocked.
# Exit 2 blocks the call and sends the message on stderr to Claude. Exit 0 = no objection.

command -v jq >/dev/null 2>&1 || { echo "Blocked: protect-env.sh needs jq to read the tool call" >&2; exit 2; }
INPUT=$(cat)
TOOL=$(printf '%s' "$INPUT" | jq -er '.tool_name // ""') || { echo "Blocked: can't read hook input" >&2; exit 2; }

protected() {
  local name="${1##*/}"
  case "$name" in
    .env.example|.env.sample|.env.template) return 1 ;;
    .env|.env.*) return 0 ;;
  esac
  return 1
}

if [ "$TOOL" = "Bash" ]; then
  CMD=$(printf '%s' "$INPUT" | jq -er '.tool_input.command // ""') || exit 2
  ENV='(^|[[:space:]/"'"'"'])\.env(\.[A-Za-z0-9_-]+)?([[:space:]"'"'"';&|)]|$)'
  # Writes through redirection, tee, sed -i, cp, mv, rm or truncate.
  if printf '%s' "$CMD" | grep -Eq ">>?[[:space:]]*[^[:space:]]*\.env(\.[A-Za-z0-9_-]+)?([[:space:]\"';&|)]|$)" \
    || printf '%s' "$CMD" | grep -Eq "(^|[;&|[:space:]])(tee|sed[[:space:]]+-i|cp|mv|rm|truncate)([[:space:]][^;&|]*)?${ENV}"; then
    if ! printf '%s' "$CMD" | grep -Eq '\.env\.(example|sample|template)([[:space:]]*$)'; then
      echo "Blocked: changing .env files is not allowed in this project. Ask the user to change it." >&2
      exit 2
    fi
  fi
  exit 0
fi

FILE=$(printf '%s' "$INPUT" | jq -er '.tool_input.file_path // .tool_input.notebook_path // ""') || exit 2
if protected "$FILE"; then
  echo "Blocked: $FILE is a protected .env file in this project. Ask the user to change it." >&2
  exit 2
fi
exit 0

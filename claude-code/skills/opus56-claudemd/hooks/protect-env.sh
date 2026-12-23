#!/usr/bin/env bash
# PreToolUse hook for Edit, Write, MultiEdit, NotebookEdit and Bash: blocks changes to .env files.
# .env.example and .env.sample stay editable. Reading .env is not blocked.
# Exit 2 blocks the call and sends the message on stderr to Claude. Exit 0 = no objection.

command -v jq >/dev/null 2>&1 || { echo "Blocked: protect-env.sh needs jq to read the tool call" >&2; exit 2; }
INPUT=$(cat)
TOOL=$(printf '%s' "$INPUT" | jq -er '.tool_name // ""') || { echo "Blocked: can't read hook input" >&2; exit 2; }

protected() {
  local name
  name=$(printf '%s' "${1##*/}" | tr '[:upper:]' '[:lower:]')
  case "$name" in
    .env.example|.env.sample|.env.template) return 1 ;;
    .env|.env.*) return 0 ;;
  esac
  return 1
}

if [ "$TOOL" = "Bash" ]; then
  CMD=$(printf '%s' "$INPUT" | jq -er '.tool_input.command // ""') || exit 2
  END="([[:space:]\"';&|)]|$)"
  NAME="\.env(\.[A-Za-z0-9_-]+)?"
  # Check each part of a compound command on its own, ignoring case (.ENV on macOS is the same file).
  while IFS= read -r part; do
    # Drop the names that stay editable, then look for a write to what's left.
    rest=$(printf '%s' "$part" | tr '[:upper:]' '[:lower:]' | sed -E 's/\.env\.(example|sample|template)//g')
    if printf '%s' "$rest" | grep -Eiq ">>?[[:space:]]*[^[:space:]]*${NAME}${END}" \
      || printf '%s' "$rest" | grep -Eiq "(^|[[:space:]])(tee|sed[[:space:]]+-i|mv|rm|truncate)([[:space:]][^;&|]*)?(^|[[:space:]/\"'])${NAME}${END}" \
      || printf '%s' "$rest" | grep -Eiq "of=[^[:space:]]*${NAME}${END}"; then
      echo "Blocked: changing .env files is not allowed in this project. Ask the user to change it." >&2
      exit 2
    fi
    # cp and ln write to their last argument.
    if printf '%s' "$part" | grep -Eq '^[[:space:]]*(cp|ln)[[:space:]]'; then
      last=$(printf '%s' "$part" | sed -E 's/[[:space:]]+$//; s/.*[[:space:]]//; s/^["'"'"']//; s/["'"'"']$//')
      if protected "$last"; then
        echo "Blocked: changing .env files is not allowed in this project. Ask the user to change it." >&2
        exit 2
      fi
    fi
  done < <(printf '%s\n' "$CMD" | awk '{ gsub(/&&|\|\||;|\|/, "\n"); print }')
  exit 0
fi

FILE=$(printf '%s' "$INPUT" | jq -er '.tool_input.file_path // .tool_input.notebook_path // ""') || exit 2
if protected "$FILE"; then
  echo "Blocked: $FILE is a protected .env file in this project. Ask the user to change it." >&2
  exit 2
fi
exit 0

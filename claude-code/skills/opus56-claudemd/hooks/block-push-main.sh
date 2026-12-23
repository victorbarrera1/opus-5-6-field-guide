#!/usr/bin/env bash
# PreToolUse hook for Bash: blocks `git push` to a protected branch (default: main).
# Exit 2 blocks the call and sends the message on stderr to Claude. Exit 0 = no objection.
# Set PROTECTED_BRANCH to protect another branch.

command -v jq >/dev/null 2>&1 || { echo "Blocked: block-push-main.sh needs jq to read the command" >&2; exit 2; }
INPUT=$(cat)
CMD=$(printf '%s' "$INPUT" | jq -er '.tool_input.command // ""') || { echo "Blocked: can't read hook input" >&2; exit 2; }
BRANCH="${PROTECTED_BRANCH:-main}"

# Split compound commands, then look at each part that runs `git ... push`.
while IFS= read -r part; do
  rest=$(printf '%s' "$part" | sed -nE 's/^[[:space:]]*((sudo|command|env)[[:space:]]+|[A-Za-z_][A-Za-z0-9_]*=[^[:space:]]*[[:space:]]+)*git(([[:space:]]+-[Cc][[:space:]]+[^[:space:]]+)|([[:space:]]+--?[A-Za-z-]+(=[^[:space:]]+)?))*[[:space:]]+push([[:space:]]+(.*))?$/\8 /p')
  [ -z "$rest" ] && continue
  # A refspec that names the branch: main, +main, HEAD:main, x:refs/heads/main
  if printf ' %s' "$rest" | grep -Eq "[[:space:]:+/]${BRANCH}[[:space:]]"; then
    echo "Blocked: pushing to ${BRANCH} is not allowed in this project. Push a feature branch instead." >&2
    exit 2
  fi
  # --all and --mirror push every branch, the protected one included.
  if printf ' %s' "$rest" | grep -Eq '[[:space:]]--(all|mirror)([[:space:]]|=)'; then
    echo "Blocked: --all and --mirror also push ${BRANCH}, which is not allowed in this project." >&2
    exit 2
  fi
  # No refspec, or HEAD or @ as the refspec: git pushes the current branch.
  refs=$(printf '%s' "$rest" | tr ' ' '\n' | grep -vE '^(-.*)?$' | tail -n +2)
  args=$(printf '%s' "$rest" | tr ' ' '\n' | grep -vE '^(-.*)?$' | wc -l | tr -d ' ')
  if [ "$args" -le 1 ] || printf '%s\n' "$refs" | grep -Eq '^\+?(HEAD|@)$'; then
    dir=$(printf '%s' "$part" | sed -nE 's/.*git[[:space:]]+-C[[:space:]]+([^[:space:]]+).*/\1/p')
    current=$(git -C "${dir:-.}" symbolic-ref --short HEAD 2>/dev/null)
    if [ "$current" = "$BRANCH" ]; then
      echo "Blocked: you are on ${BRANCH}, and pushing it is not allowed in this project. Push a feature branch instead." >&2
      exit 2
    fi
  fi
done < <(printf '%s\n' "$CMD" | awk '{ gsub(/&&|\|\||;|\|/, "\n"); print }')

exit 0

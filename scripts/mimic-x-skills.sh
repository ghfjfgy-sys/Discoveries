#!/usr/bin/env bash
set -Eeuo pipefail

# MIMIC X wrapper for the Vercel Labs open Agent Skills CLI.
# This installs skills into supported coding-agent workspaces; it does not
# install skills into ChatGPT's private runtime.

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

usage() {
  cat <<'EOF'
MIMIC X Skills Loader

Usage:
  bash scripts/mimic-x-skills.sh find [query...]
  bash scripts/mimic-x-skills.sh add <github-repo-or-url> [skills CLI options]
  bash scripts/mimic-x-skills.sh list [options]
  bash scripts/mimic-x-skills.sh check [options]
  bash scripts/mimic-x-skills.sh update [skill-names...]
  bash scripts/mimic-x-skills.sh install [options]
  bash scripts/mimic-x-skills.sh use <source@skill> [options]
  bash scripts/mimic-x-skills.sh help

Examples:
  bash scripts/mimic-x-skills.sh find web design
  bash scripts/mimic-x-skills.sh add vercel-labs/agent-skills --skill web-design-guidelines -a codex
  bash scripts/mimic-x-skills.sh add vercel-labs/agent-skills --skill web-design-guidelines -a claude-code
  bash scripts/mimic-x-skills.sh list
  bash scripts/mimic-x-skills.sh check
  bash scripts/mimic-x-skills.sh update

Requirements:
  Node.js >= 22.20 and npm/npx.

Security:
  Review the source repository and selected SKILL.md files before installing.
  Skills are instructions and may influence an agent's actions. Do not install
  untrusted skills or grant them access to secrets unnecessarily.
EOF
}

if [[ $# -eq 0 || "$1" == "help" || "$1" == "--help" || "$1" == "-h" ]]; then
  usage
  exit 0
fi

if ! command -v node >/dev/null 2>&1 || ! command -v npx >/dev/null 2>&1; then
  echo "ERROR: Node.js and npx are required. Install Node.js 22.20 or newer." >&2
  exit 2
fi

node -e '
const [major, minor] = process.versions.node.split(".").map(Number);
if (major < 22 || (major === 22 && minor < 20)) {
  console.error("ERROR: Node.js >= 22.20 is required. Found " + process.versions.node);
  process.exit(2);
}
'

COMMAND="$1"
shift
export DISABLE_TELEMETRY=1
export DO_NOT_TRACK=1

case "$COMMAND" in
  find|add|list|check|update|install|use)
    exec npx --yes skills@latest "$COMMAND" "$@"
    ;;
  *)
    echo "ERROR: Unknown command: $COMMAND" >&2
    usage >&2
    exit 2
    ;;
esac

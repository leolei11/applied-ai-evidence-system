#!/usr/bin/env bash
set -euo pipefail

usage() {
  cat <<'EOF'
Usage:
  bash scripts/install.sh --workspace PATH [--skill-dir PATH]

Options:
  --workspace PATH  Codex workspace to configure.
  --skill-dir PATH  Optional destination for the portfolio-manager skill.
  --help            Show this help.

The installer never overwrites AGENTS.md.
EOF
}

workspace=""
skill_dir=""

while [[ $# -gt 0 ]]; do
  case "$1" in
    --workspace)
      workspace="${2:-}"
      shift 2
      ;;
    --skill-dir)
      skill_dir="${2:-}"
      shift 2
      ;;
    --help)
      usage
      exit 0
      ;;
    *)
      echo "Unknown argument: $1" >&2
      usage >&2
      exit 2
      ;;
  esac
done

if [[ -z "$workspace" ]]; then
  echo "--workspace is required" >&2
  usage >&2
  exit 2
fi

script_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
repo_root="$(cd "$script_dir/.." && pwd)"
workspace="$(cd "$workspace" && pwd)"
evidence_root="$workspace/.applied-ai-evidence"

mkdir -p "$evidence_root/entries" "$evidence_root/templates"

cp "$repo_root/templates/daily-evidence-log.md" \
  "$evidence_root/templates/daily-evidence-log.md"
cp "$repo_root/templates/project-evidence-entry.md" \
  "$evidence_root/templates/project-evidence-entry.md"

if [[ ! -e "$evidence_root/capability-matrix.csv" ]]; then
  cp "$repo_root/templates/capability-matrix.csv" \
    "$evidence_root/capability-matrix.csv"
fi

if [[ ! -e "$evidence_root/closeout-ledger.csv" ]]; then
  cp "$repo_root/templates/closeout-ledger.csv" \
    "$evidence_root/closeout-ledger.csv"
fi

agents_example="$workspace/AGENTS.applied-ai-evidence.example.md"
cp "$repo_root/AGENTS.example.md" "$agents_example"

if [[ -n "$skill_dir" ]]; then
  if [[ -e "$skill_dir" ]]; then
    echo "Skill destination already exists: $skill_dir" >&2
    exit 3
  fi
  mkdir -p "$(dirname "$skill_dir")"
  cp -R "$repo_root/skill/portfolio-manager" "$skill_dir"
fi

echo "Installed evidence workspace: $evidence_root"
echo "Review and merge rules from: $agents_example"

if [[ -n "$skill_dir" ]]; then
  echo "Installed portfolio-manager skill: $skill_dir"
fi

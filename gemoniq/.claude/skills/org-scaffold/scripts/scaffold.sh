#!/usr/bin/env bash
# Mechanical scaffolder. Creates the empty folder skeleton — the agent
# fills in the templates with real content based on the user brief.
#
# Usage: scaffold.sh <slug> "<dept1>" "<dept2>" ...

set -euo pipefail

if [ $# -lt 2 ]; then
  echo "usage: $0 <company-slug> <dept1> [<dept2> ...]" >&2
  exit 1
fi

SLUG="$1"; shift

if [ -d "$SLUG" ]; then
  echo "error: $SLUG already exists" >&2
  exit 1
fi

mkdir -p "$SLUG/.claude/skills" "$SLUG/.claude/memory"
for dept in "$@"; do
  mkdir -p "$SLUG/departments/$dept"
done

cat > "$SLUG/.claude/memory/MEMORY.md" <<'EOF'
EOF

cat > "$SLUG/.gitignore" <<'EOF'
.claude/activity.log
**/accounts/
**/assets/
.DS_Store
EOF

echo "scaffolded: $SLUG"
echo "  departments: $*"
echo "  next: write CLAUDE.md files in $SLUG/ and each department"

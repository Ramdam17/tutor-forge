#!/bin/bash
# tutor-forge PostToolUse(NotebookEdit) hook: when a notebook changes in a course, run the graphic-
# charter guard so a hardcoded-hex slip is caught immediately. Output is visible (never silenced);
# a violation is surfaced, not blocked. No-op outside a tutor-forge course.
set -euo pipefail

PROJ="${CLAUDE_PROJECT_DIR:-$PWD}"
HEX="$PROJ/scripts/check_no_hardcoded_hex.py"

if [ -f "$HEX" ]; then
  echo "tutor-forge — notebook changed; checking the graphic charter:"
  python3 "$HEX" || true
fi

#!/bin/bash
# tutor-forge SessionStart hook: surface the course's next action so a session resumes where it left
# off (the compaction lifeline). No-op outside a tutor-forge course.
set -euo pipefail

PROJ="${CLAUDE_PROJECT_DIR:-$PWD}"
STATE="$PROJ/docs/STATE.md"

if [ -f "$STATE" ]; then
  echo "tutor-forge — resuming course (from docs/STATE.md):"
  grep -iE "Current module|Current notebook|^\| Phase|Next concrete action" "$STATE" || true
  echo "Run /tutor-forge:tutor-status for the full position."
fi

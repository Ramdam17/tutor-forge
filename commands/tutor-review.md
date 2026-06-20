---
description: Run the two-reviewer gate (domain-expert + pedagogy) in parallel on a notebook or module plan. A BLOCK from either means revise.
argument-hint: [path-to-notebook | module-plan]
---

# /tutor-review

Dispatch **both** reviewers in parallel on the target (`$ARGUMENTS` — a built notebook, or a module
plan shared inline):
- `@domain-expert-reviewer` — correctness, honest limits, sound evidence, citations.
- `@pedagogy-reviewer` — progression, exhaustiveness, voice & charter, exercises.

Summarize both verdicts and the issues by severity (BLOCK / MAJOR / MINOR). The target **passes only
when neither returns a BLOCK**.

- If any BLOCK: set `STATE.md` phase `notebook-revise`, fold the fixes, and re-review.
- On pass: proceed to Rémy's visual check (phase `notebook-visual-check`). Do not commit before that.

Reviews are adversarial, not theatre: a finding comes with a reproducible check, and is integrated
before closure.

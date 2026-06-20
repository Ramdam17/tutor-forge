---
name: compaction-safe-state
description: The STATE.md + docs/plans/ discipline that lets a long course build survive compaction, /clear, or a new conversation — what to record, when to update, and the cold-resume protocol. Use whenever working in a tutor-forge course, especially on session start or after a compaction.
---

# Compaction-safe state

A course is a long-horizon build across many sessions. Context will be compacted; conversations will
restart. The method survives this because **the live position lives on disk**, not in memory.

## The rule

**`docs/STATE.md` + the active plan hold everything needed to resume.** If your memory of the plan
disagrees with these files, **the files win.** This is earned: a predecessor program lost its
pedagogical half to a context loss and had to be rebooted.

## What `STATE.md` holds

A small table — the live position:
- **Current module / current notebook** — what is open.
- **Phase** — the lifecycle state (see `WORKFLOW.md`'s phase vocabulary).
- **Active branch / active plan** — where the work and its plan live.
- **Next concrete action** — the single most important line: precisely what to do next, detailed
  enough to act on cold (not "continue the notebook" but "build cell 7: the by-hand sigmoid, then the
  figure + read-the-figure; anchors w*≈6.29 measured").

Plus **Notes / blockers** and a **Progress log (most recent first)** — one entry per notebook/phase
transition, tracing what was built, the measured numbers, the review verdicts, and the commit. The
log is the audit trail; write it as you go, not afterward.

## When to update

At **every** phase transition (open module, plan approved, build done, review folded, visual check,
commit, merge). Write `STATE.md` to disk and commit it alongside the next plan/notebook commit — or
on its own **before** any `git switch`, so the working tree is clean and the branch carries the
current position.

## Plans are durable, not buffers

Approved module and notebook plans are **committed** under `docs/plans/` (from `TEMPLATE_module.md` /
`TEMPLATE_notebook.md`). The plan-mode buffer is not the record — the committed file is. If a
compaction hits mid-planning before approval, `STATE.md`'s phase + next-action let you re-enter plan
mode and re-draft; nothing *approved* is ever lost.

## Cold-resume protocol

On any session start, after a compaction, or after `/clear` (also what `tutor-status` does):
1. Read `docs/STATE.md` → note module, notebook, **phase**, **next concrete action**, active branch.
2. `git status` / `git branch --show-current` → confirm you are on the active branch.
3. Read the active plan named in `STATE.md`, then the project `CLAUDE.md` and
   `scientific_claims_guardrails.md`.
4. Resume **exactly** at the named next action. Do not restart an earlier phase.

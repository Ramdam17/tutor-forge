---
name: tutorial-method
description: The canonical "house style" for building a rigorous, appropriation-grade course of notebooks from a subject or a cloned repository. Use when building, planning, or reviewing any tutor-forge course (a repo with STATE.md + WORKFLOW.md + docs/plans/ and notebooks under notebooks/NN_*/), or when running /tutor-init, tutor-plan-module, tutor-plan-notebook, tutor-build-notebook, tutor-review, or tutor-status.
---

# The tutorial-method (tutor-forge house style)

The single method for building an **appropriation-grade course** — a series of notebooks that take a
learner from zero to genuine ownership of a subject, or of a cloned codebase. It is
**domain-agnostic**: the same engine builds an information-theory program, a machine-learning course,
a quantum-computing course, or an "understand and reproduce this repo" course.

This skill is the source of truth. A project's own `CLAUDE.md`, `WORKFLOW.md`, and `docs/plans/`
**specialize** it for a domain without contradicting it. If they disagree with this skill on method,
raise it — do not silently diverge (drift is the failure this plugin exists to prevent).

## The prime directive — one concept, one notebook, one at a time

**One concept = one notebook. Build one notebook at a time. Commit per notebook. Update `STATE.md`
after each. Never bulk-generate many notebooks in one unreviewed pass.**

This is the rule the whole method protects, and it is *earned*, not stylistic:
- Building in bulk and fast has, time and again, destroyed the intuition that is the entire point —
  leaving polished artifacts that no one actually understands, and forcing a restart.
- A capstone that *asserts* a result instead of running the discriminating experiment tends to
  collapse the moment the experiment is finally run. Build the measurement, not the claim.

Slow is the point. Depth is never traded for speed — this is a **heavy-format** engine (see *Two
entry modes*). If a task feels large, that *is* the work: decompose it into one-concept notebooks,
never compress it.

## The lifecycle — the module → notebook loop

A course is a sequence of **modules** (`notebooks/NN_module_slug/`); each module is a sequence of
**notebooks** (`MM_snake_title.ipynb`). Two kinds of notebook inside a module:
- **concept notebooks** — one idea each, maximum intuition, **by hand before any library/abstraction**;
- **integration / demanding-case notebooks** — the real tool with its parameters, then a realistic
  problem that mobilizes everything, evaluated honestly.

How many of each, and the split, is set **per module by a concept tour** (see
`concept-decomposition`) from the concepts the module actually touches — **never a fixed quota**.

The loop (full procedure in the project's `WORKFLOW.md`; live position in `STATE.md`):
1. **Plan the module** — `tutor-plan-module` (plan mode): concept tour → the notebook list, each with
   a one-line objective, prerequisites, and what it builds. Reviewer-gated.
2. **Plan each notebook** — `tutor-plan-notebook` (plan mode): cell-by-cell intent per
   `notebook_template.md`. Validated by Rémy.
3. **Build** one notebook — `tutor-build-notebook`: one concept; by hand first; charter colours;
   fixed seed; every figure followed by a "Read the figure" paragraph.
4. **Gate** — `tutor-review`: `domain-expert-reviewer` + `pedagogy-reviewer` in parallel; ships only
   when **neither** returns a BLOCK.
5. **Visual check** — Rémy runs and validates the executed notebook.
6. **Commit & merge** — run the guards, clear outputs, regenerate `llms.txt`, update `STATE.md`,
   commit on the notebook branch, merge into the module branch.

Everything is **compaction-safe**: `STATE.md` + the active plan hold everything needed to resume
cold. If memory disagrees with these files, the files win. (See `compaction-safe-state`.)

## The notebook anatomy

Each notebook runs **intuition → implementation → interpretation**, with a "Your turn" that belongs
to the learner (the notebook does not solve it) and a "What you built" that names the new capability.
The full cell-by-cell contract lives in `notebook-authoring` and the project's
`docs/notebook_template.md`.

## The review gate (adversarial, not theatre)

Two independent, read-only reviewers, dispatched **in parallel** before any notebook — and any module
plan — ships:
- **`domain-expert-reviewer`** — correctness, honest assumptions and limits, sound evaluation,
  citations. Refuses oversimplification: making an idea understandable is presentation, **never** a
  licence to state something false or hand-wave a limitation.
- **`pedagogy-reviewer`** — progression, exhaustiveness (no concept used before it is established),
  voice and charter compliance, exercise quality.

A reviewer that finds a defect provides a **reproducible check**, not an opinion; a reviewer that
cannot find one says so. Findings are integrated before closure. For deeper or contested results,
escalate to multiple lenses (correctness / domain-semantics / numerical-reproduction) — the same
adversarial spirit, more eyes. A notebook passes only with **no BLOCK** from either reviewer **and**
Rémy's visual sign-off.

## Scientific honesty (the guardrails)

The course's honesty is its value. The generalized guardrails (specialized per domain in the
project's `docs/scientific_claims_guardrails.md`):
- **Describe what the mathematics / code actually shows.** Name objects for what they are; do not
  translate them into a framework's vocabulary to feel oriented. A borrowed term is admitted only
  when it emerges undeniably from the work — and then it is reported as a *result*.
- **A verdict is earned, not asserted.** Never tick a YES/NO, or claim "it works" / "it's open", by
  reasoning about something you have not built and measured. Demonstrate the discriminating experiment.
- **Lead with the limit.** State where a method or claim *fails* before the success it qualifies —
  the boundary is the content.
- **Numbers are converged or labelled**, and **every number quoted in prose is pinned by a committed
  test or recon script** — never an ephemeral `/tmp` artifact. Verification must persist for a
  reviewer (or future-you) to re-run.
- **Cite sources with DOI**; flag heuristic vs. established.

## Voice & charter

- **Warm, empowering, rigorous.** Celebrate what was built; frame difficulty as growth, never a wall;
  never condescend; never false praise. **Ban "obviously / simply / trivially / just"** and their
  equivalents. No decorative emojis — warmth lives in the words.
- **One centralized palette** in `src/<package>/colors.py`; **no hardcoded hex** (enforced by
  `scripts/check_no_hardcoded_hex.py`); apply the style once per notebook; fixed dims/DPI.
- **Notebooks are output-free in git** and run end-to-end from a clean kernel.

## Two entry modes, one heavy engine

The same rigorous engine serves both — depth is never reduced for either:
- **subject → course** — a chosen subject becomes a full multi-module course. `/tutor-init` (subject
  mode) interviews, then `concept-cartographer` + `concept-decomposition` map the concept graph into
  modules and notebooks.
- **repo → course** — a cloned repository becomes a course whose **capstone is reproducing it**.
  `/tutor-init` (repo mode) + `repo-appropriation` explore the code, recover the concepts you must own
  to understand and rebuild it, and lay out the modules.

In both modes, bootstrapping outputs a **scaffold + course map + the first module's plan** — never a
batch of notebooks. The loop builds them one at a time, through the gate.

## Start / resume

- **New repo:** run `/tutor-init`. It interviews, analyzes, and scaffolds — choosing *with you* what
  goes in the project `CLAUDE.md`, which skills/agents/hooks to rely on globally vs. derive locally.
- **Existing repo:** run `tutor-status` (or read `STATE.md` → `WORKFLOW.md` → the active plan) and
  resume **exactly** at the named next action. Do not restart an earlier phase.

---
name: concept-decomposition
description: How to turn a subject or a cloned repo into a concept dependency graph, then into modules and one-concept notebooks — the "concept tour". Use when planning a course's shape or a module (/tutor-init, tutor-plan-module). Pairs with the concept-cartographer agent.
---

# Concept decomposition

How to go from "a subject" (or "a repo") to a buildable course **shape** — a dependency-ordered set
of modules and one-concept notebooks — without bulk-planning and without a fixed quota.

## The concept tour (the core move)

Before deciding any notebook, run a **tour**: list *every* concept the scope touches — objects,
identities, methods, results, prerequisites the field silently assumes. Be exhaustive. The notebook
count **follows** from this inventory; it is never a template.

Dispatch `@concept-cartographer` to produce the raw map (subject mode or repo mode), then refine it
with Rémy. The map gives: the concepts, their dependency DAG, a proposed module grouping, a proposed
notebook list, and the capstone.

## From concepts to structure

- **Dependency order first.** Sort concepts so nothing is used before it is established. The DAG, not
  taste, sets the order.
- **One concept = one notebook.** Split anything that bundles two new ideas. A concept that needs a
  prerequisite the learner lacks becomes its own earlier notebook.
- **Group into modules** by theme — a module is a coherent run of concept notebooks that builds to an
  integration (the method & its parameters) and a **demanding case** (the realistic problem).
- **Name the capstone.** Every module ends in a demanding case; the whole course ends in genuine
  ownership (subject) or a **working reproduction** (repo). Plan backward from it.
- **Smallest set, no gap.** Build the fewest notebooks that leave no concept gap — but never fewer
  than the concepts require. Depth is not reduced for brevity.

## Heavy format, both sources

The same depth serves a chosen subject and a cloned repo. A repo does **not** get a lighter course —
it gets a full course whose capstone is reproducing it (see `repo-appropriation`).

## Output

A `docs/course_map.md` (the living per-module contract) and, per module when opened, a
`docs/plans/module_NN_Name.md` from `TEMPLATE_module.md` (the concept tour + the notebook list with
roles, prerequisites, objectives). Both are reviewer-gated before building begins.

## Honesty

Surface gaps and uncertainty in the map — concepts you are unsure belong, prerequisites you could not
confirm, questions for a human. A map that hides its edges is worse than one that names them.

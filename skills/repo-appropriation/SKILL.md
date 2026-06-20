---
name: repo-appropriation
description: How to reverse-engineer a cloned repository into a full course that teaches genuine understanding AND the ability to reproduce it. Use when /tutor-init runs in repo mode, or when the goal is "I cloned this repo and want to understand and rebuild it" (e.g. a research model like JEPA).
---

# Repo appropriation

Turn a cloned repository you do **not** yet understand into a course that ends with you able to
**rebuild it**. This is the second entry mode of tutor-forge — and it uses the same heavy engine as a
from-scratch course. The capstone is not "describe the code"; it is a faithful reproduction.

## Step 1 — Explore the codebase (read-only, deep)

Dispatch `@concept-cartographer` in repo mode (and `Explore` subagents for breadth). Recover:
- **Entry points & control flow** — how a run starts; the train/eval/inference loop.
- **Core abstractions** — the central objects/classes/functions and how they compose.
- **The math** — the objective, the update, the key equations the code implements (find them in the
  code, not from memory).
- **Data flow** — inputs, transforms, batching, targets.
- **Dependencies** — what heavy lifting is delegated to libraries (and therefore must be understood
  at the interface, not re-derived).
- **The headline result** — what the repo claims to achieve; where it is measured.

Anchor every concept to a location (`file:line`). The course must stay tied to the real repo.

## Step 2 — Recover the concept stack

From the exploration, build the **dependency-ordered concept stack** a learner must own to understand
*and* reproduce the repo — including the prerequisites the repo silently assumes (the math, the
training tricks, the architecture ideas). Use `concept-decomposition` to turn this into modules and
one-concept notebooks.

The arc typically runs: prerequisites the repo assumes → the core idea(s) in isolation, by hand on a
toy → the architecture/algorithm piece by piece → the full method on a small case → **the
reproduction**.

## Step 3 — Define the reproduction capstone

The capstone is the **smallest faithful rebuild that proves understanding**: a minimal
re-implementation that reproduces a headline behaviour or number on a tractable case (not necessarily
the full-scale result). State precisely what it must **demonstrate**, and the measurement that earns
the verdict — never "we reproduced it" by assertion.

## Step 4 — Hand off to the build loop

Output a `course_map.md` whose modules end in the reproduction, scaffold the repo (via `/tutor-init`),
and then build **one notebook at a time** through the gate. Bootstrapping never bulk-generates the
course; it produces the map, the scaffold, and the first module's plan.

## Honesty for repo mode

- Read the code for the truth; do not assume the paper and the code agree — note where they diverge.
- Name what the repo delegates to libraries (you teach the interface and the idea, not a re-derivation
  of everything).
- If full reproduction is infeasible at the learner's scale, say so and scope the capstone to the
  largest faithful piece that *is* reproducible — explicitly.

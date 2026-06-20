---
name: notebook-authoring
description: How to author one course notebook well — the cell-by-cell contract, intuition→implementation→interpretation, by-hand before abstraction, "Read the figure", "Your turn", voice, and charter. Use when building or revising a single notebook in a tutor-forge course (tutor-build-notebook), or planning one (tutor-plan-notebook).
---

# Notebook authoring

How to build **one** notebook so a learner gains genuine intuition, not a transcript. This refines
the project's `docs/notebook_template.md`; the `tutorial-method` skill holds the surrounding loop.

## The one rule

**One concept per notebook** (concept notebooks) or a deliberate integration of a few (the method &
parameters notebook, the demanding case). If you find yourself teaching two new ideas, split.

## Cell order (target ~20 cells)

1. **Header** — `# NN — Title`; one-line purpose; **Prerequisites** (notebook ids); **What you'll be
   able to do** (3–5 action-verb objectives). A warm one-line welcome is encouraged.
2. **Imports** — stdlib / third-party / the course package. Fixed, documented seed; apply the course
   style; palette from the course `colors` module. Never hardcode hex.
3. **Recap / footing** — re-establish the prerequisite ideas, briefly but genuinely. Not "you already
   know X".
4–15. **Body sections**, one concept each:
   - *Intuition* (markdown) — the picture, before any formula.
   - *Implementation* (code) — **by hand first** (the mechanism), then the library/abstraction once
     the mechanism is felt. Small, visualizable data in the fundamentals.
   - **"Read the figure"** (markdown) — after *every* figure, say what we see, kindly and concretely
     (name the regions, the axis, the sign, what changed).
16. **Your turn** — 2–3 exercises, tiered easy → harder. They belong to the learner; the notebook
    does not solve them.
17. **What you built** — celebrate the accomplishment in concrete bullets; restate the new capability.
18. **Going further** (optional) — the deeper/formal view, clearly marked optional.
19. **References** — papers with DOI; `Previous:` / `Next:` links.

## By hand before the library

The learner codes the mechanism (the rule, the update, the derivation) **before** calling the
abstraction that hides it. The library call comes *after* the mechanism is felt, and is checked
against the by-hand result. This builds understanding, not muscle memory.

## The demanding case (when authoring one)

Full honest workflow: look at the data → preprocess → choose → evaluate on held-out data → analyse
errors → **state the limits**. The verdict is **demonstrated by a measured experiment**, never
asserted. Lead with where it fails.

## Voice (non-negotiable)

- Warm, empowering, celebratory — AND rigorous. Frame difficulty as growth; never condescend; never
  false praise.
- **Ban "obviously / simply / trivially / just"** and equivalents. No decorative emojis.
- Everything in the course language — prose, code, identifiers, docstrings.

## Numbers and honesty

- Fixed, documented seed. Every number quoted in prose is reproducible and **pinned by a committed
  test or recon script** (not `/tmp`). Validate against closed forms where they exist.
- Cite with DOI; flag heuristic vs. established. Apply the project's
  `docs/scientific_claims_guardrails.md`.

## Before it ships

Clear outputs; `check_no_hardcoded_hex.py` and `check_notebook_hygiene.py` pass; regenerate
`llms.txt`; both reviewers (`@domain-expert-reviewer`, `@pedagogy-reviewer`) return no BLOCK; Rémy
validates the executed notebook visually.

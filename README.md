# tutor-forge

> Turn a subject — or a repository you cloned and don't yet understand — into a rigorous,
> appropriation-grade course of notebooks, with one battle-tested method.

**tutor-forge** is a [Claude Code](https://docs.claude.com/en/docs/claude-code) plugin. It packages a
pedagogical method that converged independently across several hand-built courses — one concept per
notebook, intuition → implementation → interpretation, a centralized graphic charter, a
compaction-safe `STATE.md`, plans before code, and a two-reviewer gate before anything ships — into a
single installable, versioned source you can apply to any new course.

It serves two entry modes, with the **same depth**:

- **subject → course** — pick a subject; `tutor-init` interviews you, maps the concept graph, and
  scaffolds a full multi-module course.
- **repo → course** — point it at a cloned repository; it explores the code, maps what you must
  understand to **appropriate and reproduce** it, and scaffolds a course whose capstone *is* rebuilding
  the model. (Built for the "I cloned a research repo and barely follow it" case.)

In both modes it produces a **scaffold + course map + the first module's plan** — never a batch of
notebooks. The build loop produces one notebook at a time, through the gate.

## Install

Requires Claude Code.

**From the marketplace (recommended):**

```
/plugin marketplace add Ramdam17/tutor-forge
/plugin install tutor-forge@tutor-forge-marketplace
```

**For local development (clone first):**

```bash
git clone https://github.com/Ramdam17/tutor-forge.git
claude --plugin-dir ./tutor-forge      # from the repo where you want to build a course
```

Validate after install or any change (this — not memory — is the source of truth on schema):

```bash
claude plugin validate ./tutor-forge --strict
```

## Quickstart

From the repository where you want the course to live:

```
/tutor-forge:tutor-init repo /path/to/cloned-repo      # or:  subject "an intro to X"
```

`tutor-init` interviews you, analyzes the subject or repo, and scaffolds the course (its `CLAUDE.md`,
`AGENTS.md`, `STATE.md`, the graphic charter, the guards, and a `course_map.md`). Then loop, one
notebook at a time:

```
/tutor-forge:tutor-plan-module      # concept tour → the notebook list (reviewer-gated)
/tutor-forge:tutor-plan-notebook    # cell-by-cell plan for one notebook
/tutor-forge:tutor-build-notebook   # build it (by hand first, charter, read-the-figure)
/tutor-forge:tutor-review           # the two-reviewer gate (domain + pedagogy)
/tutor-forge:tutor-status           # where are we? — resume after a break or a compaction
```

## What's inside

- **skills/** — the method. `tutorial-method` is the canon; `concept-decomposition`,
  `notebook-authoring`, `repo-appropriation`, `compaction-safe-state` specialize it.
- **agents/** — `domain-expert-reviewer`, `pedagogy-reviewer`, `concept-cartographer` (read-only).
- **commands/** — `tutor-init` plus the per-module / per-notebook loop above.
- **templates/** — the scaffolding (`CLAUDE.md`, `AGENTS.md`, `STATE.md`, `WORKFLOW.md`,
  `notebook_template.md`, the charter, plan skeletons) with `{{TOKEN}}` placeholders.
- **scripts/** — project-agnostic guards (`check_no_hardcoded_hex`, `check_notebook_hygiene`,
  `gen_llms_txt`), copied into each course.
- **hooks/** — surface the course's next action on session start; run the charter guard when a
  notebook changes. Both no-op outside a course.

## The method, in one breath

One concept = one notebook, built one at a time and committed per notebook; notebooks output-free in
git and run end-to-end; intuition → implementation → interpretation, with a "Read the figure" after
every figure and a "Your turn" that belongs to the learner; a warm-but-rigorous voice; a centralized
palette (no hardcoded hex); `STATE.md` + `docs/plans/` as a compaction-safe record; verdicts earned by
measurement, never asserted; and a two-reviewer gate (correctness + pedagogy) before anything ships.
See [`skills/tutorial-method/SKILL.md`](skills/tutorial-method/SKILL.md).

## Template tokens

`tutor-init` fills these placeholders in `templates/` from its interview and analysis:

| Token | Meaning |
|---|---|
| `{{COURSE_TITLE}}` | Human title, e.g. "Intro to Diffusion Models" |
| `{{COURSE_SLUG}}` | Repo/package-friendly slug |
| `{{PACKAGE}}` | Python package under `src/`, e.g. `my_course` |
| `{{SUBJECT}}` | One-line description of the subject matter |
| `{{AUDIENCE}}` | Who it is for, and the assumed background |
| `{{SOURCE_MODE}}` | `subject` or `repo` |
| `{{SOURCE_REPO}}` | (repo mode) the analyzed repository and reproduction target |
| `{{LANGUAGE}}` | Content language (default: English) |
| `{{MODULE_LIST}}` | The numbered module list, from the course map |
| `{{CAPSTONE}}` | The mobilizing problem / reproduction target |
| `{{DATE}}` | Scaffolding date |

## Contributing

See [`AGENTS.md`](AGENTS.md) (the contract for an agent working on the plugin) and
[`CONTRIBUTING.md`](CONTRIBUTING.md). The cardinal rule: the method is **single-sourced** in
`skills/tutorial-method` — improve it there, never fork it.

## License

[MIT](LICENSE) © 2026 Rémy Ramadour.

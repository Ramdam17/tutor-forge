# AGENTS.md — for AI assistants working on tutor-forge

This file is for an agent **working on the tutor-forge plugin itself** (extending or fixing it).

> **Scope split.**
> - An agent **using** tutor-forge to build a course follows the plugin's **skills** (`tutorial-method`
>   first) and the generated course's own `CLAUDE.md` / `AGENTS.md`.
> - An agent **working on this plugin** follows this file + the `README.md`.
> - Nothing internal or secret lives here; this repo is public.

## What this repo is

A Claude Code **plugin**: the single source of a tutorial-building method. It turns a subject — or a
cloned repository — into a rigorous, appropriation-grade course of notebooks. It bundles **skills**
(the method, as knowledge), **agents** (review & planning), **commands** (operations), **templates**
(scaffolding copied into target repos), **scripts** (project-agnostic guards), and **hooks**.

## Repo map

- `.claude-plugin/plugin.json` — the manifest. `.claude-plugin/marketplace.json` — a single-plugin
  marketplace so the repo installs directly.
- `skills/<name>/SKILL.md` — the method. **`tutorial-method` is the canon (the heart)**;
  `concept-decomposition`, `notebook-authoring`, `repo-appropriation`, `compaction-safe-state`
  specialize it.
- `agents/*.md` — `domain-expert-reviewer`, `pedagogy-reviewer`, `concept-cartographer` (all read-only).
- `commands/*.md` — `tutor-init` (the bootstrap) + `tutor-plan-module`, `tutor-plan-notebook`,
  `tutor-build-notebook`, `tutor-review`, `tutor-status`.
- `templates/*.tmpl` and `templates/plans/` — scaffolding assets. They use `{{TOKEN}}` placeholders
  that `tutor-init` fills (token table in `README.md`).
- `scripts/*.py` — project-agnostic guards (`check_no_hardcoded_hex`, `check_notebook_hygiene`,
  `gen_llms_txt`); copied verbatim into the courses tutor-forge scaffolds.
- `hooks/hooks.json` + `scripts/hooks/*.sh` — SessionStart (surface the course's next action) and
  PostToolUse·NotebookEdit (run the charter guard); both **no-op outside a tutor-forge course**.

## The cardinal rule: single-source the canon

The whole point of this plugin is that the method lives in **one** place. Change the method in
`skills/tutorial-method` (and the affected template/agent) — never fork it. If a course needs a
variation, it specializes through its own `CLAUDE.md`; it does not copy-edit the canon. This is the
drift the plugin exists to prevent.

## Conventions

- **Templates use `{{TOKEN}}`** (double-brace). A new token must be added to the README table **and**
  filled by `tutor-init`. Zero unfilled `{{` should survive scaffolding.
- **Scripts are project-agnostic** — they discover `src/*/colors.py` and derive titles; never hardcode
  a package name. They are copied as-is into generated courses.
- **Agents are domain-agnostic** — they read the target project's `CLAUDE.md` + `docs/` for specifics.
  `tutor-init` may derive a domain-specialized *local* reviewer in a course's `.claude/agents/`.
- **Prose is the contract.** The markdown in skills/agents/commands is what an LLM reads — keep it
  imperative, concrete, and consistent with `tutorial-method`.

## Validate before you ship

```bash
claude plugin validate . --strict
```

Run it after any change to the manifest, hooks, or component layout. JSON must parse; hook scripts
must be executable, carry a shebang, and reference `${CLAUDE_PLUGIN_ROOT}` / `${CLAUDE_PROJECT_DIR}`
(never absolute paths).

## Adding a component

- **Skill:** `skills/<name>/SKILL.md` with `name` + `description` frontmatter (the description states
  *when to use it*).
- **Agent:** `agents/<name>.md` with `name`, `description`, `tools`; read-only reviewers grant no
  Write/Edit.
- **Command:** `commands/<name>.md` with `description` (+ `argument-hint`); invoked as
  `/tutor-forge:<name>`.
- **Template:** `templates/<name>.tmpl`; wire it into `tutor-init`'s scaffold list and the README
  token table.

## Conventions for generated courses (what the templates encode)

One concept per notebook; build one at a time; notebooks output-free in git; intuition →
implementation → interpretation; a "Read the figure" after every figure; a centralized palette (no
hardcoded hex); `STATE.md` + `docs/plans/` as the compaction-safe record; a two-reviewer gate before
anything ships. See `skills/tutorial-method`.

## Don't commit

Notebook outputs, `.venv/`, caches, `.DS_Store`, secrets (see `.gitignore`); and the dogfood/scratch
course used to test scaffolding.

## Running things

This repo ships no installable Python package — the guard scripts run on the stdlib
(`python3 scripts/<guard>.py`). To try the plugin from a target repo: `claude --plugin-dir .`, then
`/tutor-forge:tutor-init`.

---
description: Bootstrap a repository into a tutor-forge course — interview, analyze (subject or cloned repo), and scaffold the full method (CLAUDE.md, STATE, plans, charter, guards), deriving locally what should be local. Never bulk-generates notebooks.
argument-hint: [subject "<one-line>" | repo <path-to-cloned-repo>]
---

# /tutor-init — bootstrap a course

Configure the current repository (`${CLAUDE_PROJECT_DIR}`) as a tutor-forge course. Follow the
`tutorial-method` skill. **Ask, don't impose** — every structural choice is presented to Rémy before
it is written (global preference: propose, never restructure unilaterally).

## 0. Load the method
Invoke `tutorial-method` and `concept-decomposition`. For repo mode, also `repo-appropriation`.

## 1. Determine the mode
From `$ARGUMENTS`, or by asking (AskUserQuestion):
- **subject** — a course on a chosen subject.
- **repo** — a course that teaches understanding AND reproduction of a cloned repository.

## 2. Interview (AskUserQuestion)
- **Both:** audience & assumed background; content language (default English); deliverable (notebooks
  only / + markdown reports); a short course title, slug, and python package name.
- **subject:** the subject, its scope/ambition, the target capability (the capstone).
- **repo:** the repo path; what "done" means (which headline behaviour/result to reproduce); the
  learner's current background vs. what the repo assumes.

## 3. Analyze → the concept map
Dispatch `@concept-cartographer` (subject or repo mode). For repo mode, also use `Explore` subagents
for breadth and anchor concepts to `file:line`. Refine the returned map **with Rémy**: the
dependency-ordered concepts, the proposed modules, the one-concept notebooks, the capstone. This is
the map only — do **not** write notebooks.

## 4. Propose the configuration (ask before writing)
Present for approval:
- the **module list** (→ `course_map.md` + the `notebooks/NN_*/` folders);
- what goes in the project **`CLAUDE.md`** (subject, audience, arc, language, package);
- the **derivation policy**: rely on the plugin's global skills/agents/hooks by default; derive a
  **local** specialized reviewer only where the domain needs one (e.g. a `@<domain>-expert-reviewer`
  in `.claude/agents/`). Name any local derivations and why.

## 5. Scaffold (write into `${CLAUDE_PROJECT_DIR}`)
Read each template from `${CLAUDE_PLUGIN_ROOT}/templates/`, fill the `{{TOKENS}}` (see the plugin
README table), and write:
- `CLAUDE.md`, `AGENTS.md` (root).
- `docs/`: `WORKFLOW.md`, `STATE.md`, `notebook_template.md`, `course_map.md` (module list +
  per-module concepts), `common_errors.md`, `scientific_claims_guardrails.md` (fill the domain
  section), `LESSONS.md`.
- `docs/plans/`: copy `TEMPLATE_module.md`, `TEMPLATE_notebook.md`.
- `src/<package>/`: `__init__.py` (export `colors`, `viz`), `colors.py`, `viz.py` (from the `.tmpl`,
  substituting the package name).
- `scripts/`: copy `check_no_hardcoded_hex.py`, `gen_llms_txt.py`, `check_notebook_hygiene.py`
  (project-agnostic — copy as-is, no substitution).
- `pyproject.toml` (from the `.tmpl`); `tests/` with a placeholder test; `.gitignore`.
- `notebooks/NN_module_slug/` empty folders per the module list; generate `llms.txt`
  (`python scripts/gen_llms_txt.py "<title>"`).
- Derive any approved **local** agents in `.claude/agents/` (copy the global agent, specialize its
  system prompt to the domain).

## 6. Finish
- Set `STATE.md`: phase `idle`, next action = "Plan module 01 — run `tutor-plan-module`".
- **Do not commit** unless Rémy asks (global git preference). Offer `git init` (if needed) + a first
  scaffold commit.
- Point to the next step: `tutor-plan-module` to plan module 01. **No notebooks are generated here** —
  bootstrapping outputs a scaffold + course map + (next) the first module's plan.

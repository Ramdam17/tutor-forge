# Contributing to tutor-forge

Thanks for improving tutor-forge. It is a Claude Code plugin: most of the "code" is the prose contract
an LLM reads (skills, agents, commands), plus templates and a few small Python guards.

## Principles

- **Single-source the canon.** The method lives in `skills/tutorial-method`. Improve it there (and the
  affected template or agent) — never fork it into a course. See `AGENTS.md` for the repo map and
  conventions.
- **Keep scripts project-agnostic** and **templates token-driven** (`{{TOKEN}}`): add a new token to
  the README table *and* wire it into `tutor-init`.
- **Generated courses are output-free** and follow the house style.

## Before you open a PR

```bash
claude plugin validate . --strict            # must pass
python3 scripts/check_no_hardcoded_hex.py    # if you touched the charter or scripts
```

- JSON parses; hook scripts are executable, carry a shebang, and use `${CLAUDE_PLUGIN_ROOT}` /
  `${CLAUDE_PROJECT_DIR}` (never absolute paths).
- Prose stays imperative, concrete, and consistent with `tutorial-method`.

## Reporting / proposing

Open an issue describing the gap or the proposed change. For a change to the method itself, say which
lesson from real course-building motivates it — the method earns its rules from practice.

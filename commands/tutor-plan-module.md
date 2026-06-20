---
description: Plan one module of a tutor-forge course — run the concept tour, propose the one-concept notebook list, reviewer-gate it, and on approval persist docs/plans/module_NN_Name.md. Runs in plan mode.
argument-hint: [NN_ModuleName]
---

# /tutor-plan-module

Plan mode. Follow `tutorial-method`, `concept-decomposition`, and the project's `docs/WORKFLOW.md`.

1. **Open the module.** `git switch main && git switch -c module/NN_Name`. Set `STATE.md`: phase
   `module-plan`, next action = "draft module plan".
2. **Concept tour.** Dispatch `@concept-cartographer` (or run the tour directly) over this module's
   scope. List **every** concept it touches, then split into one-concept notebooks + the
   method-&-parameters notebook + the demanding case. Fill `TEMPLATE_module.md`. No fixed quota — the
   count follows the tour.
3. **Reviewer gate.** Phase `module-plan-review`. Dispatch `@domain-expert-reviewer` and
   `@pedagogy-reviewer` in parallel on the draft (share it inline — plan mode may block writing the
   file). Fold fixes until **no BLOCK**.
4. **Approve & persist.** Present via ExitPlanMode; on Rémy's approval, write
   `docs/plans/module_NN_Name.md`, update `docs/course_map.md` and `STATE.md` (phase
   `module-plan-approved`, next action = "plan notebook 01"), and commit.

No notebooks are built here.

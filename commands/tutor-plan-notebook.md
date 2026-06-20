---
description: Plan one notebook cell-by-cell (one concept), validated by Rémy. On approval persist docs/plans/NN_Name__MM_title.md. Plan mode; no reviewer gate at plan stage.
argument-hint: [NN_Name__MM_title]
---

# /tutor-plan-notebook

Plan mode. Follow `notebook-authoring` and the project's `docs/notebook_template.md`.

1. **Open the notebook.** `git switch module/NN_Name && git switch -c notebook/NN_Name__MM_title`.
   Set `STATE.md`: phase `notebook-plan`, active branch, next action.
2. **Draft the cell-by-cell intent** (one concept) following `TEMPLATE_notebook.md`: header → recap →
   body (intuition → implementation → "Read the figure") → Your turn → What you built → References.
   Measure the anchor numbers where possible; lead with limits where there are any.
3. **Approve & persist.** Present via ExitPlanMode; on Rémy's approval (no reviewer gate at plan stage —
   reviewers return on the built notebook), write `docs/plans/NN_Name__MM_title.md`, set `STATE.md`
   phase `notebook-plan-approved`, and commit.

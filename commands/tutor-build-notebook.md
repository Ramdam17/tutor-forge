---
description: Build one notebook from its approved plan, following the charter and the authoring contract. Then hand off to tutor-review.
argument-hint: [NN_Name__MM_title]
---

# /tutor-build-notebook

Follow `notebook-authoring`. Build the `.ipynb` per the approved
`docs/plans/NN_Name__MM_title.md`. Set `STATE.md` phase `notebook-build`.

- **One concept.** By hand before the library/abstraction; small, visualizable data in the
  fundamentals.
- **Charter.** Apply the course style once; colours from the project palette; **no hardcoded hex**;
  seed fixed and documented.
- **Every figure followed by a "Read the figure" paragraph.** Everything in the course language.
- **Pin every quoted number** with a committed test or recon script (never `/tmp`). Validate against
  closed forms where they exist.
- Keep the notebook **output-free**; it must run end-to-end from a clean kernel.

When built, run `tutor-review` (the two-reviewer gate), then Rémy's visual check, then the
end-of-notebook checklist in `WORKFLOW.md` before committing.

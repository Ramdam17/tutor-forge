"""Check notebook hygiene: output-free in git, a fixed seed, and figures that are read.

Three checks across every ``notebooks/**/*.ipynb``:

1. **Output-free (hard, fails the build).** No committed cell outputs and no ``execution_count``.
   Notebooks are a clean record; outputs belong to the run, not the repo.
2. **Seed present (soft, warns).** At least one ``seed`` reference, so runs are reproducible.
3. **Figures are read (soft, warns).** Each code cell that draws a figure should be followed by a
   markdown cell — the "Read the figure" paragraph the house style requires.

Soft checks warn but never fail; they surface drift without blocking. Run::

    uv run python scripts/check_notebook_hygiene.py

Exit code 0 = output-free (warnings allowed), 1 = at least one notebook carries outputs.

Console output is intentionally verbose — every notebook and every warning is printed.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NB_DIR = ROOT / "notebooks"
SEED = re.compile(r"seed", re.IGNORECASE)
# Heuristic markers that a code cell produces a figure worth reading.
FIGURE = re.compile(r"\b(plt\.|\.plot\(|\.imshow\(|savefig|sns\.|\.bar\(|\.scatter\(|\.hist\()")


def _cell_text(cell: dict) -> str:
    src = cell.get("source", [])
    return "".join(src) if isinstance(src, list) else str(src)


def check_notebook(path: Path) -> tuple[list[str], list[str]]:
    """Return (errors, warnings) for one notebook."""
    nb = json.loads(path.read_text())
    cells = nb.get("cells", [])
    rel = path.relative_to(ROOT)
    errors: list[str] = []
    warnings: list[str] = []

    # 1. Output-free (hard).
    for n, cell in enumerate(cells):
        if cell.get("cell_type") != "code":
            continue
        if cell.get("outputs"):
            errors.append(f"{rel} [cell {n}]: carries committed output(s) — clear before commit")
        if cell.get("execution_count") is not None:
            errors.append(f"{rel} [cell {n}]: has execution_count — clear before commit")

    # 2. Seed present (soft).
    if not any(SEED.search(_cell_text(c)) for c in cells if c.get("cell_type") == "code"):
        warnings.append(f"{rel}: no 'seed' reference found — is the notebook reproducible?")

    # 3. Figures are read (soft).
    for n, cell in enumerate(cells):
        if cell.get("cell_type") != "code" or not FIGURE.search(_cell_text(cell)):
            continue
        nxt = cells[n + 1] if n + 1 < len(cells) else None
        if not nxt or nxt.get("cell_type") != "markdown":
            warnings.append(f"{rel} [cell {n}]: figure not followed by a 'Read the figure' markdown")

    return errors, warnings


def main() -> int:
    """Scan notebooks/, print every result, return process exit code."""
    if not NB_DIR.exists():
        print(f"no notebooks/ directory at {NB_DIR} — nothing to check")
        return 0

    nbs = sorted(p for p in NB_DIR.rglob("*.ipynb") if ".ipynb_checkpoints" not in p.parts)
    all_errors: list[str] = []
    all_warnings: list[str] = []

    for p in nbs:
        errors, warnings = check_notebook(p)
        status = "OK" if not errors else "OUTPUTS PRESENT"
        print(f"  [{status}] {p.relative_to(ROOT)} ({len(warnings)} warning(s))")
        all_errors += errors
        all_warnings += warnings

    if all_warnings:
        print(f"\n{len(all_warnings)} warning(s) (soft — not blocking):")
        for w in all_warnings:
            print(f"  warn: {w}")

    if all_errors:
        print(f"\n{len(all_errors)} hygiene error(s) — notebooks must be output-free in git:")
        for e in all_errors:
            print(f"  error: {e}")
        return 1

    print(f"\nAll {len(nbs)} notebook(s) are output-free. Hygiene respected.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

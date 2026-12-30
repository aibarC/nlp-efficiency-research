"""Validate tracked lesson conventions without executing any notebook code."""
import json
import sys
from pathlib import Path


def check(path):
    notebook = json.loads(path.read_text(encoding="utf-8"))
    cells = notebook["cells"]
    if notebook.get("nbformat") != 4 or not cells:
        raise ValueError("expected a non-empty Jupyter v4 notebook")
    count = 0
    for index, cell in enumerate(cells, start=1):
        if cell["cell_type"] != "code":
            continue
        count += 1
        if cell.get("outputs") or cell.get("execution_count") is not None:
            raise ValueError(f"cell {index} has saved results or an execution count")
        source = "".join(cell["source"])
        # This introductory lab deliberately uses plain Python, without IPython magics.
        compile(source, f"{path.name}, cell {index}", "exec")
    if not count:
        raise ValueError("no code cells")
    return count


def main():
    root = Path(__file__).resolve().parents[1]
    paths = sorted(p for p in (root / "notebooks").rglob("*.ipynb")
                   if ".ipynb_checkpoints" not in p.parts)
    if not paths:
        sys.exit("No notebooks found")
    failed = False
    for path in paths:
        try:
            print(f"{path.relative_to(root)} — {check(path)} clean Python cells")
        except (OSError, TypeError, KeyError, ValueError, SyntaxError) as exc:
            failed = True
            print(f"{path.name} — {exc}", file=sys.stderr)
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())

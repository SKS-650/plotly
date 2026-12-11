"""Execute every code cell of every notebook to prove the examples run.

Cells tagged with `# skip-verify` (e.g. optional kaleido/dash deps) are skipped.
Run from the repo root so relative paths like data/sales.csv resolve.
"""

import time
from pathlib import Path

import nbformat as nbf

ROOT = Path(__file__).resolve().parents[1]
NB_DIR = ROOT / "notebooks"


def main() -> None:
    import os

    os.chdir(NB_DIR)  # match the cwd a notebook has when run from notebooks/
    failures = []
    for nb_path in sorted(NB_DIR.glob("*.ipynb")):
        nb = nbf.read(nb_path, as_version=4)
        ns = {"__name__": "__main__"}
        started = time.perf_counter()
        for idx, cell in enumerate(c for c in nb.cells if c.cell_type == "code"):
            if "# skip-verify" in cell.source:
                print(f"  skipped cell {idx} (tagged)")
                continue
            try:
                exec(compile(cell.source, f"{nb_path.name}[cell {idx}]", "exec"), ns)
            except Exception as exc:  # noqa: BLE001
                failures.append((nb_path.name, idx, repr(exc)))
                print(f"  FAIL {nb_path.name} cell {idx}: {exc!r}")
        print(f"OK {nb_path.name} ({time.perf_counter() - started:.1f}s)")
    if failures:
        raise SystemExit(f"{len(failures)} failing cells")
    print("all notebooks verified")


if __name__ == "__main__":
    main()

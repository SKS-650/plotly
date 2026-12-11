"""Build .ipynb notebooks in notebooks/ from markdown sources in lessons/.

Lesson source format:
- Plain markdown text   -> notebook markdown cells
- Fenced ```python blocks -> notebook code cells
- `<!--split-->` inside markdown text forces a new markdown cell
"""

from pathlib import Path

import nbformat as nbf

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "lessons"
OUT = ROOT / "notebooks"


def build_lesson(path: Path) -> Path:
    lines = path.read_text(encoding="utf-8").splitlines()
    cells = []
    md_buf: list[str] = []
    code_buf: list[str] = []
    in_code = False

    def flush_markdown() -> None:
        text = "\n".join(md_buf).strip()
        md_buf.clear()
        if not text:
            return
        for part in text.split("<!--split-->"):
            part = part.strip()
            if part:
                cells.append(nbf.v4.new_markdown_cell(part))

    def flush_code() -> None:
        src = "\n".join(code_buf).strip("\n")
        code_buf.clear()
        if src.strip():
            cells.append(nbf.v4.new_code_cell(src))

    for line in lines:
        stripped = line.strip()
        if stripped.startswith("```python"):
            flush_markdown()
            in_code = True
            continue
        if in_code and stripped == "```":
            flush_code()
            in_code = False
            continue
        (code_buf if in_code else md_buf).append(line)
    flush_markdown()
    flush_code()

    nb = nbf.v4.new_notebook(cells=cells, metadata={"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"}, "language_info": {"name": "python"}})
    target = OUT / (path.stem + ".ipynb")
    nbf.write(nb, target)
    return target


def main() -> None:
    OUT.mkdir(exist_ok=True)
    for stale in OUT.glob("*.ipynb"):
        stale.unlink()
    for src in sorted(SRC.glob("*.md")):
        target = build_lesson(src)
        n_code = sum(1 for c in nbf.read(target, as_version=4).cells if c.cell_type == "code")
        print(f"built {target.name}: {n_code} code cells")


if __name__ == "__main__":
    main()

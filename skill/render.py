#!/usr/bin/env python3
"""Render a class folder's report.py to REPORT.md.

    .venv/bin/python course/skill/render.py 05-omics-analysis
    (on Windows the environment's Python is .venv/Scripts/python.exe)

Converts the percent-format report.py to a notebook, executes it with the class folder
as the working directory, and writes REPORT.md beside it and its figures to
outputs/figures/. Code cells tagged "parameters" or "show" appear in full; every other
code cell is folded into a <details> block that GitHub and VS Code open with a click.
Outputs always appear. If the class folder has a src/ folder of code that report.py
imports, or the repository has a shared/ folder of code several classes import, that
code is appended to REPORT.md, folded, so the report shows everything that ran. The
first line of REPORT.md records the commit of the course materials this script came
from. REPORT.md is generated: never edit it by hand.

Needs jupytext, nbclient, nbconvert and ipykernel.
"""
from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
import time
from pathlib import Path

import jupytext
from nbclient import NotebookClient
from nbconvert import MarkdownExporter
from nbconvert.writers import FilesWriter

TEMPLATE = Path(__file__).resolve().parent / "render-template.md.j2"
FIGURES = "outputs/figures"   # relative to the class folder


def materials_commit() -> str:
    """The commit of the course materials this script is part of, for the report's header.

    A report's own history does not hold the script that rendered it, because course/
    is not committed in a student's repository. The commit says which version did.
    """
    try:
        done = subprocess.run(
            ["git", "-C", str(Path(__file__).resolve().parent), "rev-parse", "--short=12", "HEAD"],
            capture_output=True, text=True, check=True)
        return done.stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return "unknown"


def code_appendix(folder: Path) -> str:
    """The code report.py imports, so the report shows everything that ran.

    Covers src/ in the class folder and shared/ at the top of the repository. Each
    Python file is folded under its own name, in path order. An __init__.py holding
    only a docstring is left out.
    """
    def source(p: Path) -> str:
        return p.read_text(encoding="utf-8")

    def substantive(p: Path) -> bool:
        return not (p.name == "__init__.py" and len(source(p).strip().splitlines()) <= 1)

    def section(root: Path, title: str, intro: str) -> str:
        files = [p for p in sorted(root.rglob("*.py"))
                 if "__pycache__" not in p.parts and substantive(p)]
        if not files:
            return ""
        parts = [f"\n## Appendix: code in `{title}`\n", intro + "\n"]
        for p in files:
            rel = p.relative_to(root.parent).as_posix()
            parts.append(f"<details><summary><code>{rel}</code></summary>\n\n"
                         f"```python\n{source(p).rstrip()}\n```\n\n</details>\n")
        return "\n".join(parts)

    return (section(folder / "src", "src/",
                    "The functions `report.py` imports. Every choice that changes a result "
                    "is passed in from the parameters cell.")
            + section(folder.parent / "shared", "shared/",
                      "Code at the top of the repository that several classes import."))


def render(folder: Path, timeout: int) -> Path:
    src = folder / "report.py"
    if not src.exists():
        sys.exit(f"no report.py in {folder}")
    nb = jupytext.read(src)
    nb.metadata["kernelspec"] = {"name": "python3", "display_name": "Python 3", "language": "python"}

    # Clear the figures before report.py runs, not after: the render names the figures
    # it extracts by position, so stale ones must go, but a figure report.py saves
    # there under its own name has to survive the render.
    figures = folder / FIGURES
    if figures.exists():
        shutil.rmtree(figures)

    start = time.time()
    NotebookClient(nb, timeout=timeout, kernel_name="python3",
                   resources={"metadata": {"path": str(folder)}}).execute()
    took = time.time() - start

    exporter = MarkdownExporter(template_file=str(TEMPLATE))
    body, resources = exporter.from_notebook_node(
        nb, resources={"output_files_dir": FIGURES, "unique_key": "figure"})
    header = ("<!-- Generated from report.py by course/skill/render.py "
              f"(course materials at commit {materials_commit()}). "
              "Do not edit by hand: change report.py and render again. -->\n\n")
    body = header + body + code_appendix(folder)
    FilesWriter(build_directory=str(folder)).write(body, resources, notebook_name="REPORT")
    out = folder / "REPORT.md"
    print(f"{out}  ({took:.0f} s to execute)")
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("folders", nargs="+", type=Path, help="class folders, e.g. 05-omics-analysis")
    ap.add_argument("--timeout", type=int, default=1800, help="seconds allowed per cell")
    args = ap.parse_args()
    for f in args.folders:
        render(f.resolve(), args.timeout)

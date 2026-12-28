# Writing report.py and rendering REPORT.md

This guide covers the default, `report.py`, and then the other ways a student may make
`REPORT.md` (the last section).

`report.py` is the analysis and its write-up in one file, in Jupyter's percent format:
`# %% [markdown]` cells hold prose, `# %%` cells hold code. It runs as a script, and VS
Code opens it as a notebook with Run Cell buttons. Rendered, it becomes `REPORT.md`, a
short paper with its figures and tables in place.

Setting up the class put a `report.py` in the class folder, copied from
[`report-template.py`](report-template.py); start from that.

## Sections

Five, in this order, each a `## ` heading in a markdown cell:

1. **Background and rationale.** Why this step, what it has to establish, and what
   earlier classes handed to it. A few paragraphs a reader new to the project can follow.
2. **Inputs.** Every input and where it came from: an accession and its URL, a file from
   an earlier class folder, a date for anything queried live.
3. **Methods.** Starts with the parameters cell, then the steps, each with a sentence
   saying what it does and why.
4. **Results.** What was found, in figures, tables and sentences that state the numbers.
   A sentence beside each figure says what it shows.
5. **Outputs.** The files this work writes, what the next class needs from them, and what
   was not done.

## The parameters cell

The first code cell in Methods is tagged `parameters`:

```python
# %% tags=["parameters"]
MIN_COUNT = 10      # reads for a gene to count as expressed in a sample
```

Every choice that can change a result goes here, one per line, with a comment giving the
reason. No number that changes a result appears anywhere else in the file: a threshold
used in the code is a name from this cell. A reader should be able to change a result by
changing one line here. When the student asks to try a different choice, change the line
here, nowhere else.

## What the reader sees

In `REPORT.md`, the parameters cell and any code cell tagged `show` appear in full. Every
other code cell is folded behind a "Code" link. Tag `show` on the few short cells where a
parameter takes effect, such as the filter, the model or the test, so a reader can see
the choice applied:

```python
# %% tags=["show"]
expressed = (counts >= MIN_COUNT).sum(axis=1) >= MIN_SAMPLES
```

Leave loading, reshaping and plotting untagged, so they fold.

## Files

- **Downloads** go in `data/` inside the class folder, skipping files already there.
- **Judgments a person made**, such as a review of search results, go in `inputs/`.
  `report.py` reads them and never writes them.
- **Everything `report.py` writes** goes in `outputs/`, including the files the next
  class reads.
- **Figures** shown in a cell are saved by the render to `outputs/figures/`, named by
  their position in the report (`figure_26_0.png`), so adding a cell renames every
  figure after it. A figure that anything outside the report links to, such as the
  white paper in `paper/`, needs a name that stays: have `report.py` save it to
  `outputs/figures/` under a name of its own (`fig.savefig("outputs/figures/volcano.png")`)
  and link to that file.
- **Tables** are shown as markdown, with `display(Markdown(...))` (the template's
  `md_table`), not as printed or HTML data frames, so they render on GitHub.

## Code in src/

`report.py` may import functions from a `src/` folder in the class folder
(`from src.geo import search_geo`). Use it for machinery a reader of the report does not
need to follow: fetching and parsing files, talking to an API, long helper functions.
Keep in `report.py` everything a reader should see take effect: the filter, the model,
the test, the thresholds. A short analysis needs no `src/`.

- **No choice hides in `src/`.** Every value that can change a result is an argument
  with no default, passed from the parameters cell. Write `filter_genes(counts,
  MIN_COUNT)`, never `def filter_genes(counts, min_count=10)`.
- **Give each function a docstring** saying what it does, in a sentence a student can
  follow.
- **The render shows it.** `render.py` appends every file in `src/` to `REPORT.md`,
  folded under its name, so the report still shows everything that ran.
- When several classes need the same code, move it to a `shared/` folder at the top of
  the repository rather than copying it into each class's `src/`, under the same rules
  as `src/`. `report.py` runs in its class folder, so it has to add the repository root
  to the import path before importing from there:

  ```python
  import sys
  sys.path.insert(0, "..")   # the repository root, where shared/ is
  from shared.geo import search_geo
  ```

  `render.py` appends the files in `shared/` to `REPORT.md` after those in `src/`.

## Keep the render fast

Rendering reruns everything. Anything taking more than a few minutes, a large download
aside, goes in a script in `scripts/`. `report.py` reads its saved results, and Methods
names the script and how to run it.

## The environment

Every class runs in one Python environment, `.venv/` at the repository root, built from
`requirements.txt` and never committed. Use that environment's Python for everything,
not `python` or `python3`, which may be a different Python without the analysis
packages. It is `.venv/bin/python` on macOS and Linux and `.venv\Scripts\python.exe` on
Windows; the commands in this guide are written the first way. If `.venv/` is missing,
create it:

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
```

If there is no `requirements.txt` yet, start one with the packages the render needs,
each pinned to the version the install reports: `jupytext`, `nbclient`, `nbconvert`,
`ipykernel` and `pandas`.

When the analysis needs a package the environment lacks, add it to `requirements.txt`
with its exact version (`name==1.2.3`), install it with
`.venv/bin/pip install -r requirements.txt`, and commit `requirements.txt` with the
render that first uses it. Never install a package that is not in `requirements.txt`:
the next person to build the environment would not get it.

## Rendering

From the repository root:

```bash
.venv/bin/python course/skill/render.py NN-short-name
```

This executes `report.py` in its folder and writes `REPORT.md`, with its figures in
`outputs/figures/`. Never edit `REPORT.md` by hand: change `report.py` and render again.
Read the rendered report before telling the student it is done, and before committing.

Rendering twice must give the same `REPORT.md`. Check with `git diff` after a second
render. If it changes, something is random without a seed, or reads a live source. Fix
the first; date the second in Inputs, or save what the live source returned to
`outputs/` and read it from there.

The first line of `REPORT.md` records the commit of the course materials whose
`render.py` made it, so that anyone checking the report later can render it with the
same script. That line changes when `course/` has been updated between two renders;
it is the one difference that needs no fixing.

## Other ways to make REPORT.md

`report.py` is the default. Two other ways are allowed, and the student decides; do not
switch on your own.

**When nothing is computed.** A class whose work is writing, reading or reviewing, with
no numbers, tables or figures produced from data, may have a `REPORT.md` written
directly, in the same five sections. Anything it cites from earlier classes is linked by
relative path. If a number from data turns up after all, it comes from code in the
folder, and the class moves to `report.py` or another way below.

**When the student wants another tool,** such as a Jupyter notebook (`report.ipynb`),
R Markdown or Quarto (`report.Rmd`, `report.qmd`), or scripts whose results a written
report draws on. Use what they choose, put its source at the top of the class folder in
place of `report.py`, and record the choice under Inputs in `PLAN.md`. The same
guarantees must hold:

- **The five sections,** in order, in `REPORT.md`.
- **The choices together.** Every choice that can change a result sits in one place
  near the top of the source (a parameters cell, a `params:` header, a settings block at
  the top of a script), each with its reason. No result-changing number elsewhere.
- **Every number from code.** Each number, table and figure in `REPORT.md` is produced
  by code in the folder. A report written by hand from scripts' results quotes them from
  files in `outputs/` that the scripts write, never from memory or a terminal.
- **One command remakes it.** Methods states the command that reruns the work and
  remakes `REPORT.md` and `outputs/` (for example `jupyter nbconvert --execute --to
  markdown report.ipynb --output REPORT`, or `Rscript -e 'rmarkdown::render("report.Rmd")'`).
- **It repeats.** Running that command twice gives the same `REPORT.md`; check with
  `git diff`, as for `report.py`.
- **Code shows.** A reader of `REPORT.md` can see the code that made each result, in the
  report or in files it links to.

`render.py` and the show-and-fold layout are for `report.py` only. Class 5's exercises
("walk the `.py`", "rerun and diff") are written for `report.py`; a student using another
tool does the same things in it: find each choice in the source, and rerun the command.

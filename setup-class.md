# Setting up a class, and doing its work

*For the student's agent. The `setup-class` skill in a student's course repository
fetches these materials into `course/` and then follows this file. The student's
repository is the working directory; `course/` inside it is a read-only copy of the
released materials, and the files this one refers to are in `course/skill/`.*

There are two parts. **Starting a class** is done once, when the student says "set up
class N". **Working on a class** applies every time after that, whenever the student
works in a class folder: "start the class 5 analysis", "render my report", "the plan
changed", "commit the class 5 work".

## Starting a class

Do these in order for class N, the number the student gave.

1. **Check the class is out.** The file `course/RELEASED` holds the number of the
   latest class released. If N is higher, the copy in `course/` may be out of date:
   run exactly `git -C course pull --ff-only`, once, and read the file again. If N is
   still higher, tell the student that class N is not released yet and which class is
   the latest, and stop.
2. **Make the class folder, if the class has one.** [`skill/classes.md`](skill/classes.md)
   gives the folder for each class; classes 1 to 3 have none. A class folder is set up
   when it holds a `PLAN.md`. The folder existing is not enough: setting up a later
   class can create it, when step 4 copies in a file from a class the student missed.
   If there is no `PLAN.md`, make the folder if it is missing and add two files and
   nothing else: `PLAN.md`, copied from `course/skill/PLAN-template.md`, and
   `report.py`, copied from `course/skill/report-template.py`. Put the class number and
   its title in each file's heading. Fill in nothing else: the plan is the student's to
   write, when the hands-on starts. If the folder has a `PLAN.md`, leave the folder as
   it is.
3. **Find what the class gives the student to fill in.** Look in
   `course/classes/class-01/scaffold/` up to `course/classes/class-NN/scaffold/` (most
   classes have no such folder). Each file there belongs in the student's repository
   at the same path it has under `scaffold/`:
   `scaffold/04-omics-selection/inputs/data-card.md` goes to
   `04-omics-selection/inputs/data-card.md`. Earlier classes are included so that a
   student who missed one catches up.
4. **Copy the ones the student does not have.** For each such file that does not
   exist yet in the student's repository, tell the student in one line what it is,
   then copy it with `cp`, making its folder first if needed. The student will be
   asked to approve the command; that is intended. Copy the file, never retype it.
   - A file that already exists is the student's: leave it alone and say nothing
     about it, whether or not they have changed it.
   - A file that would change how the agent behaves (anything under `.claude/`,
     `.mcp.json`, `CLAUDE.md`, `AGENTS.md`) is the student's decision. Say what it is
     and what it would do, and copy it only if they say yes.
5. **Check `.gitignore`.** It should have the lines `course/`, `.venv/`, `*/data/` and
   `literature/papers/`. Add any that are missing.
6. **Explain the class.** Read `course/classes/class-NN/README.md` and tell the
   student, briefly and in plain words: what today's hands-on is for, what the
   take-home asks, and where the work goes, which is the class folder (or
   `literature/` for classes 2 and 3). Where the README asks for something and names
   no place for it, say it goes in the class folder; do not invent a path outside it.
   Mention that the slides are at `course/classes/class-NN/slides.pdf`. If the class
   has a folder, say whether `.venv/` exists yet, and that nothing is installed until
   the work needs it. Run nothing and install nothing at this step.
7. **Commit.** If anything was added, show the student what will be committed and
   commit it with the message `class NN: set up` on their go-ahead. If they decline,
   leave the changes uncommitted and say so. If nothing was added, say there is
   nothing to commit.

Create no folders beyond those above, and change nothing else in the student's
repository. Never edit anything in `course/`.

## Working on a class

From class 4 on, a class's work always runs in the same order: **a plan agreed with
the student, then the analysis, then a rendered report**, each step committed.

### Pick up where it left off

Before doing anything in a class folder, read its `PLAN.md`, the report's source and
`git log -- <folder>`, and tell the student where the work stands: what the plan says,
what has been done, what is left. If the folder or its `PLAN.md` does not exist, the
class has not been set up: do "Starting a class" first. Never overwrite a plan or a report that has been
filled in.

### The plan

Follow [`skill/plan.md`](skill/plan.md): draft `PLAN.md` with the student, get their
agreement, and commit it. Nothing runs before it is agreed. If the plan changes later,
add a dated amendment; never rewrite it.

### The analysis and its report

Follow [`skill/report.md`](skill/report.md): by default, write the analysis in
`report.py`, with every choice in its parameters cell, and render it to `REPORT.md`.
Show the student the rendered report, and walk them to the parameters and the results
when they ask what was done.

**`report.py` is the default.** Use it unless one of these applies:

- **Nothing is computed.** A class whose work is writing, reading or reviewing, with no
  numbers, tables or figures produced from data, may have a `REPORT.md` written
  directly, with the same five sections. Delete the unused `report.py`.
- **The student chooses another way,** such as a Jupyter notebook, R Markdown or
  Quarto, or scripts with a report written from their results. Use what they choose;
  do not switch away from `report.py` on your own.

Whichever way, the same guarantees hold, and `skill/report.md` says how to keep them:
`REPORT.md` has the five sections; every number, table and figure in it comes from code
in the folder that a stated command reruns; the choices that change results sit
together, each with its reason; and rerunning gives the same report. Record the choice
in `PLAN.md` (under Inputs) when it is not `report.py`.

**Run all Python with the repository's own environment,** `.venv/` at the top of the
repository, from the repository root: renders, scripts and quick checks alike.
`skill/report.md`, under "The environment", says how to build it when it is missing.

### The folder

The top of a class folder holds the plan, the report and the report's source, and
nothing else:

| File | What it is |
|---|---|
| `PLAN.md` | What the work will do and decide, agreed before it starts |
| `report.py` | By default, the analysis in Jupyter percent format, with its prose. Another way of making the report puts its source here instead (`report.ipynb`, `report.Rmd`); a report written directly has none |
| `REPORT.md` | The report. Rendered from its source and never edited by hand, unless it is written directly |

Everything else goes in a subfolder, by who writes it. The table says `report.py`; read
it as the report's source when the student uses another.

| Folder | Committed | Holds |
|---|---|---|
| `inputs/` | yes | What a person wrote or decided and `report.py` reads or the report rests on: a review of search results, a curated gene list, a card or record the course gave the student to fill in. A render cannot recreate it. |
| `outputs/` | yes | What `report.py` writes, including the files the next class reads and the report's figures in `outputs/figures/`. Delete it and a render brings it back. |
| `data/` | no | Downloads, fetched by `report.py` when missing. |
| `src/` | yes | Optional: functions `report.py` imports, when keeping them in `report.py` would bury the analysis. Every result-changing choice is passed in from the parameters cell. Rendered as an appendix to `REPORT.md`. |
| `scripts/` | yes | Only for jobs too long to run in a render; `report.py` reads their saved results. |

When unsure where a file goes: could a render recreate it? `outputs/`. Did a person
decide it? `inputs/`. Create a subfolder when something first needs it, not before.

What outlives the class goes in the shared folders `skill/classes.md` names
(`literature/`, `paper/`, `system/`), and the class's report says what was put there.

### Commits

Commit at each of these points, without waiting to be asked, and tell the student what
the commit holds:

| When | What goes in the commit | Message |
|---|---|---|
| The student agrees the plan | `PLAN.md` | `class 05: plan` |
| A render changes the results | `report.py`, `REPORT.md`, `outputs/`, and `inputs/` if it changed | `class 05: <what changed, and why>` |
| The plan changes | The amendment in `PLAN.md` together with the `report.py`, `REPORT.md` and `outputs/` it led to: one commit, so the change and its consequence stay together | `class 05: <the change>; plan amended` |
| The work is finished | Anything not yet committed, after the checklist below | `class 05: finished` |

- **Stage files by name: this class's folder, and what this class's work wrote outside
  it.** That is anything it put in the shared folders (`literature/`, `paper/`,
  `system/`, `shared/`), a skill or other file the class asks for under `.claude/`, and
  `requirements.txt` when the work changed it. They go in the same commit as the class
  folder's files, so the report and the lasting thing it describes stay together.
  Stage nothing the class's work did not write. Never `git add -A` or `git add .`.
- **Never commit `data/`**, and never commit the report's source without a `REPORT.md`
  freshly made from it: the two must always agree in the history.
- Do not commit a render that failed, or one whose report you have not looked at.
- If nothing is left to commit when the work is finished, say so; make no empty commit.
- **Push only when the student asks.**
- After committing, show the student `git show --stat HEAD`, so they can read what was
  committed.

### Before you finish

- `PLAN.md` matches what was done, or has an amendment saying how it differs.
- `REPORT.md` has its five sections in order, and the choices that change results sit
  together with their reasons (in `report.py`, its parameters cell).
- `REPORT.md` is freshly made from its source, and making it again leaves it unchanged.
  A report written directly has no numbers produced from data.
- The report's Outputs section lists what the next class needs.
- The top of the folder holds only `PLAN.md`, `REPORT.md` and the report's source.
- Everything is committed, including what the work wrote in the shared folders.

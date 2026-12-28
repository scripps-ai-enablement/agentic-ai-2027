# Writing PLAN.md

The plan is written before anything runs, and agreed with the student. It is short:
one page. Its job is to say what this class's work will answer and decide, so that what
actually happens can be held against it.

## Drafting it

Setting up the class put a `PLAN.md` in the class folder, copied from
[`PLAN-template.md`](PLAN-template.md). Draft it from what the student has
said, what the class asks for, and what earlier classes handed on. Read the earlier
class folders' `REPORT.md` files, especially their Outputs sections and any decisions
they recorded, rather than asking the student to repeat them.

| Section | What goes in it |
|---|---|
| The question | What this work has to answer or produce, in a sentence or two |
| Inputs | Data, with accessions; files from earlier class folders, as relative links; anything from the literature the work depends on |
| Steps | Numbered, each a sentence. Not code |
| Decisions to make | The choices this work will have to make, and what each will be decided on |
| Done when | What exists, or what is known, when the work is finished |
| Amendments | Empty at first |

Put the date it was written under the title. If the report will be made some other way
than the default `report.py` (written directly, or with another tool the student
chooses), say so under Inputs.

## Getting agreement

Show the student the draft and ask whether it is what they want to do. Change it until
they say yes. Do not start the analysis before they do. Then commit it (see Commits in
[`setup-class.md`](../setup-class.md)).

If the student wants to skip the plan, explain that it takes a few minutes and is the
record of what they set out to do, then write it with them anyway. Keep it brief rather
than skip it.

## When the plan changes

Once work has started, do not rewrite the plan. If a step changes, a decision goes a
different way, or something new has to be done, add a dated entry under
`## Amendments`:

```markdown
- **2 December 2026.** Searched "idiopathic pulmonary fibrosis" first; that phrase misses
  GSE47460, so the search now names the disease three ways. The shortlist gained one
  dataset.
```

Each amendment says what changed, why, and what it changed in the results. Commit it
together with the re-rendered report it led to, so the history shows the change and its
consequence in one place.

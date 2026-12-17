# Class 2 — Prompt engineering: getting to know the model, and steering it

*Thu 7 Jan · Literature review*

**Start here:** open your course repository in Claude's Code tab and type `set up class 2`. In this folder: `slides.pdf`. Setting up this class adds `literature/prompts.md` to your repository, for you to fill in.

## Hands-on

**Goal.** Engineer a prompt that produces the overview of your disease that you
actually want, and learn what each part of a prompt does along the way.

**Before you start.** Claude Desktop open in your course project, so every run sees
the same `CLAUDE.md`. Keep `literature/prompts.md` open to log as you go.

**Steps.**

1. **Turn off connectors and web search, then write the specification (4 minutes).**
   Turn off every connector and web search as shown in the lecture, and check in one
   new chat that no tool call appears. Then, before prompting, write down in
   `literature/prompts.md` what a useful overview of your disease would look like to
   you. The sections are fixed (see the slide). Decide the rest: how deep each section
   goes, who it is written for, what each entry must include (a source? a date? a
   number?), how it should show what it is unsure of, and the format.

2. **Baseline (5 minutes).** In a new chat, run the bare prompt on Haiku, then Sonnet,
   then Opus:

   ```text
   Give me an overview of [disease].
   ```

   Note where each falls short of your specification, and how the three models
   differ: length, depth, specificity, hedging, speed.

3. **Engineer one section (14 minutes).** Choose one section of the overview, the one
   that matters most to you or that the baseline did worst. Work on a prompt for that
   section alone, on one model, changing one element at a time from the list on the
   slide. After each change, log it in two lines:

   ```text
   Changed: added that I am a first-year student with a biochemistry background.
   Saw: it stopped defining fibrosis and named the pathways instead.
   ```

   If a difference is small, run the same prompt again before deciding it was the
   change and not the sample.

4. **The full overview (6 minutes).** Carry what worked into a prompt for the whole
   overview, and run it on Haiku, Sonnet and Opus. Is the gap between the models
   smaller than it was at the baseline? Save the output you would keep in
   `literature/overview.md`, and the final prompt in `literature/prompts.md`.

5. **Swap (3 minutes).** Give your final prompt to a teammate. They run it and read the
   output against your specification. Does it do what you meant when someone else runs
   it? Then lay the team's overviews side by side: different prompts, same disease.

**Floor.** A specification, the baseline on three models, and at least three logged
changes to one section.

**Stretch.** Ask the model to critique your final prompt and rewrite it, run its
version, and compare it with your own.

**If it stalls.** If the model picker or the search setting will not cooperate, ask a
TA; do the steps on whichever model you have. If a section will not improve, switch to
another; the log of what did not work is as useful as the log of what did.

**Working with others.** The swap in step 5 needs your team. Teammates on the same
disease can split the sections in step 3 and compare which elements helped which
section.

**What you hold at the end.** `literature/prompts.md` with the specification, the log
and the final prompt; `literature/overview.md` with the overview.

## Before next class

Not graded; class 3 opens by sharing how it went.

**The task.**

1. **Adapt your prompt for deep research.** Keep the sections and your specification.
   Add what a system that searches and reads for several minutes needs: which sources
   to prefer (recent reviews, trial registries, primary papers), a link and a date for
   every claim, to flag where sources disagree, to say what it looked for and could
   not find, and the scope it should stay within. Save the brief in
   `literature/prompts.md`.
2. **Run it,** with deep research, web search and connectors on. Open two or three of
   its tool calls and note what it searched for.
3. **Compare the two overviews section by section,** in `literature/overview.md`: what
   deep research added, what it contradicted, and where the one-shot overview looks
   invented. Mark five claims to check, from the places where the two disagree. Check
   nothing yet; that is class 3.
4. **Choose five to ten key papers** from the two overviews and get them as PDFs, open
   access where you can. Class 3 gives them to the agent as context. Keep the PDFs out
   of git.
5. **Watch** [3Blue1Brown, *But what is a GPT?*](https://www.youtube.com/watch?v=yMQPQuz5WpA)
   (27 minutes).
6. **Write two sentences** at the end of `literature/prompts.md`: the prompt change
   that mattered most in class, and why you think it did.

**Time.** About 60 minutes, plus the deep-research run, which works on its own.

**Come ready to share.** What deep research added that the one-shot overview could
not, and the five claims you marked.

**If you stopped early in the hands-on.** Use the best prompt you reached as the
starting point for step 1; the rest of the task is the same.



# Class 2 — Prompt engineering: getting to know the model, and steering it

*Thu 7 Jan · Literature review*

**Start here:** open your course repository in Claude's Code tab and type `set up class 2`. This class's work goes in `literature/`. In this folder: `slides.pdf`. Setting up this class adds `literature/prompts.md` to your repository, for you to fill in.

## Hands-on

**Goal.** Engineer a prompt that produces the overview of your disease that you
actually want, and learn what each part of a prompt does along the way.

**Where you work.** All of today's hands-on is in Claude Code: the Code tab of Claude
Desktop, opened on your course repository. Every run there sees the same `CLAUDE.md`,
and the files you write are already in the repository.

**Before you start.** The Code tab open on your course repository, and
`literature/prompts.md` open in an editor: you keep the log yourself, by hand. Start a
new session for every run, so that no earlier answer is in front of the model.

**Steps.**

1. **Take the tools away, then write the specification (4 minutes).** Paste this
   request, and read what it proposes before you approve it:

   ```text
   Add a rule to .claude/settings.local.json that denies the WebSearch and WebFetch
   tools. Change nothing else.
   ```

   Turn off your connectors for the session as shown in the lecture. Start a new
   session, ask it "Which tools can you use to search the web?", and check that it has
   none and that no tool call appears. Then, before prompting, write down in
   `literature/prompts.md` what a useful overview of your disease would look like to
   you. The sections are fixed (see the slide). Decide the rest: how deep each section
   goes, who it is written for, what each entry must include (a source? a date? a
   number?), how it should show what it is unsure of, and the format.

2. **Baseline (5 minutes).** Run the bare prompt on Haiku, then Sonnet, then Opus,
   each in a new session, choosing the model in the session's model picker:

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
   `literature/overview.md`, and the final prompt in `literature/prompts.md`. Save the
   overview only now, at the end: Claude Code can read the files in your repository,
   and an overview saved earlier could find its way into a later run.

5. **Swap (3 minutes).** Give your final prompt to a teammate. They run it and read the
   output against your specification. Does it do what you meant when someone else runs
   it? Then lay the team's overviews side by side: different prompts, same disease.

**Floor.** A specification, the baseline on three models, and at least three logged
changes to one section.

**Stretch.** Ask the model to critique your final prompt and rewrite it, run its
version, and compare it with your own.

**If it stalls.** If the model picker or the rule will not cooperate, ask a TA; do the
steps on whichever model you have, and add "Answer from what you already know; do not
search." to each prompt. If an answer ends by offering to search the literature, the
offer will fail: that is the rule working. If a section will not improve, switch to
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
2. **Run it,** in Claude's chat, not the Code tab: deep research is a chat feature.
   Web search and connectors are on there by default. Open two or three of
   its tool calls and note what it searched for.
3. **Compare the two overviews section by section,** in `literature/overview.md`: what
   deep research added, what it contradicted, and where the one-shot overview looks
   invented. Mark five claims to check, from the places where the two disagree. Check
   nothing yet; that is class 3.
4. **Start your collection of papers.** Class 3 has an agent work from a collection
   of papers you assemble, thirty to fifty of them, so it starts now.
   - **Your key papers.** Choose five to ten from the two overviews and get them as
     PDFs through the library, including the ones that are not open access: these are
     the papers an agent cannot reach on its own. Save them in `literature/papers/`.
   - **Open-access papers, fetched by an agent.** First remove the rule you added in
     class, or the agent cannot download anything: delete the `WebSearch` and
     `WebFetch` lines from `.claude/settings.local.json`, or ask Claude Code to, and
     start a new session. Then, in Claude Code, in your course repository, paste the
     prompt below with your disease filled in, and let it work
     while you do the rest. It will stop to ask permission to search, download and
     write files: read what each request is for before you approve it.

     ```text
     Add open-access papers on <my disease> to literature/papers/, to bring the folder
     to between 30 and 50 papers. Use only papers whose full text can be downloaded
     legally, from PubMed Central or Europe PMC. Prefer, in this order: open-access
     papers that literature/overview.md cites; recent reviews; then primary papers on
     the disease's genetics, mechanism, approved treatments and failed trials. Save
     each as a PDF named by first author, year and PMID, and skip any paper already in
     the folder. Then write literature/collection.md, with one line per paper in the
     folder: the citation, the PMID or DOI, the file name, whether it is a review, a
     primary study or a trial report, and whether I added it or you did. Finish by
     telling me how many papers you added and which ones you could not download.
     ```

   - **Check the index.** Every line in `literature/collection.md` should match a file,
     and every paper should be about your disease. Delete any that are not.

   `literature/papers/` is kept out of git: the papers are not yours to publish. Add to
   the collection whenever your project needs a paper it does not hold.
5. **Watch** [3Blue1Brown, *But what is a GPT?*](https://www.youtube.com/watch?v=wjZofJX0v4M)
   (27 minutes).
6. **Write two sentences** at the end of `literature/prompts.md`: the prompt change
   that mattered most in class, and why you think it did.

**Time.** About 60 minutes, plus the deep-research run and the agent's search for
open-access papers, which work on their own.

**Come ready to share.** What deep research added that the one-shot overview could
not, the five claims you marked, and how many papers your collection holds.

**If you stopped early in the hands-on.** Use the best prompt you reached as the
starting point for step 1; the rest of the task is the same.



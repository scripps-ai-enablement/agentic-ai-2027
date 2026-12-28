# Class 1 — AI and you: what it is, how to work with it, and getting set up

*Tue 5 Jan · Literature review*

In this folder: `slides.pdf`, `dinner-demo.zip`.

## Hands-on

**Goal.** Leave with Claude and GitHub working on your own machine, so that the
take-home and every class after it can start from your own repository.

**Before you start.** Your Scripps Enterprise account for Claude, and a GitHub account
(make one at github.com if you do not have one).

**Steps.**

1. Read the two rules on slide 26: use your Enterprise account, and do not send PII
   (personally identifiable information) or PHI (protected health information) to a
   hosted model.
2. Download Claude Desktop from https://claude.com/download and sign in with your
   Enterprise account. Check that the Code tab opens.
3. Sign in at https://github.com.
4. Ask Claude to install the GitHub command-line client for your computer.
5. Make your own private repository from the course template,
   `scripps-ai-enablement/agentic-ai-2027-template` (also on slide 28). Use the
   template rather than forking it: a fork of a public repository is public. Step 6 of
   the setup guide has the request to hand Claude, and step 7 adds the instructors as
   collaborators so they can read your work.
6. Edit the repository's README to add your name and what you hope to get out of the
   course, then commit and push. You can do this by hand, or hand Claude the request
   on slide 27:

   ```text
   Check status and show the diff (what changed). Create a branch for [goal]. Make
   and check the changes, then commit. Push and open a PR. Wait for my approval
   before merging or discarding existing work.
   ```

**Floor.** Claude Desktop signed in with the Code tab working, and GitHub signed in.

**Stretch.** The repository made from the template and the README change pushed through a branch and a pull
request using the request in step 6, with the diff read before approving the merge.

**If it stalls.** Ask a TA. If the account itself is the problem (Enterprise access
not provisioned, GitHub sign-up blocked), stop there, note it, and send it to the
instructors by email or the Research AI Slack; the take-home can be done without a
repository, from the dinner folder in `dinner-demo.zip`.

**Working with others.** Neighbours helping each other through sign-ins is faster than
waiting for a TA.

**What you hold at the end.** Working accounts, and (at the stretch) a course
repository with your first commit in it.

## Before next class

Not graded; class 2 opens by sharing how it went.

**First, today.** Email your top three diseases to the instructors,
bgood@scripps.edu and asu@scripps.edu, by the end of the day (slide 24). Say if you
are set on one. Teams are announced before class 2.

**The task.** Make the dinner system from the demonstration your own.

1. In the Code tab of Claude Desktop, start a session on the `dinner` folder inside
   your course repository: click the project folder control and choose
   `my-agentic-ai-2027/dinner`. The folder came with the repository. If you have no
   repository yet, take `dinner-demo.zip` from the class 1 folder of the course
   materials, unzip it, and open the `dinner` folder it holds instead.
2. Rewrite `CLAUDE.md` for your household: who eats, dietary needs and dislikes, what
   you cook with, how much time and money you have on a weeknight, and what you like.
   Rewrite `pantry.md` with what is actually in your kitchen. Edit the files yourself,
   or tell Claude what to change and read what it proposes.
3. Change `skills/shopping-list/SKILL.md` to fit how you shop: grouped in the order of
   your store, with quantities for your household, within a budget, or anything else
   you want every list to do.
4. Ask the same question at all three layers, each in a new session, and save each
   answer in `dinner/answers.md`:

   ```text
   What should I make for dinner tonight? Include a shopping list.
   ```

   First in a session on a new, empty folder, made anywhere outside your repository.
   Then in a session on `dinner`. Then in a session on `dinner` with "Follow
   skills/shopping-list/SKILL.md." added. Keep the question word for word the same, so
   only the context changes.
5. Commit and push what you changed in `dinner/`, with the request from the hands-on,
   so the instructors can see your kitchen.

**Optional bonus.** List ten or so tasks you do now, or expect to do soon, in research
or outside it. Mark each one inside or outside your own frontier (are you good at it?)
and inside or outside the current AI stack's (would it do it well?), and add slide
20's third question: what do you gain from doing it yourself? Keep it wherever you
like, and bring it to class 2.

**Time.** About 30 minutes, plus 15 for the bonus.

**Come ready to share.** Three notes: which line of your `CLAUDE.md` changed the
answer most; what it got wrong, or assumed, about you; your change to the skill, and
what it did. And the bonus, if you made one.

**If you stopped early in the hands-on.** The task needs only Claude Desktop's Code
tab and the `dinner` folder from `dinner-demo.zip`; the repository, and step 5, can
wait for class 2.



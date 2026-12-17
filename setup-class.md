# Setting up a class

*For the student's agent. The `setup-class` skill in a student's course repository
fetches these materials into `course/` and then follows this file. The student's
repository is the working directory; `course/` inside it is a read-only copy of the
released materials.*

Do these in order for class N, the number the student gave.

1. **Check the class is out.** The file `course/RELEASED` holds the number of the
   latest class released. If N is higher, tell the student that class N is not
   released yet and which class is the latest, and stop.
2. **Find what the class gives the student to fill in.** Look in
   `course/classes/class-01/scaffold/` up to `course/classes/class-NN/scaffold/` (most
   classes have no such folder). Each file there belongs in the student's repository
   at the same path it has under `scaffold/`: `scaffold/data/README.md` goes to
   `data/README.md`. Earlier classes are included so that a student who missed one
   catches up.
3. **Copy the ones the student does not have.** For each such file that does not
   exist yet in the student's repository, tell the student in one line what it is,
   then copy it with `cp`, making its folder first if needed. The student will be
   asked to approve the command; that is intended. Copy the file, never retype it.
   - A file that already exists is the student's: leave it alone and say nothing
     about it, whether or not they have changed it.
   - A file that would change how the agent behaves (anything under `.claude/`,
     `.mcp.json`, `CLAUDE.md`, `AGENTS.md`) is the student's decision. Say what it is
     and what it would do, and copy it only if they say yes.
4. **Explain the class.** Read `course/classes/class-NN/README.md` and tell the
   student, briefly and in plain words: what today's hands-on is for, what the
   take-home asks, and the paths in their repository where what they make goes. Use
   the paths the README names. If it names none for something it asks them to make,
   say that the README does not say where it goes, and do not invent a path. Mention
   that the slides are at `course/classes/class-NN/slides.pdf`.
5. **Commit.** If step 3 added anything, show the student what will be committed and
   commit it with the message `Set up class N` on their go-ahead. If they decline,
   leave the changes uncommitted and say so. If nothing was added, say there is
   nothing to commit.

Create no folders beyond those step 3 needs, and change nothing else in the student's
repository. Never edit anything in `course/`.

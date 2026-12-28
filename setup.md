# Setting up Claude to work with GitHub

By the end of this guide you will have your course repository: a private copy of the
course template in your own GitHub account, shared with the instructors, which Claude
can download to your computer, change, and send changes back to GitHub, all from a
request you type in plain language. Every piece of work in this course lives in that
repository, so this is the setup that everything else stands on. It takes about 45 minutes, most of it waiting for installers, and it
needs no programming.

Most of the setup is done by Claude rather than by you. You do three things that an
agent cannot do for itself: you install Claude and sign in, you answer the prompts
your computer puts up when software is installed, and you sign in to GitHub so that
Claude can reach your repositories. Claude does the rest, asking your permission
before each command it runs. That division (the agent does the work, you grant the
access and read what it asks to do) is the pattern we use for the rest of the term,
and setting up your own machine is the first time you practise it.

## What you need before you start

- **A computer running macOS 13 or later, Windows 10 (version 1809 or later) or
  Windows 11, or Linux.** On Linux the Claude desktop app is a beta for Ubuntu and
  Debian; on any other distribution you will use Claude in the terminal instead.
- **Your Scripps Claude account.** Every student has one through the institutional
  license. If you cannot sign in, or Claude says your account does not include
  Claude Code, contact the Scripps IT Help Desk at helpdesk@scripps.edu.
- **A GitHub account.** If you do not have one, create it at
  <https://github.com/signup>. A personal account is fine. GitHub will ask you to turn
  on two-factor authentication; do it now rather than in the middle of a class.

## 1. Install Claude and sign in

Download the desktop app from <https://claude.com/download> (on Ubuntu or Debian,
follow <https://code.claude.com/docs/en/desktop-linux>), install it, open it, and sign
in with your Scripps account. Then click the **Code** tab at the top of the window.
Code is the mode in which Claude can read and change files and run commands on your
computer, and it is the one this course mostly works in.

**If you are on another Linux distribution, or prefer a terminal,** install Claude in
the terminal instead. Open a terminal (see [the appendix](#open-a-terminal) if you
have not used one) and run, on macOS or Linux,

```bash
curl -fsSL https://claude.ai/install.sh | bash
```

or, on Windows in PowerShell,

```powershell
irm https://claude.ai/install.ps1 | iex
```

The installer shows no progress while it downloads. When it finishes, open a new
terminal and run `claude --version`; if that prints a version number, you are ready
for the next step, where you will start it with `claude` and sign in through the
browser.

## 2. Make a folder for your course work and open it in Claude

Claude works inside a folder you choose, and it can only see and change what is in
that folder, so give the course a folder of its own. Using Finder, File Explorer or
your file manager, make a folder called `agentic-ai` in your home folder: the one named
after you, which holds Documents and Downloads (in Finder, **Go > Home**; in File
Explorer, `C:\Users\` and then your username). Put it beside Documents rather than
inside it. Documents is often copied to iCloud or OneDrive as you work, and that
copying interferes with the thousands of small files Git and Python keep.

In the desktop app's Code tab, click the project folder control (next to the
environment selector), choose the `agentic-ai` folder, and start a session. Leave the
permission mode on **Manual**, the setting in which Claude asks before it changes a
file or runs a command, so that you see every command during setup.

In the terminal, move into the folder and start Claude there:

- **macOS or Linux:** `cd ~/agentic-ai` and then `claude`
- **Windows:** `cd $HOME\agentic-ai` and then `claude`

## 3. Ask Claude to set up Git and GitHub

Paste this request into Claude:

> Set up this computer so that you can work with my GitHub repositories. Go one step
> at a time, and before each step tell me what it is for.
>
> 1. Find out which operating system this is, and whether Git and the GitHub CLI
>    (gh) are installed.
> 2. Install whichever is missing, using the official installation method for this
>    system and preferring one that does not need administrator rights. If a step
>    needs my password, or puts up a window for me to approve, tell me exactly what
>    to run or click and wait until I say it is done.
> 3. Once gh is installed, give me the exact command to sign in to GitHub using HTTPS
>    and a web browser, and wait while I run it myself in a terminal. Then check that
>    I am signed in, and make sure Git uses gh for my GitHub credentials.
> 4. Set my Git name and email for all repositories. Use my GitHub no-reply email
>    address, which you can work out from my GitHub account through gh, rather than
>    my real email.
> 5. Finish by telling me what you installed and what you changed.

Then work through it with Claude. The next section says what it should ask you to do,
so you can check each request against it.

## 4. What Claude should ask, and what you do

Claude will ask permission before each command, showing you the command itself.
Approve the ones that match the list for your system below. If it asks for something
that is not on the list, ask it what the command is for before approving; that is not
obstruction, it is reading what an agent proposes to do with your machine, which is
the habit this course is built on. It is easier to form on a dozen harmless commands
than on a hundred consequential ones.

**On every system,** expect it to check what is there with commands such as
`git --version` and `gh --version`, and at the end to run `gh auth status`,
`gh auth setup-git`, `gh api user` (which reads your GitHub user ID and username, to
build your no-reply address), and two `git config --global` commands that set your
name and email.

**On macOS,** checking for Git (or Claude running `xcode-select --install`) may open a
window asking to install the command line developer tools. Click **Install** and tell Claude when it has finished. For the
GitHub CLI, Claude may use Homebrew if you already have it, or download GitHub's
installer and open it for you to click through.

**On Windows,** expect `winget install --id Git.Git -e --source winget` and
`winget install --id GitHub.cli -e`. Windows may ask whether to allow the installer to
make changes to your device; click **Yes**. A program installed while Claude is
running is sometimes invisible to it until the app restarts, so Claude may ask you to
quit and reopen the desktop app. Your conversation is kept in the sidebar, so reopen
it and tell Claude to carry on.

**On Linux,** installing software needs your computer password, which Claude cannot
type for you. It will give you commands that begin with `sudo` to paste into a
terminal of your own (`sudo apt install git` and GitHub's own package repository for
gh on Ubuntu or Debian, or the `dnf` equivalents on Fedora). Run them, enter your
password when asked, and tell Claude when they have finished.

**Refuse,** and ask Claude why, if it asks you to paste a password or a token into the
conversation, to turn off a security setting, or to install something from an address
that is not GitHub, Git, Homebrew or your operating system's own software source.

## 5. Sign in to GitHub when Claude asks

When Claude gives you the sign-in command, which will be `gh auth login` or a version
of it with the answers filled in, open a terminal and run it there (on Windows, open a
new PowerShell window so that it can find `gh`). If it asks questions, answer them with
the arrow keys and Return:

- where you use GitHub: **GitHub.com**
- preferred protocol for Git: **HTTPS**
- authenticate Git with your GitHub credentials: **Yes**
- how to authenticate: **Login with a web browser**

It prints a one-time code and opens GitHub in your browser. Enter the code, approve the
request, return to the terminal (which should say you are logged in), and tell Claude
you are done.

This is the step where you grant Claude access to your GitHub account, which is why you
do it rather than Claude. The sign-in leaves a token in your operating system's secure
credential store (the macOS Keychain, the Windows Credential Manager, or the Linux
keyring), from which Git, gh and Claude can all use it without it ever appearing in the
conversation. You can withdraw it at any time from GitHub's settings, under
**Applications**, or with `gh auth logout`.

## 6. Make your course repository from the template

Your work for the course lives in one repository of your own. It starts as a copy of
a template repository the course provides, it sits in your GitHub account, and it is
private, so that only you and the instructors can see it. A template is meant to be
copied rather than forked: your copy starts with the template's files but none of its
history, and it belongs to you rather than to the course. Paste this request into
Claude:

> Using the GitHub CLI, create a private repository in my GitHub account called
> my-agentic-ai-2027 from the template
> scripps-ai-enablement/agentic-ai-2027-template, and clone it into this folder.
> Then, inside the cloned repository, add a file called SETUP-CHECK.md that says my
> Claude and GitHub setup works, with today's date. Commit it with a clear message,
> push it to GitHub, and give me the web address of the commit.

Expect it to ask for something like
`gh repo create my-agentic-ai-2027 --template scripps-ai-enablement/agentic-ai-2027-template --private --clone`, then
`git add`, `git commit` and `git push`. When it finishes, open the address it gives
you. You should see your commit, with your GitHub username on it, in a private
repository under your own account. That is the whole loop this guide set out to build:
a repository copied into your account, downloaded, changed, and pushed back, with
Claude doing the work and you approving it.

**From now on, open the repository itself in Claude.** Your repository is the folder
`my-agentic-ai-2027` inside `agentic-ai`. In the desktop app's Code tab, click the
project folder control, choose `my-agentic-ai-2027`, and start a new session (in the
terminal, `cd my-agentic-ai-2027` and then `claude`). Claude asks whether you trust the
folder; say yes. It is your own repository, and trusting it is what lets Claude use
the instructions and the `setup-class` skill the template put there. Every class
starts from this folder, not from `agentic-ai`.

## 7. Give the teaching team access

A private repository is visible to nobody but you until you add people to it, and the
instructors and teaching assistants need to see yours to read your work and answer
your questions during the term. The instructors' GitHub usernames are `goodb` (Ben
Good) and `andrewsu` (Andrew Su); the teaching assistants' are `shelby678`,
`quental96`, `samfield1` and `HaotianFrankZhang`. Paste this request into Claude:

> Add goodb, andrewsu, shelby678, quental96, samfield1 and HaotianFrankZhang as
> collaborators on my repository my-agentic-ai-2027, then show me the pending
> invitations.

Expect one `gh api --method PUT` command for each person, ending in
`collaborators/` and their username, and then `gh api` on the repository's
`invitations`. Each of them receives an invitation to accept, and until they do,
they are listed as pending on the repository's **Settings** page under
**Collaborators**. On a repository in a personal account, collaborators can read and
push to it but cannot change its settings, make it public, or delete it; GitHub
offers no read-only option there. The repository remains yours, and you can remove a
collaborator from the same page.

## When something goes wrong

Start by telling Claude. Paste the error into the same conversation, say what you did
just before it, and ask what it means and what to try; most setup failures are the
kind an agent is good at diagnosing, because the error message usually names the
problem. A few come up often enough to name here.

**Claude cannot find a program it just installed.** Quit and reopen the desktop app
(or open a new terminal and start `claude` again), then tell Claude to carry on.

**A push asks for a username and password.** GitHub no longer accepts account
passwords for Git. Cancel it, and ask Claude to run `gh auth setup-git` and push again.

**A push fails with "Permission denied (publickey)".** The repository was cloned with
an SSH address, which needs a different kind of key than the one set up here. Ask
Claude to switch the repository's remote to its HTTPS address and push again.

**A push is declined because it "would publish a private email address".** Git is
using your real email. Ask Claude to set your Git email to your GitHub no-reply
address, reset the author of the last commit, and push again.

**Claude will not let you sign in, or says your plan does not include Claude Code.**
Contact the Scripps IT Help Desk at helpdesk@scripps.edu.

**Claude itself will not install or start.** There is no agent to help yet, so see
<https://code.claude.com/docs/en/troubleshoot-install>, and if that does not resolve
it, bring the error to the first class. If Claude is running but the setup in step 3
stalls, you can do the same setup by hand with the appendix below.

## Appendix: setting up Git and GitHub by hand

This does by hand what the request in step 3 asks Claude to do. Use it when the agent
route stalls, or if you would rather see each piece yourself.

### Open a terminal

A terminal is a window where you type commands instead of clicking.

- **macOS:** press ⌘ Space, type `Terminal`, press Return.
- **Windows:** open the Start menu, type `PowerShell`, and open **Windows PowerShell**
  (or **Terminal**). Do not choose "Run as administrator".
- **Linux:** press Ctrl Alt T, or open **Terminal** from your applications.

To run a command, paste it and press Return. Paste with ⌘ V on macOS, Ctrl V or a
right-click in Windows PowerShell, and Ctrl Shift V on Linux. After installing
anything, close the terminal and open a new one before using it.

### Install Git

- **macOS:** run `git --version`. If a window asks to install the command line
  developer tools, click **Install**, wait, and run `git --version` again.
- **Windows:** run `winget install --id Git.Git -e --source winget`. If `winget` is
  not recognized, download the installer from <https://git-scm.com/downloads/win> and
  accept every default.
- **Linux:** on Ubuntu or Debian run `sudo apt update && sudo apt install -y git`; on
  Fedora run `sudo dnf install -y git`.

### Install the GitHub CLI

- **macOS:** download and open the macOS installer from <https://cli.github.com>, or
  run `brew install gh` if you use Homebrew.
- **Windows:** run `winget install --id GitHub.cli -e`, or download the Windows
  installer from <https://cli.github.com>.
- **Linux:** use GitHub's own package repository rather than the `gh` your
  distribution ships, because older distribution packages no longer work with GitHub.
  On Ubuntu or Debian run this as one command:

  ```bash
  (type -p wget >/dev/null || (sudo apt update && sudo apt install wget -y)) \
  	&& sudo mkdir -p -m 755 /etc/apt/keyrings \
  	&& out=$(mktemp) && wget -nv -O$out https://cli.github.com/packages/githubcli-archive-keyring.gpg \
  	&& cat $out | sudo tee /etc/apt/keyrings/githubcli-archive-keyring.gpg > /dev/null \
  	&& sudo chmod go+r /etc/apt/keyrings/githubcli-archive-keyring.gpg \
  	&& sudo mkdir -p -m 755 /etc/apt/sources.list.d \
  	&& echo "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/githubcli-archive-keyring.gpg] https://cli.github.com/packages stable main" | sudo tee /etc/apt/sources.list.d/github-cli.list > /dev/null \
  	&& sudo apt update \
  	&& sudo apt install gh -y
  ```

  On Fedora run

  ```bash
  sudo dnf install dnf5-plugins && sudo dnf config-manager addrepo --from-repofile=https://cli.github.com/packages/rpm/gh-cli.repo && sudo dnf install gh
  ```

  Other distributions are covered in GitHub's
  [Linux install guide](https://github.com/cli/cli/blob/trunk/docs/install_linux.md).

Check it with `gh --version`.

### Sign in to GitHub

Run `gh auth login`, answer as in [step 5](#5-sign-in-to-github-when-claude-asks), and
confirm with `gh auth status`.

### Tell Git who you are

Go to <https://github.com/settings/emails>, tick **Keep my email addresses private**,
and copy the no-reply address shown there, which looks like
`12345678+yourusername@users.noreply.github.com`. Then run these two commands with your
own name and that address:

```bash
git config --global user.name "Your Name"
```

```bash
git config --global user.email "12345678+yourusername@users.noreply.github.com"
```

Then go back to [step 6](#6-make-your-course-repository-from-the-template)
and have Claude make your course repository.

# 📋 Git Kitchen Cheat Sheet

> *Stick this to your workstation. These are the commands you'll need to survive service.*

---

## 🍴 Essential Git Commands

### `git clone`
Download a remote repository to your local machine.
```bash
git clone https://github.com/<username>/<repo>.git
```

---

### `git branch`
List, create, or delete branches.
```bash
# List all local branches
git branch

# Create a new branch
git branch recipe/my-new-dish

# Delete a branch (after it's merged)
git branch -d recipe/my-new-dish
```

---

### `git checkout`
Switch to a different branch (or restore files).
```bash
# Switch to an existing branch
git checkout main

# Create a new branch AND switch to it in one step
git checkout -b recipe/my-new-dish
```

---

### `git add`
Stage changes so they are included in your next commit.
```bash
# Stage a specific file
git add recipes/my-new-dish.md

# Stage all changed files in the current directory
git add .
```

---

### `git commit`
Save your staged changes to the local repository history.
```bash
git commit -m "feat: add my new dish recipe"
```
> 💡 **Tip:** Write commit messages in the imperative mood: *"add recipe"* not *"added recipe"*.

---

### `git push`
Upload your local branch to the remote repository.
```bash
# Push a branch for the first time
git push origin recipe/my-new-dish

# Push after a rebase (rewrites history — use with care)
git push origin recipe/my-new-dish --force-with-lease
```

---

### `git fetch`
Download the latest changes from the remote without applying them to your working branch.
```bash
# Fetch from the default remote (origin)
git fetch origin

# Fetch from the upstream remote (original repo you forked from)
git fetch upstream
```
> 💡 **Tip:** Always `fetch` before you start working to see if anything has changed.

---

### `git pull`
Fetch **and integrate** (merge by default) the latest changes into your current branch in one step.
```bash
# Pull from origin
git pull origin main

# Pull and rebase instead of merge (cleaner history)
git pull --rebase origin main
```
> 💡 **Tip:** Prefer `git fetch` + `git rebase` over `git pull` to keep commit history tidy.

---

## 🔧 Handy Extras

| Command | What it does |
|---------|-------------|
| `git status` | Show the state of your working directory and staging area |
| `git log --oneline` | Show a compact commit history |
| `git diff` | Show unstaged changes |
| `git stash` | Temporarily shelve uncommitted changes |
| `git rebase main` | Replay your commits on top of the latest `main` |
| `git remote -v` | List configured remote repositories |

---

## 🚨 Merge Conflict Quick Fix

1. Open the conflicted file and look for `<<<<<<<`, `=======`, `>>>>>>>` markers.
2. Edit the file to keep the correct content (remove the markers).
3. Stage the resolved file: `git add <filename>`
4. Continue the rebase: `git rebase --continue`

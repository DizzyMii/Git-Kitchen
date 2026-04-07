# Git Kitchen: The Overcooked Codebase

> *A multiplayer role-playing game for learning Git collaboration, Pull Request hygiene, and surviving the chaos of a shared codebase.*

---

## The Premise

Welcome to the **Git Kitchen** — the most chaotic restaurant in the open-source world. Every developer on the team is a cook, and everyone is editing the same menu at the same time. Orders are coming in, recipes are half-written, and merge conflicts are piling up faster than dirty dishes.

Your mission? Learn to collaborate like a professional kitchen crew: communicate clearly, stage your changes carefully, and never push to `main` without a review.

---

## Things You'll Learn

By playing through Git Kitchen, you'll build real, hands-on experience with the Git collaboration workflow used in professional software teams:

| Skill | Where You Practice It |
|-------|-----------------------|
| 🍴 **Cloning a repository** | Round 1 — Prep Station |
| 🌿 **Creating & switching branches** | Round 1 — Prep Station |
| ✍️ **Writing descriptive commit messages** | Round 2 — On the Pass |
| 📦 **Staging & committing changes** | Round 2 — On the Pass |
| 🚀 **Pushing branches to a remote** | Round 2 — On the Pass |
| 🔍 **Opening & reviewing Pull Requests** | Round 2 — On the Pass |
| 🔄 **Fetching & pulling upstream changes** | Round 3 — Mise en Place |
| 🧹 **Rebasing to keep a clean history** | Round 3 — Mise en Place |
| ⚔️ **Resolving merge conflicts** | Round 4 — Fire! |
| 🤝 **Collaborating with a shared codebase** | All rounds |

---

## Roles

### Head Chef (Maintainer)
The Head Chef owns the repository and is responsible for keeping the kitchen running smoothly. Their responsibilities include:
- Protecting the `main` branch (no direct pushes!)
- Reviewing and merging Pull Requests
- Resolving escalated merge conflicts
- Enforcing the Health Inspector Checklist (see PR template)

### Line Cooks (Contributors)
Line Cooks are the contributors. Each cook works on their own branch and submits Pull Requests to add recipes to the menu. Their responsibilities include:
- Creating a new branch for every recipe
- Writing clear, descriptive commit messages
- Submitting one recipe per Pull Request
- Reviewing a fellow cook's PR before your own gets merged

---

## Repository Structure

```
git-hygiene/
├── README.md                        ← You are here (the rulebook)
├── menu.md                          ← The shared menu (main dish)
├── cheat-sheet.md                   ← Quick Git command reference
├── recipes/                         ← Where your recipe files live
│   └── .gitkeep
└── .github/
    └── PULL_REQUEST_TEMPLATE.md     ← Health Inspector Checklist
```

---

## Gameplay: 4 Rounds

---

### Round 1 — Prep Station (Clone & Branch)

*Get your workstation ready before service begins.*

**Goal:** Set up your local development environment.

**Steps:**
1. **Clone** this repository to your local machine:
   ```bash
   git clone https://github.com/<head-chef-username>/git-hygiene.git
   cd git-hygiene
   ```
2. Confirm your remote is set up correctly:
   ```bash
   git remote -v
   ```
3. Create a new branch named after your recipe (use lowercase and hyphens):
   ```bash
   git checkout -b recipe/your-recipe-name
   ```

**Round 1 Complete** when every cook has a local branch ready.

---

### Round 2 — On the Pass (Commit & Pull Requests)

*Cook your dish and send it up to the pass for review.*

**Goal:** Add a recipe file and open a Pull Request.

**Steps:**
1. Create a new Markdown file for your recipe inside the `recipes/` folder:
   ```bash
   # Example: recipes/classic-carbonara.md
   ```
2. Write your recipe using this template:
   ```markdown
   # Recipe Name

   **Prep Time:** 15 minutes
   **Cook Time:** 30 minutes
   **Serves:** 2–4

   ## Ingredients
   - 200g ingredient one
   - 1 cup ingredient two

   ## Instructions
   1. Step one
   2. Step two
   ```
   > **Tip:** Always include units for times (e.g. `15 minutes`) and a number or range for servings (e.g. `2–4`).
3. Stage and commit your file:
   ```bash
   git add recipes/your-recipe-name.md
   git commit -m "feat: add classic carbonara recipe"
   ```
4. Push your branch to the repository:
   ```bash
   git push origin recipe/your-recipe-name
   ```
5. Open a Pull Request from your branch to the `main` branch.
6. Fill out the **Health Inspector Checklist** in the PR description completely.
7. Request a review from another Line Cook.

**Round 2 Complete** when every cook has an open PR with the checklist filled out.

---

### Round 3 — Mise en Place (Fetch & Pull)

*Keep your workstation in sync while other cooks are working.*

**Goal:** Practice fetching and pulling upstream changes without overwriting your work.

**Steps:**
1. While your PR is under review, fetch the latest changes from origin:
   ```bash
   git fetch origin
   ```
2. Switch to your local `main` branch:
   ```bash
   git checkout main
   ```
3. Merge the latest changes into your local `main`:
   ```bash
   git merge origin/main
   ```
4. Switch back to your recipe branch and rebase it on the updated `main`:
   ```bash
   git checkout recipe/your-recipe-name
   git rebase main
   ```
5. Force-push the rebased branch (since history was rewritten):
   ```bash
   git push origin recipe/your-recipe-name --force-with-lease
   ```

> **Tip:** `git fetch` downloads changes without applying them. `git pull` fetches *and* merges in one step. Prefer `fetch` + `rebase` to keep a clean history.

**Round 3 Complete** when every cook's branch is up to date with the latest `main`.

---

### Round 4 — Fire! (Merge Conflicts)

*Two cooks edited the same line. Now it's chaos. Resolve it.*

**Goal:** Intentionally create and resolve a merge conflict in `menu.md`.

**Steps:**
1. The Head Chef will merge one PR into `main` first.
2. All other cooks must now fetch and pull the updated `main`:
   ```bash
   git fetch origin
   git rebase origin/main
   ```
3. If Git reports a **merge conflict** in `menu.md`, open the file and look for conflict markers:
   ```
   <<<<<<< HEAD
   Your version of the line
   =======
   The other cook's version
   >>>>>>> origin/main
   ```
4. Edit the file to resolve the conflict — keep both contributions if possible!
5. Stage the resolved file and continue the rebase:
   ```bash
   git add menu.md
   git rebase --continue
   ```
6. Push the resolved branch and update your PR.

> **Tip:** Communication is the best merge conflict prevention. Use PR comments to coordinate who is editing which lines.

**Round 4 Complete** when all PRs are merged and `menu.md` lists every cook's recipe without conflicts.

---

## Winning Condition

The kitchen wins together when:
- [ ] Every Line Cook has a merged PR
- [ ] `menu.md` lists all recipes with no duplicate entries
- [ ] All recipes are in the `recipes/` folder
- [ ] No one pushed directly to `main`
- [ ] Every PR had at least one approval

---

## Resources

- [`cheat-sheet.md`](./cheat-sheet.md) — Quick Git command reference
- [`menu.md`](./menu.md) — The shared menu
- [`.github/PULL_REQUEST_TEMPLATE.md`](./.github/PULL_REQUEST_TEMPLATE.md) — Health Inspector Checklist
- [Official Git Docs](https://git-scm.com/doc)
- [GitHub Docs: About pull requests](https://docs.github.com/en/pull-requests)

# Example Pull Request & Commit Guide

When participating in the Git Kitchen, we use **Conventional Commits** to keep our history clean, and we must pass the Health Inspector Checklist for every PR!

Here is an example to show your Line Cooks exactly what the process should look like.

---

## 💻 1. Example Commits (Conventional Commits)

Conventional commits follow a specific format: `<type>(<optional scope>): <description>`. 

For the Git Kitchen, your commits might look like this:

**Adding a recipe:**
`feat: add classic carbonara recipe`
`feat(pasta): introduce classic carbonara to the menu`

**Fixing a typo in your recipe:**
`fix: correct cook time for carbonara`

**Formatting or styling (fixing markdown):**
`style: fix markdown formatting in carbonara ingredients list`
`docs: update carbonara recipe instructions`

---

## 📝 2. Example Pull Request Description

*When you open your PR on GitHub, copy the template and fill it out like the example below:*

### PR Title
**feat: add classic carbonara recipe to menu**

### Description:
## Health Inspector Checklist

*Before your PR can be served to the dining room, the Head Chef must verify it passes inspection. Fill out every item below.*

---

### The Checklist

- [x] **One recipe per PR** — this PR adds exactly one recipe file to `recipes/`
- [x] **Menu updated** — I have updated exactly one empty slot in `menu.md` with my recipe name and username
- [x] **Clear commit message** — my commit message follows the format `feat: add <recipe-name> recipe`
- [x] **Recipe file named correctly** — the file is named in lowercase with hyphens (e.g. `recipes/classic-carbonara.md`)
- [x] **PR is under 50 lines** — the total diff of this PR is fewer than 50 lines changed (recipe content only; boilerplate headers and the single `menu.md` row update are excluded from the count)
- [x] **Peer review requested** — I have requested a review from at least one other Line Cook
- [x] **Branch is up to date** — I have fetched the latest `main` and rebased my branch before opening this PR
- [x] **No direct push to `main`** — this PR was opened from a feature branch, not `main`

---

### Recipe Summary

**Recipe name:** Classic Carbonara
**Slot claimed in menu.md:** Slot 1
**Your GitHub username:** @KadeHeglin

---

### Notes for the Reviewer

Nothing special here! Opted for guanciale instead of pancetta for authenticity. Let me know if the formatting looks good!

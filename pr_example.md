# Example Pull Request & Commit Guide

When participating in the Git Kitchen, we use **Conventional Commits** to keep our history clean, and we must pass the Health Inspector Checklist for every PR!

Here is an example to show your Line Cooks exactly what the process should look like.

---

## 💻 1. Example Commits (Conventional Commits)

Conventional commits follow a specific format: `<type>(<optional scope>): <description>`. 

For the Git Kitchen, a high-quality "traditional" commit should include the subject line, a blank line, and a body explaining *what, why,* and *where*:

**Adding a recipe:**
```text
feat: add classic carbonara recipe

What: Added the classic carbonara file to the `recipes` directory, 
and claimed an empty slot on the menu.
Why: This was done so that we have a delicious pasta option 
on the menu for our guests.
Where: `recipes/classic-carbonara.md`, `menu.md`
```

**Fixing a typo:**
```text
fix: correct cook time for carbonara

What: Changed the cook time from 300 minutes to 30 minutes.
Why: 300 minutes would start a fire in the kitchen.
Where: `recipes/classic-carbonara.md`
```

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

---

## 🗣️ 3. How to Leave a Great Code Review Comment

When you review another cook's Pull Request, we expect you to be clear, polite, and actionable. We use **Conventional Comments** to help the author understand the intent of your feedback.

Start your review comments with one of these labels:

- `suggestion:` — A proposed change to the code or text. *("suggestion: Maybe say 'whisk' instead of 'stir' here.")*
- `issue:` — A blocker or major problem that violates the Health Inspector checklist. *("issue: You claimed slot 3, but that's already taken!")*
- `question:` — A genuine question about the implementation. *("question: Are you sure 300 minutes is right for chicken?")*
- `nitpick:` — A tiny formatting or stylistic complaint that isn't a huge deal but should be fixed. *("nitpick: There's an extra space here.")*
- `praise:` — Highlighting something you loved! *("praise: This recipe sounds absolutely delicious!")*

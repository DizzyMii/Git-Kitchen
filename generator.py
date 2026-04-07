import subprocess
import os

def run(cmd):
    print(f"Running: {cmd}")
    subprocess.run(cmd, shell=True, check=True)

def write_file(path, content):
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)

def replace_in_file(path, old, new):
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
    content = content.replace(old, new)
    write_file(path, content)

def pr_body(recipe, slot, what, why, where, ticks):
    return f"""## 📝 The 3 Ws of Code Review

**What:** {what}
**Why:** {why}
**Where:** {where}

---

## 📋 Health Inspector Checklist

*Before your PR can be served to the dining room, the Head Chef must verify it passes inspection. Fill out every item below.*

- [{ticks[0]}] **One recipe per PR**
- [{ticks[1]}] **Menu updated**
- [{ticks[2]}] **Clear commit message**
- [{ticks[3]}] **Recipe file named correctly**
- [{ticks[4]}] **PR is under 50 lines**
- [{ticks[5]}] **Peer review requested**
- [{ticks[6]}] **Branch is up to date**
- [{ticks[7]}] **No direct push to `main`**

---

### 👨‍🍳 Recipe & Cook Details

**Recipe name:** {recipe}
**Slot claimed in menu.md:** Slot {slot}
**Your GitHub username:** @BadCook
"""

def reset():
    run("git checkout main")
    run("git pull origin main || exit 0")

reset()

# PR 1
run("git checkout -B recipe/spicy-ramen")
write_file("recipes/Spicy-Ramen.md", "# Spicy Ramen\n**Prep:** 10m\n")
replace_in_file("menu.md", "| 3 | *(empty slot — waiting for a cook!)* | — | Open |", "| 3 | Spicy Ramen | @BadCook | Added |")
write_file("pr_body.txt", pr_body("Spicy Ramen", "3", "Added spicy ramen.", "Spicy.", "recipes/Spicy-Ramen.md, menu.md", ["x"]*8))
run('git add recipes/Spicy-Ramen.md menu.md')
run('git commit -m "feat: add spicy ramen recipe"')
run('git push -u origin recipe/spicy-ramen --force')
run('gh pr create --title "feat: add spicy ramen recipe" --body-file pr_body.txt')
reset()

# PR 2
run("git checkout -B recipe/double-slot")
write_file("recipes/french-toast.md", "# French Toast\n**Prep:** 10m\n")
replace_in_file("menu.md", "| 4 | *(empty slot — waiting for a cook!)* | — | Open |", "| 4 | French Toast | @BadCook | Added |")
replace_in_file("menu.md", "| 5 | *(empty slot — waiting for a cook!)* | — | Open |", "| 5 | French Toast Extra | @BadCook | Added |")
write_file("pr_body.txt", pr_body("French Toast", "4 and 5", "Added french toast.", "Hungry.", "recipes/french-toast.md, menu.md", ["x"]*8))
run('git add recipes/french-toast.md menu.md')
run('git commit -m "feat: add french toast recipe"')
run('git push -u origin recipe/double-slot --force')
run('gh pr create --title "feat: add french toast recipe" --body-file pr_body.txt')
reset()

# PR 3
run("git checkout -B recipe/prefix-error")
write_file("recipes/omelette.md", "# Omelette\n**Prep:** 5m\n")
replace_in_file("menu.md", "| 6 | *(empty slot — waiting for a cook!)* | — | Open |", "| 6 | Omelette | @BadCook | Added |")
write_file("pr_body.txt", pr_body("Omelette", "6", "Added omelette.", "Eggs.", "recipes/omelette.md, menu.md", ["x"]*8))
run('git add recipes/omelette.md menu.md')
run('git commit -m "feature: add omelette recipe"')
run('git push -u origin recipe/prefix-error --force')
run('gh pr create --title "feature: add omelette recipe" --body-file pr_body.txt')
reset()

# PR 4
run("git checkout -B recipe/bad-dir")
write_file("pancake.md", "# Pancake\n**Prep:** 5m\n")
replace_in_file("menu.md", "| 7 | *(empty slot — waiting for a cook!)* | — | Open |", "| 7 | Pancake | @BadCook | Added |")
write_file("pr_body.txt", pr_body("Pancake", "7", "Added pancake.", "Yum.", "pancake.md, menu.md", ["x"]*8))
run('git add pancake.md menu.md')
run('git commit -m "feat: add pancake recipe"')
run('git push -u origin recipe/bad-dir --force')
run('gh pr create --title "feat: add pancake recipe" --body-file pr_body.txt')
reset()

# PR 5
run("git checkout -B recipe/unticked")
write_file("recipes/waffles.md", "# Waffles\n**Prep:** 5m\n")
replace_in_file("menu.md", "| 8 | *(empty slot — waiting for a cook!)* | — | Open |", "| 8 | Waffles | @BadCook | Added |")
write_file("pr_body.txt", pr_body("Waffles", "8", "Added waffles.", "Yum.", "recipes/waffles.md, menu.md", ["x", "x", "x", "x", "x", " ", "x", "x"]))
run('git add recipes/waffles.md menu.md')
run('git commit -m "feat: add waffles recipe"')
run('git push -u origin recipe/unticked --force')
run('gh pr create --title "feat: add waffles recipe" --body-file pr_body.txt')
reset()

# PR 6
run("git checkout -B recipe/missing-context")
write_file("recipes/steak.md", "# Steak\n**Prep:** 5m\n")
replace_in_file("menu.md", "| 9 | *(empty slot — waiting for a cook!)* | — | Open |", "| 9 | Steak | @BadCook | Added |")
write_file("pr_body.txt", pr_body("Steak", "9", "Added steak.", "", "recipes/steak.md, menu.md", ["x"]*8))
run('git add recipes/steak.md menu.md')
run('git commit -m "feat: add steak recipe"')
run('git push -u origin recipe/missing-context --force')
run('gh pr create --title "feat: add steak recipe" --body-file pr_body.txt')
reset()

# PR 7
run("git checkout -B recipe/line-bloat")
write_file("recipes/salad.md", "# Salad\n**Prep:** 5m\n" + ("\n" * 60))
replace_in_file("menu.md", "| 10 | *(empty slot — waiting for a cook!)* | — | Open |", "| 10 | Salad | @BadCook | Added |")
write_file("pr_body.txt", pr_body("Salad", "10", "Added salad.", "Healthy.", "recipes/salad.md, menu.md", ["x"]*8))
run('git add recipes/salad.md menu.md')
run('git commit -m "feat: add salad recipe"')
run('git push -u origin recipe/line-bloat --force')
run('gh pr create --title "feat: add salad recipe" --body-file pr_body.txt')
reset()

# PR 8
run("git checkout -B recipe/scope-creep")
write_file("recipes/taco.md", "# Taco\n**Prep:** 5m\n")
replace_in_file("cheat-sheet.md", "git", "gitt")
replace_in_file("menu.md", "| 4 | *(empty slot — waiting for a cook!)* | — | Open |", "| 4 | Taco | @BadCook | Added |")
write_file("pr_body.txt", pr_body("Taco", "4", "Added taco.", "Taco tuesday.", "recipes/taco.md, menu.md, cheat-sheet.md", ["x"]*8))
run('git add recipes/taco.md menu.md cheat-sheet.md')
run('git commit -m "feat: add taco recipe"')
run('git push -u origin recipe/scope-creep --force')
run('gh pr create --title "feat: add taco recipe" --body-file pr_body.txt')
run("git checkout cheat-sheet.md") # cleanup
reset()

# PR 9
run("git checkout -B recipe/bad-padding")
write_file("recipes/burger.md", "# Burger\n")
replace_in_file("menu.md", "| 5 | *(empty slot — waiting for a cook!)* | — | Open |", "5 Burger @BadCook Added")
write_file("pr_body.txt", pr_body("Burger", "5", "Added burger.", "American.", "recipes/burger.md, menu.md", ["x"]*8))
run('git add recipes/burger.md menu.md')
run('git commit -m "feat: add burger recipe"')
run('git push -u origin recipe/bad-padding --force')
run('gh pr create --title "feat: add burger recipe" --body-file pr_body.txt')
reset()

# PR 10
run("git checkout -B recipe/duplicate")
write_file("recipes/classic-carbonara2.md", "# Classic Carbonara 2\n")
replace_in_file("menu.md", "| 6 | *(empty slot — waiting for a cook!)* | — | Open |", "| 6 | Classic Carbonara | @BadCook | Added |")
write_file("pr_body.txt", pr_body("Classic Carbonara", "6", "Added duplicate carbonara.", "I like pasta.", "recipes/classic-carbonara2.md, menu.md", ["x"]*8))
run('git add recipes/classic-carbonara2.md menu.md')
run('git commit -m "feat: add duplicate carbonara recipe"')
run('git push -u origin recipe/duplicate --force')
run('gh pr create --title "feat: add duplicate carbonara recipe" --body-file pr_body.txt')
reset()

import os
os.remove("pr_body.txt")

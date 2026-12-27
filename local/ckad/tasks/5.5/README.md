# Task 5.5: Report: custom columns, filtered and sorted

**The apartment picture.** This is the **resident list** you pin on the board: just names and paint colours (images), only for the back-office flats, in alphabetical order.

**Goal time: 6 minutes.**

## Task

Namespace: `observe`

Write a list of all Pods in namespace `observe` that have the label `tier=backend` into `~/ckad-lab-out/5.5-backend.txt`, with exactly two columns named `NAME` and `IMAGE` (the first container's image), sorted by Pod name.

When you are done: `./lab.sh check 5.5`   Stuck? `./lab.sh hint 5.5`

---

## Files in this folder

| File | What it does |
|---|---|
| `task.md` | The task (the same text as above). |
| `hints.md` | Hints. In the terminal: `./lab.sh hint 5.5`. |
| `solution.md` | The full answer. In the terminal: `./lab.sh solution 5.5`. |
| `setup.sh` | Builds the starting state. Run through `./lab.sh start 5.5`. |
| `check.sh` | The grader. Run through `./lab.sh check 5.5`. |
| `solve.sh` | Applies the official answer (`./lab.sh solve 5.5`). Use it only to see the end state. |

Hints: [hints.md](hints.md) · Solution: [solution.md](solution.md)

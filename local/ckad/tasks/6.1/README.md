# Task 6.1: Fix: ImagePullBackOff

**The apartment picture.** The building manager ordered furniture from a **catalogue number that doesn't exist** (a typo in the image name). The delivery keeps failing, so the flat stays empty.

**Goal time: 6 minutes.**

## Task

Namespace: `fix`

The Deployment `catalog` has no running Pods.

1. Write the status shown for its Pods (the STATUS column) into `~/ckad-lab-out/6.1-status.txt`.
2. Fix the Deployment so both replicas are Ready. It is meant to run nginx `1.27-alpine`.

When you are done: `./lab.sh check 6.1`   Stuck? `./lab.sh hint 6.1`

---

## Files in this folder

| File | What it does |
|---|---|
| `task.md` | The task (the same text as above). |
| `hints.md` | Hints. In the terminal: `./lab.sh hint 6.1`. |
| `solution.md` | The full answer. In the terminal: `./lab.sh solution 6.1`. |
| `setup.sh` | Builds the starting state. Run through `./lab.sh start 6.1`. |
| `check.sh` | The grader. Run through `./lab.sh check 6.1`. |
| `solve.sh` | Applies the official answer (`./lab.sh solve 6.1`). Use it only to see the end state. |

Hints: [hints.md](hints.md) · Solution: [solution.md](solution.md)

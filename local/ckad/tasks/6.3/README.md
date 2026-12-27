# Task 6.3: Fix: OOMKilled

**The apartment picture.** The flat's **fuse is too small** for the tenant's appliances. Every time they switch everything on (the app needs about 150 Mi), the fuse blows (OOMKilled) and the flat restarts.

**Goal time: 6 minutes.**

## Task

Namespace: `fix`

The Pods of Deployment `indexer` keep restarting.

1. Write the reason for the last termination into `~/ckad-lab-out/6.3-reason.txt`.
2. The app needs about 150Mi of memory. Fix the Deployment: memory request `128Mi`, memory limit `256Mi`.

When you are done: `./lab.sh check 6.3`   Stuck? `./lab.sh hint 6.3`

---

## Files in this folder

| File | What it does |
|---|---|
| `task.md` | The task (the same text as above). |
| `hints.md` | Hints. In the terminal: `./lab.sh hint 6.3`. |
| `solution.md` | The full answer. In the terminal: `./lab.sh solution 6.3`. |
| `setup.sh` | Builds the starting state. Run through `./lab.sh start 6.3`. |
| `check.sh` | The grader. Run through `./lab.sh check 6.3`. |
| `solve.sh` | Applies the official answer (`./lab.sh solve 6.3`). Use it only to see the end state. |

Hints: [hints.md](hints.md) · Solution: [solution.md](solution.md)

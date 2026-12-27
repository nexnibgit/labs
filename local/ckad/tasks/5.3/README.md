# Task 5.3: Events: why is the Pod Pending?

**The apartment picture.** **Events** are the **building's incident book**. When a flat can't be placed, the scheduler writes why: "no floor has 200 Gi of power free".

**Goal time: 6 minutes.**

## Task

Namespace: `observe`

Pod `big-order` stays `Pending`.

1. Find out why. Write the **reason** of the warning event (one word, as shown in the REASON column) into `~/ckad-lab-out/5.3-reason.txt`.
2. Fix it: re-create `big-order` (same name and image) with requests of `100m` CPU and `128Mi` memory so it runs.

When you are done: `./lab.sh check 5.3`   Stuck? `./lab.sh hint 5.3`

---

## Files in this folder

| File | What it does |
|---|---|
| `task.md` | The task (the same text as above). |
| `hints.md` | Hints. In the terminal: `./lab.sh hint 5.3`. |
| `solution.md` | The full answer. In the terminal: `./lab.sh solution 5.3`. |
| `setup.sh` | Builds the starting state. Run through `./lab.sh start 5.3`. |
| `check.sh` | The grader. Run through `./lab.sh check 5.3`. |
| `solve.sh` | Applies the official answer (`./lab.sh solve 5.3`). Use it only to see the end state. |

Hints: [hints.md](hints.md) · Solution: [solution.md](solution.md)

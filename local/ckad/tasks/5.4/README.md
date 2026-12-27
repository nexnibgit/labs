# Task 5.4: Top: which Pod burns the most CPU?

**The apartment picture.** `kubectl top` is the **electricity meter** for each flat. The metrics-server reads the meters every few seconds.

**Goal time: 6 minutes.**

## Task

Namespace: `observe`

Find the Pod in namespace `observe` that uses the most CPU right now. Write it as `namespace/pod-name` into `~/ckad-lab-out/5.4-top.txt` (for example `observe/abc`).

When you are done: `./lab.sh check 5.4`   Stuck? `./lab.sh hint 5.4`

---

## Files in this folder

| File | What it does |
|---|---|
| `task.md` | The task (the same text as above). |
| `hints.md` | Hints. In the terminal: `./lab.sh hint 5.4`. |
| `solution.md` | The full answer. In the terminal: `./lab.sh solution 5.4`. |
| `setup.sh` | Builds the starting state. Run through `./lab.sh start 5.4`. |
| `check.sh` | The grader. Run through `./lab.sh check 5.4`. |
| `solve.sh` | Applies the official answer (`./lab.sh solve 5.4`). Use it only to see the end state. |

Hints: [hints.md](hints.md) · Solution: [solution.md](solution.md)

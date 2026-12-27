# Task 6.4: Fix: a Service with no endpoints

**The apartment picture.** The front desk has the **wrong name on its list** (selector) and the **wrong room number** (targetPort). Calls come in, but the desk can't find anyone to forward them to.

**Goal time: 6 minutes.**

## Task

Namespace: `fix`

`wget -qO- http://orders` from inside the namespace fails. The Deployment `orders` is fine and must **not** be changed.

Fix the Service `orders` so that the request returns `orders ok`.

When you are done: `./lab.sh check 6.4`   Stuck? `./lab.sh hint 6.4`

---

## Files in this folder

| File | What it does |
|---|---|
| `task.md` | The task (the same text as above). |
| `hints.md` | Hints. In the terminal: `./lab.sh hint 6.4`. |
| `solution.md` | The full answer. In the terminal: `./lab.sh solution 6.4`. |
| `setup.sh` | Builds the starting state. Run through `./lab.sh start 6.4`. |
| `check.sh` | The grader. Run through `./lab.sh check 6.4`. |
| `solve.sh` | Applies the official answer (`./lab.sh solve 6.4`). Use it only to see the end state. |

Hints: [hints.md](hints.md) · Solution: [solution.md](solution.md)

# Task 6.6: Fix: Pods Running but never Ready

**The apartment picture.** The manager **knocks on the wrong door** (port 8080) to ask "open for visitors?". Nobody answers there, so the flat is never marked ready and the front desk sends no calls, even though the tenant is home.

**Goal time: 6 minutes.**

## Task

Namespace: `fix`

The Pods of Deployment `front` are `Running` but show `0/1` Ready, and Service `front` has no endpoints. Fix the Deployment. Keep a readiness probe (don't remove it).

When you are done: `./lab.sh check 6.6`   Stuck? `./lab.sh hint 6.6`

---

## Files in this folder

| File | What it does |
|---|---|
| `task.md` | The task (the same text as above). |
| `hints.md` | Hints. In the terminal: `./lab.sh hint 6.6`. |
| `solution.md` | The full answer. In the terminal: `./lab.sh solution 6.6`. |
| `setup.sh` | Builds the starting state. Run through `./lab.sh start 6.6`. |
| `check.sh` | The grader. Run through `./lab.sh check 6.6`. |
| `solve.sh` | Applies the official answer (`./lab.sh solve 6.6`). Use it only to see the end state. |

Hints: [hints.md](hints.md) · Solution: [solution.md](solution.md)

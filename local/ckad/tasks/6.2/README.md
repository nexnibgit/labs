# Task 6.2: Fix: CrashLoopBackOff

**The apartment picture.** The tenant moves in, **reads a missing note** (an env var), panics and leaves; the manager lets them back in, they leave again... The diary (logs) says exactly which note is missing.

**Goal time: 6 minutes.**

## Task

Namespace: `fix`

The Deployment `worker` is in `CrashLoopBackOff`. Find out why from its logs and fix it.
The queue it needs is at `redis://queue:6379`. The Pod must stay Running.

When you are done: `./lab.sh check 6.2`   Stuck? `./lab.sh hint 6.2`

---

## Files in this folder

| File | What it does |
|---|---|
| `task.md` | The task (the same text as above). |
| `hints.md` | Hints. In the terminal: `./lab.sh hint 6.2`. |
| `solution.md` | The full answer. In the terminal: `./lab.sh solution 6.2`. |
| `setup.sh` | Builds the starting state. Run through `./lab.sh start 6.2`. |
| `check.sh` | The grader. Run through `./lab.sh check 6.2`. |
| `solve.sh` | Applies the official answer (`./lab.sh solve 6.2`). Use it only to see the end state. |

Hints: [hints.md](hints.md) · Solution: [solution.md](solution.md)

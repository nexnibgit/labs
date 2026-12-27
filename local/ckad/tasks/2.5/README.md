# Task 2.5: Nightly CronJob, then run it now

**The apartment picture.** A **CronJob** is the **cleaning rota** pinned in the lobby: "every night at 02:30, someone cleans". Each night it sends a new one-off Job.

**Goal time: 6 minutes.**

## Task

Namespace: `release`

1. Create a CronJob named `nightly-report` that runs every day at **02:30**: image `busybox:1.36`, command `date; echo sales report done`.
   Keep **3** successful and **1** failed Job in history, never let two runs overlap, and restart failed containers in place (`OnFailure`).
2. Don't wait for tonight: create a Job named `report-now` from this CronJob, so it runs right away.

When you are done: `./lab.sh check 2.5`   Stuck? `./lab.sh hint 2.5`

---

## Files in this folder

| File | What it does |
|---|---|
| `task.md` | The task (the same text as above). |
| `hints.md` | Hints. In the terminal: `./lab.sh hint 2.5`. |
| `solution.md` | The full answer. In the terminal: `./lab.sh solution 2.5`. |
| `setup.sh` | Builds the starting state. Run through `./lab.sh start 2.5`. |
| `check.sh` | The grader. Run through `./lab.sh check 2.5`. |
| `solve.sh` | Applies the official answer (`./lab.sh solve 2.5`). Use it only to see the end state. |

Hints: [hints.md](hints.md) · Solution: [solution.md](solution.md)

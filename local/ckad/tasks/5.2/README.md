# Task 5.2: Logs: a crashed run and one container of many

**The apartment picture.** **Logs** are the **apartment's diary**. `--previous` reads the diary of the tenant who just moved out (the crashed run). `-c` picks which room's diary when the flat has several rooms.

**Goal time: 6 minutes.**

## Task

Namespace: `observe`

1. Pod `ledger` keeps crashing. Save the logs of its **last crashed run** into `~/ckad-lab-out/5.2-ledger.log`.
2. Pod `checkout` has two containers. Its `audit` container logs an order number. Write just that number into `~/ckad-lab-out/5.2-order.txt`.

When you are done: `./lab.sh check 5.2`   Stuck? `./lab.sh hint 5.2`

---

## Files in this folder

| File | What it does |
|---|---|
| `task.md` | The task (the same text as above). |
| `hints.md` | Hints. In the terminal: `./lab.sh hint 5.2`. |
| `solution.md` | The full answer. In the terminal: `./lab.sh solution 5.2`. |
| `setup.sh` | Builds the starting state. Run through `./lab.sh start 5.2`. |
| `check.sh` | The grader. Run through `./lab.sh check 5.2`. |
| `solve.sh` | Applies the official answer (`./lab.sh solve 5.2`). Use it only to see the end state. |

Hints: [hints.md](hints.md) · Solution: [solution.md](solution.md)

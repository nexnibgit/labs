# Task 4.4: NetworkPolicy: only the API may reach the database

**The apartment picture.** A **NetworkPolicy** is the **security list at an apartment door**. As soon as a door has a list, only visitors on the list get in. Here: only flats labelled `app=api` may knock on the database door 6379.

**Goal time: 6 minutes.**

## Task

Namespace: `net`

Pods `db` (label `app=db`, Redis on port 6379), `api` (label `app=api`) and `stranger` (label `app=stranger`) are running.

Create a NetworkPolicy `db-allow-api` so that Pods with label `app=db` accept incoming traffic **only** from Pods with label `app=api` in the same namespace, and only on TCP port `6379`. All other incoming traffic to `db` must be blocked.

When you are done: `./lab.sh check 4.4`   Stuck? `./lab.sh hint 4.4`

---

## Files in this folder

| File | What it does |
|---|---|
| `task.md` | The task (the same text as above). |
| `hints.md` | Hints. In the terminal: `./lab.sh hint 4.4`. |
| `solution.md` | The full answer. In the terminal: `./lab.sh solution 4.4`. |
| `setup.sh` | Builds the starting state. Run through `./lab.sh start 4.4`. |
| `check.sh` | The grader. Run through `./lab.sh check 4.4`. |
| `solve.sh` | Applies the official answer (`./lab.sh solve 4.4`). Use it only to see the end state. |

Hints: [hints.md](hints.md) · Solution: [solution.md](solution.md)

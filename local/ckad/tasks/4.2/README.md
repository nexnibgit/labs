# Task 4.2: NodePort Service for the web front

**The apartment picture.** A **NodePort** opens the **same side door number on every building** (node), for example door 30080. Anyone outside who knows a building's address and that door number reaches the front desk.

**Goal time: 6 minutes.**

## Task

Namespace: `net`

Create a Service `web-np` of type `NodePort` for the Deployment `web` (label `app=web`, nginx on port 80): port `80`, target port `80`, node port `30080`.

When you are done: `./lab.sh check 4.2`   Stuck? `./lab.sh hint 4.2`

---

## Files in this folder

| File | What it does |
|---|---|
| `task.md` | The task (the same text as above). |
| `hints.md` | Hints. In the terminal: `./lab.sh hint 4.2`. |
| `solution.md` | The full answer. In the terminal: `./lab.sh solution 4.2`. |
| `setup.sh` | Builds the starting state. Run through `./lab.sh start 4.2`. |
| `check.sh` | The grader. Run through `./lab.sh check 4.2`. |
| `solve.sh` | Applies the official answer (`./lab.sh solve 4.2`). Use it only to see the end state. |

Hints: [hints.md](hints.md) · Solution: [solution.md](solution.md)

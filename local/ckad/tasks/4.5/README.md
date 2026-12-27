# Task 4.5: Default deny, then allow DNS

**The apartment picture.** Lock **every door and window** in the wing (default deny), then open just one small hatch: the one to the **phone directory** (DNS on port 53), so residents can still look up names.

**Goal time: 6 minutes.**

## Task

Namespace: `locked` (already created)

1. Create a NetworkPolicy `default-deny` that blocks **all** incoming and outgoing traffic for **all** Pods in the namespace.
2. Create a NetworkPolicy `allow-dns` that allows all Pods in the namespace to send traffic to port `53` over **UDP and TCP** (any destination).

When you are done: `./lab.sh check 4.5`   Stuck? `./lab.sh hint 4.5`

---

## Files in this folder

| File | What it does |
|---|---|
| `task.md` | The task (the same text as above). |
| `hints.md` | Hints. In the terminal: `./lab.sh hint 4.5`. |
| `solution.md` | The full answer. In the terminal: `./lab.sh solution 4.5`. |
| `setup.sh` | Builds the starting state. Run through `./lab.sh start 4.5`. |
| `check.sh` | The grader. Run through `./lab.sh check 4.5`. |
| `solve.sh` | Applies the official answer (`./lab.sh solve 4.5`). Use it only to see the end state. |

Hints: [hints.md](hints.md) · Solution: [solution.md](solution.md)

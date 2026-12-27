# Task 3.2: ServiceAccount and RBAC for the inventory app

**The apartment picture.** A **ServiceAccount** is the app's **resident badge**. **RBAC** decides which doors the badge opens: the Role lists the doors, the RoleBinding hands the key card to the badge.

**Goal time: 6 minutes.**

## Task

Namespace: `secure`

The Deployment `inventory` must be able to read Pods and their logs, and nothing else.

1. Create a ServiceAccount `inventory-sa`.
2. Create a Role `pod-reader` that allows `get`, `list`, `watch` on `pods`, and `get` on `pods/log`.
3. Bind the Role to the ServiceAccount with a RoleBinding named `inventory-reads`.
4. Make the Deployment `inventory` run as `inventory-sa`.

When you are done: `./lab.sh check 3.2`   Stuck? `./lab.sh hint 3.2`

---

## Files in this folder

| File | What it does |
|---|---|
| `task.md` | The task (the same text as above). |
| `hints.md` | Hints. In the terminal: `./lab.sh hint 3.2`. |
| `solution.md` | The full answer. In the terminal: `./lab.sh solution 3.2`. |
| `setup.sh` | Builds the starting state. Run through `./lab.sh start 3.2`. |
| `check.sh` | The grader. Run through `./lab.sh check 3.2`. |
| `solve.sh` | Applies the official answer (`./lab.sh solve 3.2`). Use it only to see the end state. |

Hints: [hints.md](hints.md) · Solution: [solution.md](solution.md)

# Task 3.5: Quota and default limits for a team

**The apartment picture.** A namespace is a **building wing**. A **ResourceQuota** is the wing's **total budget** (at most 5 flats, this much power in total). A **LimitRange** is the **default fuse** fitted to any flat that arrives without one.

**Goal time: 6 minutes.**

## Task

Namespace: `team-books` (already created)

1. Create a ResourceQuota `books-quota`: at most `5` pods, `requests.cpu=1`, `requests.memory=1Gi`, `limits.cpu=2`, `limits.memory=2Gi`.
2. Create a LimitRange `books-limits` for containers: default limit cpu `200m` memory `256Mi`, default request cpu `100m` memory `128Mi`.
3. Create a Pod `tester`, image `nginx:1.27-alpine`, with **no** resources in its YAML. It must be admitted and get the defaults.

When you are done: `./lab.sh check 3.5`   Stuck? `./lab.sh hint 3.5`

---

## Files in this folder

| File | What it does |
|---|---|
| `task.md` | The task (the same text as above). |
| `hints.md` | Hints. In the terminal: `./lab.sh hint 3.5`. |
| `solution.md` | The full answer. In the terminal: `./lab.sh solution 3.5`. |
| `setup.sh` | Builds the starting state. Run through `./lab.sh start 3.5`. |
| `check.sh` | The grader. Run through `./lab.sh check 3.5`. |
| `solve.sh` | Applies the official answer (`./lab.sh solve 3.5`). Use it only to see the end state. |

Hints: [hints.md](hints.md) · Solution: [solution.md](solution.md)

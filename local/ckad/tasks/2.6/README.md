# Task 2.6: Helm: install, then upgrade the shelf chart

**The apartment picture.** A **Helm chart** is a **furnished-apartment package**: the floor plan plus a form (values) where you fill in the number of apartments and the paint colour. Each install or change is a numbered release.

**Goal time: 6 minutes.**

## Task

Namespace: `release`

The lab folder has a chart at `files/charts/bookstore-web`.

1. Install it as release `shelf` in namespace `release`, with `replicaCount=2` and `image.tag=1.27-alpine`.
2. Upgrade the release so it runs **3** replicas. The image tag must stay `1.27-alpine`.
3. Write the output of `helm list -n release` into `~/ckad-lab-out/2.6-releases.txt`.

When you are done: `./lab.sh check 2.6`   Stuck? `./lab.sh hint 2.6`

---

## Files in this folder

| File | What it does |
|---|---|
| `task.md` | The task (the same text as above). |
| `hints.md` | Hints. In the terminal: `./lab.sh hint 2.6`. |
| `solution.md` | The full answer. In the terminal: `./lab.sh solution 2.6`. |
| `setup.sh` | Builds the starting state. Run through `./lab.sh start 2.6`. |
| `check.sh` | The grader. Run through `./lab.sh check 2.6`. |
| `solve.sh` | Applies the official answer (`./lab.sh solve 2.6`). Use it only to see the end state. |

Hints: [hints.md](hints.md) · Solution: [solution.md](solution.md)

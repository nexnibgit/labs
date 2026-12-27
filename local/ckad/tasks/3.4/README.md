# Task 3.4: Requests and limits for the cache

**The apartment picture.** **Requests** are the electricity a flat is **guaranteed**; the building only places a flat on a floor with that much spare. **Limits** are the **fuse**: go over the memory limit and the fuse blows (OOMKilled); go over CPU and you are slowed down.

**Goal time: 6 minutes.**

## Task

Namespace: `secure`

The Deployment `cache` runs Redis with no resource settings. For its container `redis`, set:

- requests: cpu `100m`, memory `64Mi`
- limits: cpu `250m`, memory `128Mi`

When you are done: `./lab.sh check 3.4`   Stuck? `./lab.sh hint 3.4`

---

## Files in this folder

| File | What it does |
|---|---|
| `task.md` | The task (the same text as above). |
| `hints.md` | Hints. In the terminal: `./lab.sh hint 3.4`. |
| `solution.md` | The full answer. In the terminal: `./lab.sh solution 3.4`. |
| `setup.sh` | Builds the starting state. Run through `./lab.sh start 3.4`. |
| `check.sh` | The grader. Run through `./lab.sh check 3.4`. |
| `solve.sh` | Applies the official answer (`./lab.sh solve 3.4`). Use it only to see the end state. |

Hints: [hints.md](hints.md) · Solution: [solution.md](solution.md)

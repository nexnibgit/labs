# Task 5.1: Readiness and liveness probes

**The apartment picture.** **Probes** are the **manager knocking on the door**. Readiness: "are you open for visitors?" (if not, the front desk stops sending calls). Liveness: "are you still alive in there?" (if not, the flat is cleared and restarted).

**Goal time: 6 minutes.**

## Task

Namespace: `observe`

Add probes to container `web` of Deployment `shelf-web`:

- readiness probe: HTTP GET on path `/`, port `80`, first check after `5` seconds, then every `5` seconds
- liveness probe: TCP check on port `80`, every `10` seconds, restart after `3` failures

When you are done: `./lab.sh check 5.1`   Stuck? `./lab.sh hint 5.1`

---

## Files in this folder

| File | What it does |
|---|---|
| `task.md` | The task (the same text as above). |
| `hints.md` | Hints. In the terminal: `./lab.sh hint 5.1`. |
| `solution.md` | The full answer. In the terminal: `./lab.sh solution 5.1`. |
| `setup.sh` | Builds the starting state. Run through `./lab.sh start 5.1`. |
| `check.sh` | The grader. Run through `./lab.sh check 5.1`. |
| `solve.sh` | Applies the official answer (`./lab.sh solve 5.1`). Use it only to see the end state. |

Hints: [hints.md](hints.md) · Solution: [solution.md](solution.md)

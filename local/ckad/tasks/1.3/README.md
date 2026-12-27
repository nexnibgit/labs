# Task 1.3: Init container prepares the home page

**The apartment picture.** An **init container** is the cleaner who gets the apartment ready before the tenant moves in. It must finish its job and leave; only then do the normal rooms start.

**Goal time: 6 minutes.**

## Task

Namespace: `build`

Create a Pod named `welcome`:

- An init container named `prepare`, image `busybox:1.36`, writes the text `Welcome to NexNib Books` into `/work/index.html`.
- A container named `web`, image `nginx:1.27-alpine`.
- An `emptyDir` volume named `site` is mounted at `/work` in `prepare` and at `/usr/share/nginx/html` in `web`.

Requests to the Pod on port 80 must return `Welcome to NexNib Books`.

When you are done: `./lab.sh check 1.3`   Stuck? `./lab.sh hint 1.3`

---

## Files in this folder

| File | What it does |
|---|---|
| `task.md` | The task (the same text as above). |
| `hints.md` | Hints. In the terminal: `./lab.sh hint 1.3`. |
| `solution.md` | The full answer. In the terminal: `./lab.sh solution 1.3`. |
| `setup.sh` | Builds the starting state. Run through `./lab.sh start 1.3`. |
| `check.sh` | The grader. Run through `./lab.sh check 1.3`. |
| `solve.sh` | Applies the official answer (`./lab.sh solve 1.3`). Use it only to see the end state. |

Hints: [hints.md](hints.md) · Solution: [solution.md](solution.md)

# Task 1.2: Sidecar that ships the access log

**The apartment picture.** A Pod is one **apartment**; its containers are **rooms** that share the same front door (IP) and can share a cupboard (volume). The `emptyDir` is a cupboard that is emptied when the apartment is handed back.

**Goal time: 6 minutes.**

## Task

Namespace: `build`

Create a Pod named `api-logger` with two containers that share an `emptyDir` volume named `logs`, mounted at `/var/log/app` in both:

- Container `api`, image `busybox:1.36`, runs:
  `while true; do echo "$(date) GET /books 200" >> /var/log/app/access.log; sleep 5; done`
- Container `log-shipper`, image `busybox:1.36`, runs:
  `tail -F /var/log/app/access.log`

`kubectl logs api-logger -c log-shipper` must show the `GET /books` lines.

When you are done: `./lab.sh check 1.2`   Stuck? `./lab.sh hint 1.2`

---

## Files in this folder

| File | What it does |
|---|---|
| `task.md` | The task (the same text as above). |
| `hints.md` | Hints. In the terminal: `./lab.sh hint 1.2`. |
| `solution.md` | The full answer. In the terminal: `./lab.sh solution 1.2`. |
| `setup.sh` | Builds the starting state. Run through `./lab.sh start 1.2`. |
| `check.sh` | The grader. Run through `./lab.sh check 1.2`. |
| `solve.sh` | Applies the official answer (`./lab.sh solve 1.2`). Use it only to see the end state. |

Hints: [hints.md](hints.md) · Solution: [solution.md](solution.md)

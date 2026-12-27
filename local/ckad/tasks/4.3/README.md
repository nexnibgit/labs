# Task 4.3: Ingress: one gate, two paths

**The apartment picture.** The **Ingress** is the **main gate of the whole estate**, with signs: visitors for `books.local/api` go to the API front desk, everyone else to the web front desk.

**Goal time: 6 minutes.**

## Task

Namespace: `net`

Services `books-api` and `books-web` (both on port 80) exist.

Create an Ingress named `bookstore` with ingress class `nginx` for host `books.local`:

- path `/api` (type `Prefix`) goes to Service `books-api` port `80`
- path `/` (type `Prefix`) goes to Service `books-web` port `80`

When you are done: `./lab.sh check 4.3`   Stuck? `./lab.sh hint 4.3`

---

## Files in this folder

| File | What it does |
|---|---|
| `task.md` | The task (the same text as above). |
| `hints.md` | Hints. In the terminal: `./lab.sh hint 4.3`. |
| `solution.md` | The full answer. In the terminal: `./lab.sh solution 4.3`. |
| `setup.sh` | Builds the starting state. Run through `./lab.sh start 4.3`. |
| `check.sh` | The grader. Run through `./lab.sh check 4.3`. |
| `solve.sh` | Applies the official answer (`./lab.sh solve 4.3`). Use it only to see the end state. |

Hints: [hints.md](hints.md) · Solution: [solution.md](solution.md)

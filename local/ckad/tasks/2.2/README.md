# Task 2.2: Canary: send 1 in 4 requests to v2

**The apartment picture.** The **Service** is the **front desk with one phone number**. It sends each call to any apartment wearing its label. Add one new apartment with the same label, and it gets a share of the calls: that is a canary.

**Goal time: 6 minutes.**

## Task

Namespace: `release`

Deployment `api-v1` (3 replicas, labels `app=api,version=v1`) sits behind Service `api` (selector `app=api`).

Create a Deployment `api-v2` with **1** replica, image `hashicorp/http-echo:1.0`, args `-listen=:5678` and `-text=v2`, and Pod labels `app=api` and `version=v2`, so that the Service sends about 1 in 4 requests to v2.

Don't change the Service or `api-v1`.

When you are done: `./lab.sh check 2.2`   Stuck? `./lab.sh hint 2.2`

---

## Files in this folder

| File | What it does |
|---|---|
| `task.md` | The task (the same text as above). |
| `hints.md` | Hints. In the terminal: `./lab.sh hint 2.2`. |
| `solution.md` | The full answer. In the terminal: `./lab.sh solution 2.2`. |
| `setup.sh` | Builds the starting state. Run through `./lab.sh start 2.2`. |
| `check.sh` | The grader. Run through `./lab.sh check 2.2`. |
| `solve.sh` | Applies the official answer (`./lab.sh solve 2.2`). Use it only to see the end state. |

Hints: [hints.md](hints.md) · Solution: [solution.md](solution.md)

# Task 1.1: Build the web image and run it

**The apartment picture.** The image is the **floor plan** of an apartment. You draw the plan once (Dockerfile), print it (build), and the building can then make as many identical apartments (Pods) from it as it likes.

**Goal time: 6 minutes.**

## Task

Namespace: `build`

The folder `~/ckad-lab-out/1.1` contains a file `index.html` (the bookstore home page).

1. In that folder, write a `Dockerfile` that starts from `nginx:1.27-alpine` and copies `index.html` to `/usr/share/nginx/html/index.html`.
2. Build the image and tag it `bookstore/web:1.0`.
3. Save the image as a tar archive at `~/ckad-lab-out/1.1/web-1.0.tar`.
4. Load the image into your kind cluster.
5. Create a Pod named `web` in namespace `build` that runs `bookstore/web:1.0`, with the label `app=web` and image pull policy `IfNotPresent`.

When you are done: `./lab.sh check 1.1`   Stuck? `./lab.sh hint 1.1`

---

## Files in this folder

| File | What it does |
|---|---|
| `task.md` | The task (the same text as above). |
| `hints.md` | Hints. In the terminal: `./lab.sh hint 1.1`. |
| `solution.md` | The full answer. In the terminal: `./lab.sh solution 1.1`. |
| `setup.sh` | Builds the starting state. Run through `./lab.sh start 1.1`. |
| `check.sh` | The grader. Run through `./lab.sh check 1.1`. |
| `solve.sh` | Applies the official answer (`./lab.sh solve 1.1`). Use it only to see the end state. |

Hints: [hints.md](hints.md) · Solution: [solution.md](solution.md)

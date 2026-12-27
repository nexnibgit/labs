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

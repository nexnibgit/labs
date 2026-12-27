# Task 6.1: Fix: ImagePullBackOff

**The apartment picture.** The building manager ordered furniture from a **catalogue number that doesn't exist** (a typo in the image name). The delivery keeps failing, so the flat stays empty.

**Goal time: 6 minutes.**

## Task

Namespace: `fix`

The Deployment `catalog` has no running Pods.

1. Write the status shown for its Pods (the STATUS column) into `~/ckad-lab-out/6.1-status.txt`.
2. Fix the Deployment so both replicas are Ready. It is meant to run nginx `1.27-alpine`.

When you are done: `./lab.sh check 6.1`   Stuck? `./lab.sh hint 6.1`

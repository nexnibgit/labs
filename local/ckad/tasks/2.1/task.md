# Task 2.1: Roll back a broken update

**The apartment picture.** A **Deployment** is the **building manager** who keeps N identical apartments rented. Each change to the floor plan is a numbered revision, and the manager can go back to an older plan.

**Goal time: 6 minutes.**

## Task

Namespace: `release`

The Deployment `web` was just updated and its new Pods don't start.

1. Roll `web` back to the previous working revision.
2. Write the revision number that is live after your rollback into `~/ckad-lab-out/2.1-revision.txt` (just the number).
3. Change the update strategy so that during an update at most **1** extra Pod is created and **0** Pods are unavailable.
4. Scale `web` to **4** replicas.

When you are done: `./lab.sh check 2.1`   Stuck? `./lab.sh hint 2.1`

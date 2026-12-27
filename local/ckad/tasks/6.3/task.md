# Task 6.3: Fix: OOMKilled

**The apartment picture.** The flat's **fuse is too small** for the tenant's appliances. Every time they switch everything on (the app needs about 150 Mi), the fuse blows (OOMKilled) and the flat restarts.

**Goal time: 6 minutes.**

## Task

Namespace: `fix`

The Pods of Deployment `indexer` keep restarting.

1. Write the reason for the last termination into `~/ckad-lab-out/6.3-reason.txt`.
2. The app needs about 150Mi of memory. Fix the Deployment: memory request `128Mi`, memory limit `256Mi`.

When you are done: `./lab.sh check 6.3`   Stuck? `./lab.sh hint 6.3`

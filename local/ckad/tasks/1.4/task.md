# Task 1.4: Persistent storage for Redis

**The apartment picture.** A **PersistentVolumeClaim** is a request to rent a **storage unit** in the basement. The apartment can be knocked down and rebuilt; the storage unit and what is in it stay.

**Goal time: 6 minutes.**

## Task

Namespace: `build`

1. Create a PersistentVolumeClaim named `books-data`: `1Gi`, access mode `ReadWriteOnce`, storage class `standard` (kind's default).
2. Create a Pod named `redis`, image `redis:7-alpine`, that mounts this claim at `/data`.

The claim must end up `Bound` and the Pod `Running`.

When you are done: `./lab.sh check 1.4`   Stuck? `./lab.sh hint 1.4`

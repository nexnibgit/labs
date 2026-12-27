# Task 6.2: Fix: CrashLoopBackOff

**The apartment picture.** The tenant moves in, **reads a missing note** (an env var), panics and leaves; the manager lets them back in, they leave again... The diary (logs) says exactly which note is missing.

**Goal time: 6 minutes.**

## Task

Namespace: `fix`

The Deployment `worker` is in `CrashLoopBackOff`. Find out why from its logs and fix it.
The queue it needs is at `redis://queue:6379`. The Pod must stay Running.

When you are done: `./lab.sh check 6.2`   Stuck? `./lab.sh hint 6.2`

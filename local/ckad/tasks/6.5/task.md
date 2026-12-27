# Task 6.5: Fix: a NetworkPolicy that blocks the client

**The apartment picture.** Someone put a **strict security list** on every door in the wing: only `role=admin` may visit. The client flat now can't reach the web flat. Don't tear the list down: **add the client to the web door's list**.

**Goal time: 6 minutes.**

## Task

Namespace: `fix-net`

Pod `client` (label `app=client`) can't reach Service `web` (Pods with label `app=web`, port 80) because of the NetworkPolicy `lockdown`.

Allow `client` to reach `web` on TCP port 80. **Don't** delete or change `lockdown`, don't change any Pod labels, and don't open anything else.

When you are done: `./lab.sh check 6.5`   Stuck? `./lab.sh hint 6.5`

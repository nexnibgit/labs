# Task 3.4: Requests and limits for the cache

**The apartment picture.** **Requests** are the electricity a flat is **guaranteed**; the building only places a flat on a floor with that much spare. **Limits** are the **fuse**: go over the memory limit and the fuse blows (OOMKilled); go over CPU and you are slowed down.

**Goal time: 6 minutes.**

## Task

Namespace: `secure`

The Deployment `cache` runs Redis with no resource settings. For its container `redis`, set:

- requests: cpu `100m`, memory `64Mi`
- limits: cpu `250m`, memory `128Mi`

When you are done: `./lab.sh check 3.4`   Stuck? `./lab.sh hint 3.4`

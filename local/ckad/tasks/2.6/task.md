# Task 2.6: Helm: install, then upgrade the shelf chart

**The apartment picture.** A **Helm chart** is a **furnished-apartment package**: the floor plan plus a form (values) where you fill in the number of apartments and the paint colour. Each install or change is a numbered release.

**Goal time: 6 minutes.**

## Task

Namespace: `release`

The lab folder has a chart at `files/charts/bookstore-web`.

1. Install it as release `shelf` in namespace `release`, with `replicaCount=2` and `image.tag=1.27-alpine`.
2. Upgrade the release so it runs **3** replicas. The image tag must stay `1.27-alpine`.
3. Write the output of `helm list -n release` into `~/ckad-lab-out/2.6-releases.txt`.

When you are done: `./lab.sh check 2.6`   Stuck? `./lab.sh hint 2.6`

# NexNibTech Code Labs

Free, hands-on labs that run in your browser on [Killercoda](https://killercoda.com). No install, no cloud bill.

- **Open the CKAD labs:** https://killercoda.com/nexnibgit/course/ckad
- **Watch the lessons:** [NexNibTech on YouTube](https://www.youtube.com/channel/UCGqFXjQ9bf_S6dy820-is3Q)

## CKAD Labs

32 practice tasks in 6 labs plus a 60-minute mock exam. Every task gives you a real Kubernetes
cluster, a goal time, the apartment-building picture that explains the idea, hints, the full
solution, and a **Check** button that grades your work.

| Lab | Topics | Tasks |
|---|---|---|
| 1. Build | images, sidecars, init containers, PVCs | 4 |
| 2. Release | rollbacks, canary, blue-green, Jobs, CronJobs, Helm, Kustomize | 7 |
| 3. Secure | ConfigMaps, Secrets, RBAC, securityContext, requests/limits, quotas | 5 |
| 4. Network | Services, Ingress, NetworkPolicy | 5 |
| 5. Observe | probes, logs, events, `kubectl top`, custom columns | 5 |
| 6. Break and fix | ImagePullBackOff, CrashLoopBackOff, OOMKilled, no endpoints, blocked traffic, never Ready | 6 |
| 7. Mock exam | 12 mixed tasks, 60 minutes, pass at 66% | 1 |

In the terminal: `ckad-check <task>` shows every check, `ckad-reset <task>` rebuilds a task.

**Prefer your own computer?** The same tasks run on a local kind cluster: see [local/ckad](local/ckad/README.md).

These are original practice tasks, not real exam questions. CKAD is a trademark of the Linux
Foundation; these labs are not affiliated with it.

## What's in this repo

| Folder | What it is |
|---|---|
| [`ckad/`](ckad/) | The CKAD labs for Killercoda (browser) |
| [`local/`](local/) | The same labs for your own computer |
| [`tools/`](tools/) | Source and build scripts, for maintainers |

Every folder has its own README.

## For maintainers

- `ckad/` holds the Killercoda scenarios (`index.json` + Markdown + Bash per lab). `structure.json` groups them.
- The scenarios are generated from `local/ckad`. To change a task, follow the rebuild steps in [`tools/README.md`](tools/README.md).
- Each lab's scripts ship as `assets/ckad-lab.tgz`, unpacked to `/opt/ckad-lab` when the scenario starts.
- `tools/test_local.sh` is the test used before publishing (needs a test control plane; Pod-runtime checks skipped).

# NexNibTech Code Labs

Free, hands-on labs that run in your browser on [Killercoda](https://killercoda.com). No install, no cloud bill.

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

## For maintainers

- `ckad/` holds the Killercoda scenarios (`index.json` + Markdown + Bash per lab). `structure.json` groups them.
- The scenarios are generated. Edit the tasks in `tools/confidence-lab-src/` (`tasks_a.py`, `tasks_b.py`, `mock.py`),
  run `python3 gen.py; python3 mock.py` there to rebuild the lab, then
  `python3 tools/build_killercoda.py <lab folder> .` to rebuild `ckad/`.
- Each lab's scripts ship as `assets/ckad-lab.tgz`, unpacked to `/opt/ckad-lab` when the scenario starts.
- `tools/test_local.sh` is the test used before publishing (needs a test control plane; Pod-runtime checks skipped).

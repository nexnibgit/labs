# CKAD tasks (laptop version)

Run every command from the `local/ckad` folder, not from here.

| Task | Title | Start it |
|---|---|---|
| [1.1](1.1/) | Build the web image and run it | `./lab.sh start 1.1` |
| [1.2](1.2/) | Sidecar that ships the access log | `./lab.sh start 1.2` |
| [1.3](1.3/) | Init container prepares the home page | `./lab.sh start 1.3` |
| [1.4](1.4/) | Persistent storage for Redis | `./lab.sh start 1.4` |
| [2.1](2.1/) | Roll back a broken update | `./lab.sh start 2.1` |
| [2.2](2.2/) | Canary: send 1 in 4 requests to v2 | `./lab.sh start 2.2` |
| [2.3](2.3/) | Blue-green: switch all traffic to green | `./lab.sh start 2.3` |
| [2.4](2.4/) | One-off Job: count the books | `./lab.sh start 2.4` |
| [2.5](2.5/) | Nightly CronJob, then run it now | `./lab.sh start 2.5` |
| [2.6](2.6/) | Helm: install, then upgrade the shelf chart | `./lab.sh start 2.6` |
| [2.7](2.7/) | Kustomize: a prod overlay for the catalog | `./lab.sh start 2.7` |
| [3.1](3.1/) | ConfigMap and Secret into the API Pod | `./lab.sh start 3.1` |
| [3.2](3.2/) | ServiceAccount and RBAC for the inventory app | `./lab.sh start 3.2` |
| [3.3](3.3/) | A locked-down nginx Pod | `./lab.sh start 3.3` |
| [3.4](3.4/) | Requests and limits for the cache | `./lab.sh start 3.4` |
| [3.5](3.5/) | Quota and default limits for a team | `./lab.sh start 3.5` |
| [4.1](4.1/) | ClusterIP Service for the API | `./lab.sh start 4.1` |
| [4.2](4.2/) | NodePort Service for the web front | `./lab.sh start 4.2` |
| [4.3](4.3/) | Ingress: one gate, two paths | `./lab.sh start 4.3` |
| [4.4](4.4/) | NetworkPolicy: only the API may reach the database | `./lab.sh start 4.4` |
| [4.5](4.5/) | Default deny, then allow DNS | `./lab.sh start 4.5` |
| [5.1](5.1/) | Readiness and liveness probes | `./lab.sh start 5.1` |
| [5.2](5.2/) | Logs: a crashed run and one container of many | `./lab.sh start 5.2` |
| [5.3](5.3/) | Events: why is the Pod Pending? | `./lab.sh start 5.3` |
| [5.4](5.4/) | Top: which Pod burns the most CPU? | `./lab.sh start 5.4` |
| [5.5](5.5/) | Report: custom columns, filtered and sorted | `./lab.sh start 5.5` |
| [6.1](6.1/) | Fix: ImagePullBackOff | `./lab.sh start 6.1` |
| [6.2](6.2/) | Fix: CrashLoopBackOff | `./lab.sh start 6.2` |
| [6.3](6.3/) | Fix: OOMKilled | `./lab.sh start 6.3` |
| [6.4](6.4/) | Fix: a Service with no endpoints | `./lab.sh start 6.4` |
| [6.5](6.5/) | Fix: a NetworkPolicy that blocks the client | `./lab.sh start 6.5` |
| [6.6](6.6/) | Fix: Pods Running but never Ready | `./lab.sh start 6.6` |

Each task folder has the task, hints, the solution, and the scripts that set it up and grade it.

_These are original practice tasks, not real exam questions. CKAD is a trademark of the Linux Foundation; these labs are not affiliated with it._

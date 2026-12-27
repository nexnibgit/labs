# CKAD Lab 5: Observe (probes, logs, events, top, custom columns)

5 hands-on CKAD practice tasks with automatic checks. The building manager's logbook: probes, logs, events, kubectl top and custom columns.

Killercoda machine: `kubernetes-kubeadm-1node` (a real Kubernetes cluster in the browser, for one hour).

## Tasks

| Task | Folder |
|---|---|
| [Task 5.1: Readiness and liveness probes](step-5-1/) | `step-5-1/` |
| [Task 5.2: Logs: a crashed run and one container of many](step-5-2/) | `step-5-2/` |
| [Task 5.3: Events: why is the Pod Pending?](step-5-3/) | `step-5-3/` |
| [Task 5.4: Top: which Pod burns the most CPU?](step-5-4/) | `step-5-4/` |
| [Task 5.5: Report: custom columns, filtered and sorted](step-5-5/) | `step-5-5/` |

## How this lab runs on Killercoda

1. When the learner clicks **Start**, `prepare.sh` runs in the background. It unpacks `assets/ckad-lab.tgz`
   to `/opt/ckad-lab`, installs the helper commands `ckad-check`, `ckad-reset` and `ckad-wait`, and installs
   anything this lab needs (for example podman, Helm or metrics-server).
2. Each task is one step. When the learner reaches it, the step's `background.sh` builds the task's
   starting state and `foreground.sh` shows "Ready" in the terminal.
3. The **Check** button runs the step's `verify.sh`, which runs the task's grader.

## Files in this folder

| File | What it does |
|---|---|
| `index.json` | The Killercoda scenario definition: title, steps, scripts and machine type. |
| `intro.md` | The first page the learner sees. |
| `prepare.sh` | Runs once at start: unpacks the lab and installs tools. |
| `finish.md` | The last page, after the final task. |
| `step-*/` | One folder per task. See the README inside. |
| `assets/` | The lab's setup and grading scripts, packed into one file. |

_These are original practice tasks, not real exam questions. CKAD is a trademark of the Linux Foundation; these labs are not affiliated with it._

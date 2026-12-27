# CKAD Lab 2: Release (rollouts, canary, blue-green, Jobs, Helm, Kustomize)

7 hands-on CKAD practice tasks with automatic checks. Renovating without kicking tenants out: rollouts, rollbacks, canary and blue-green, Jobs, CronJobs, Helm and Kustomize.

Killercoda machine: `kubernetes-kubeadm-1node` (a real Kubernetes cluster in the browser, for one hour).

## Tasks

| Task | Folder |
|---|---|
| [Task 2.1: Roll back a broken update](step-2-1/) | `step-2-1/` |
| [Task 2.2: Canary: send 1 in 4 requests to v2](step-2-2/) | `step-2-2/` |
| [Task 2.3: Blue-green: switch all traffic to green](step-2-3/) | `step-2-3/` |
| [Task 2.4: One-off Job: count the books](step-2-4/) | `step-2-4/` |
| [Task 2.5: Nightly CronJob, then run it now](step-2-5/) | `step-2-5/` |
| [Task 2.6: Helm: install, then upgrade the shelf chart](step-2-6/) | `step-2-6/` |
| [Task 2.7: Kustomize: a prod overlay for the catalog](step-2-7/) | `step-2-7/` |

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

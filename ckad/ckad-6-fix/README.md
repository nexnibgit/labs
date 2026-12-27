# CKAD Lab 6: Break and fix (ImagePullBackOff, CrashLoopBackOff, OOMKilled and more)

6 hands-on CKAD practice tasks with automatic checks. Something is broken in the building. Find it and fix it, the way the exam expects.

Killercoda machine: `kubernetes-kubeadm-1node` (a real Kubernetes cluster in the browser, for one hour).

## Tasks

| Task | Folder |
|---|---|
| [Task 6.1: Fix: ImagePullBackOff](step-6-1/) | `step-6-1/` |
| [Task 6.2: Fix: CrashLoopBackOff](step-6-2/) | `step-6-2/` |
| [Task 6.3: Fix: OOMKilled](step-6-3/) | `step-6-3/` |
| [Task 6.4: Fix: a Service with no endpoints](step-6-4/) | `step-6-4/` |
| [Task 6.5: Fix: a NetworkPolicy that blocks the client](step-6-5/) | `step-6-5/` |
| [Task 6.6: Fix: Pods Running but never Ready](step-6-6/) | `step-6-6/` |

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

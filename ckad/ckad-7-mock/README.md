# CKAD Lab 7: 60-minute mock exam (12 tasks)

A 60-minute CKAD-style mock exam with 12 original tasks and automatic grading.

Killercoda machine: `kubernetes-kubeadm-2nodes` (a real Kubernetes cluster in the browser, for one hour).

## Tasks

| Task | Folder |
|---|---|
| [Mock exam (60 minutes)](step-mock/) | `step-mock/` |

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

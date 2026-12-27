# CKAD Lab 1: Build (images, sidecars, init containers, storage)

4 hands-on CKAD practice tasks with automatic checks. The building's floor plans and apartments: images, multi-container Pods, init containers and storage.

Killercoda machine: `kubernetes-kubeadm-1node` (a real Kubernetes cluster in the browser, for one hour).

## Tasks

| Task | Folder |
|---|---|
| [Task 1.1: Build the web image and run it](step-1-1/) | `step-1-1/` |
| [Task 1.2: Sidecar that ships the access log](step-1-2/) | `step-1-2/` |
| [Task 1.3: Init container prepares the home page](step-1-3/) | `step-1-3/` |
| [Task 1.4: Persistent storage for Redis](step-1-4/) | `step-1-4/` |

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

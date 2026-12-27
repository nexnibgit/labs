# CKAD Lab 4: Network (Services, Ingress, NetworkPolicy)

5 hands-on CKAD practice tasks with automatic checks. Doors, hallways and the front gate: Services, Ingress and NetworkPolicies.

Killercoda machine: `kubernetes-kubeadm-1node` (a real Kubernetes cluster in the browser, for one hour).

## Tasks

| Task | Folder |
|---|---|
| [Task 4.1: ClusterIP Service for the API](step-4-1/) | `step-4-1/` |
| [Task 4.2: NodePort Service for the web front](step-4-2/) | `step-4-2/` |
| [Task 4.3: Ingress: one gate, two paths](step-4-3/) | `step-4-3/` |
| [Task 4.4: NetworkPolicy: only the API may reach the database](step-4-4/) | `step-4-4/` |
| [Task 4.5: Default deny, then allow DNS](step-4-5/) | `step-4-5/` |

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

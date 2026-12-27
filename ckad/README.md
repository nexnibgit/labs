# CKAD labs for Killercoda

32 hands-on CKAD practice tasks in 6 labs plus a 60-minute mock, with automatic checks. Free, in your browser. Video lessons: NexNibTech on YouTube, https://www.youtube.com/channel/UCGqFXjQ9bf_S6dy820-is3Q

Each folder below is one Killercoda scenario (a lab). Killercoda reads `structure.json` to show them
in this order as one course. Learners open them on Killercoda with a free account; nothing here needs
to be run by hand.

| Lab | Tasks | Killercoda machine |
|---|---|---|
| [CKAD Lab 1: Build (images, sidecars, init containers, storage)](ckad-1-build/) | 4 | `kubernetes-kubeadm-1node` |
| [CKAD Lab 2: Release (rollouts, canary, blue-green, Jobs, Helm, Kustomize)](ckad-2-release/) | 7 | `kubernetes-kubeadm-1node` |
| [CKAD Lab 3: Secure (ConfigMaps, Secrets, RBAC, securityContext, quotas)](ckad-3-secure/) | 5 | `kubernetes-kubeadm-1node` |
| [CKAD Lab 4: Network (Services, Ingress, NetworkPolicy)](ckad-4-network/) | 5 | `kubernetes-kubeadm-1node` |
| [CKAD Lab 5: Observe (probes, logs, events, top, custom columns)](ckad-5-observe/) | 5 | `kubernetes-kubeadm-1node` |
| [CKAD Lab 6: Break and fix (ImagePullBackOff, CrashLoopBackOff, OOMKilled and more)](ckad-6-fix/) | 6 | `kubernetes-kubeadm-1node` |
| [CKAD Lab 7: 60-minute mock exam (12 tasks)](ckad-7-mock/) | 1 | `kubernetes-kubeadm-2nodes` |

## Files in this folder

| File | What it does |
|---|---|
| `structure.json` | Lists the labs in order and gives the course its title and description. |
| `ckad-*/` | One Killercoda scenario per folder. See the README inside each one. |

## How the labs are made

They are generated. Don't edit them by hand: change the tasks in `../tools/confidence-lab-src/`, then
rebuild with `../tools/build_killercoda.py` (see `../tools/README.md`).

Want to practise on your own computer instead? See [`../local/ckad`](../local/ckad/).

_These are original practice tasks, not real exam questions. CKAD is a trademark of the Linux Foundation; these labs are not affiliated with it._

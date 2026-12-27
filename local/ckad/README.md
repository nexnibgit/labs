# CKAD Labs on your own computer

The same 32 tasks and 60-minute mock as the browser labs, on a free local [kind](https://kind.sigs.k8s.io) cluster.
Works on macOS, Linux, and Windows (inside WSL2). No cloud account needed.

## 1. Install (once)

You need **Docker** (Docker Desktop on Mac/Windows) running, plus `kind`, `kubectl` and `helm`.

- macOS: `brew install kind kubectl helm`
- Linux / WSL2: follow the install pages for [kind](https://kind.sigs.k8s.io/docs/user/quick-start/#installation), [kubectl](https://kubernetes.io/docs/tasks/tools/) and [helm](https://helm.sh/docs/intro/install/)

## 2. Create the cluster and get the labs

```bash
git clone https://github.com/nexnibgit/labs.git
cd labs/local/ckad
kind create cluster --name ckad --config kind-config.yaml
kubectl get nodes          # 3 nodes, all Ready
```

## 3. Do your first task

```bash
./lab.sh list              # every task
./lab.sh start 1.1         # sets up task 1.1, shows it, starts the timer
./lab.sh hint 1.1          # if you are stuck
./lab.sh check 1.1         # a tick or cross per requirement, plus your time
./lab.sh solution 1.1      # the full answer
```

Files that tasks ask you to write go in `~/ckad-lab-out/`. Run `./lab.sh start <task>` again to reset a task
and try it faster. Goal: every task green in under 6 minutes.

More: `./lab.sh stage 2` sets up a whole lab, `./lab.sh mock start` sets up the mock (read `mock/MOCK.md`),
`./lab.sh mock grade` grades it.

## 4. Clean up

```bash
./lab.sh reset                         # delete everything the lab made
kind delete cluster --name ckad        # remove the cluster
```

## Good to know

- Task 1.1 builds an image with `docker` and loads it with `kind load docker-image ... --name ckad`. The exam may give you `podman`: same flags.
- Task 4.3 (Ingress) only needs the Ingress object, so no ingress controller is needed.
- Task 5.4 (`kubectl top`) installs metrics-server the first time. Wait about a minute.
- `./lab.sh solve <task>` applies the official answer. Use it only to see the end state, then do it yourself.
- Something wrong? Open an issue with the output of `./lab.sh check <task>`.

These are original practice tasks, not real exam questions. CKAD is a trademark of the Linux Foundation; these labs are not affiliated with it.

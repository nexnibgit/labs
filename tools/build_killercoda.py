#!/usr/bin/env python3
"""Turn the CKAD confidence lab (generated lab/ folder) into Killercoda scenarios.

Usage: python3 build_killercoda.py <generated-lab-dir> <repo-out-dir>
Each stage becomes one scenario (one step per task, with a Check button).
The final mock becomes its own scenario. Everything lands under <repo-out-dir>/ckad/.
"""
import json, os, re, shutil, sys

LAB, REPO = sys.argv[1], sys.argv[2]
ROOT = os.path.join(REPO, "ckad")

STAGES = [
    ("1", "ckad-1-build", "CKAD Lab 1: Build (images, sidecars, init containers, storage)", "kubernetes-kubeadm-1node"),
    ("2", "ckad-2-release", "CKAD Lab 2: Release (rollouts, canary, blue-green, Jobs, Helm, Kustomize)", "kubernetes-kubeadm-1node"),
    ("3", "ckad-3-secure", "CKAD Lab 3: Secure (ConfigMaps, Secrets, RBAC, securityContext, quotas)", "kubernetes-kubeadm-1node"),
    ("4", "ckad-4-network", "CKAD Lab 4: Network (Services, Ingress, NetworkPolicy)", "kubernetes-kubeadm-1node"),
    ("5", "ckad-5-observe", "CKAD Lab 5: Observe (probes, logs, events, top, custom columns)", "kubernetes-kubeadm-1node"),
    ("6", "ckad-6-fix", "CKAD Lab 6: Break and fix (ImagePullBackOff, CrashLoopBackOff, OOMKilled and more)", "kubernetes-kubeadm-1node"),
]
MOCK = ("ckad-7-mock", "CKAD Lab 7: 60-minute mock exam (12 tasks)", "kubernetes-kubeadm-2nodes")

YOUTUBE = "https://www.youtube.com/channel/UCGqFXjQ9bf_S6dy820-is3Q"
YT_LINE = f"📺 **Watch the lessons:** the NexNibTech CKAD course on YouTube: [{YOUTUBE}]({YOUTUBE}). Subscribe for new labs and videos."

DISCLAIMER = ("These are original practice tasks written by NexNibTech. They are not real exam questions. "
              "CKAD is a trademark of the Linux Foundation; this lab is not affiliated with it.")

# ---------------------------------------------------------------- Killercoda-specific rewrites
# Task 1.1 used Docker + kind on a laptop. Here the node runs containerd, so we build with podman
# and import the tar straight into containerd.
T11_TASK_FROM = "4. Load the image into your kind cluster."
T11_TASK_TO = "4. Import the image into the node's container runtime (containerd, namespace `k8s.io`)."
T11_HINTS = """1. Two lines are enough for the Dockerfile: `FROM ...` and `COPY ...`.
2. `podman build -t NAME:TAG .` builds from the Dockerfile in the current folder (the exam may give you `docker` instead: the flags are the same). Use the full name `docker.io/bookstore/web:1.0` so Kubernetes finds it under the short name.
3. `podman save -o FILE IMAGE` writes the tar. `ctr -n k8s.io images import FILE` puts it where the kubelet looks.
4. `kubectl run` has `--labels` and `--image-pull-policy` flags.
5. If the Pod shows `ErrImagePull`, the image was not imported, or the pull policy is `Always`."""
T11_STEP2 = ("Build it with podman, save it as a tar, and import it into containerd.",
             "podman build -t docker.io/bookstore/web:1.0 .\n"
             "podman save -o web-1.0.tar docker.io/bookstore/web:1.0\n"
             "ctr -n k8s.io images import web-1.0.tar")

def text_fix(s):
    s = s.replace("storage class `standard` (kind's default)", "storage class `standard`")
    s = s.replace("kind's `standard` class uses", "The `standard` class here uses")
    s = s.replace("install ingress-nginx for kind (see README); the check only needs the Ingress object.",
                  "you would install an ingress controller; the check only needs the Ingress object.")
    s = s.replace("(it runs on your Mac)", "(it runs in this terminal)")
    s = s.replace("The lab folder has a chart at `files/charts/bookstore-web`.",
                  "The lab folder `/opt/ckad-lab` has a chart at `files/charts/bookstore-web`.")
    s = s.replace('cd "$LAB_DIR"   # the ckad-confidence-lab folder', "cd /opt/ckad-lab")
    s = s.replace("(run from the lab folder)", "(run from `/opt/ckad-lab`)")
    return s

def read(p):
    with open(p) as f:
        return f.read()

def w(p, s, exe=False):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w") as f:
        f.write(s)
    if exe:
        os.chmod(p, 0o755)

def strip_lab_lines(md):
    out = [l for l in md.splitlines() if "./lab.sh" not in l]
    return "\n".join(out).strip() + "\n"

def exec_blocks(md):
    """```bash ... ``` -> ```plain ... ```{{exec}} so learners can click to run."""
    return re.sub(r"```bash\n(.*?)\n```", lambda m: "```plain\n" + m.group(1) + "\n```{{exec}}", md, flags=re.S)

def solution_md(tid, md):
    md = strip_lab_lines(md)
    md = re.sub(r"^# .*\n", "", md)
    if tid == "1.1":
        md = re.sub(r"\*\*Step 2\.\*\*.*?```bash\n.*?```",
                    f"**Step 2.** {T11_STEP2[0]}\n\n```bash\n{T11_STEP2[1]}\n```", md, flags=re.S)
    return exec_blocks(text_fix(md))

def step_text(tid, task_dir):
    task = strip_lab_lines(read(os.path.join(task_dir, "task.md")))
    if tid == "1.1":
        task = task.replace(T11_TASK_FROM, T11_TASK_TO)
    task = text_fix(task)
    hints = T11_HINTS if tid == "1.1" else text_fix(strip_lab_lines(re.sub(r"^# .*\n", "", read(os.path.join(task_dir, "hints.md")))))
    hints = "\n".join(l for l in hints.splitlines() if "Still stuck?" not in l).strip()
    sol = solution_md(tid, read(os.path.join(task_dir, "solution.md")))
    return f"""{task}
When you are done, click **Check**. To see exactly which parts pass, run this:

```plain
ckad-check {tid}
```{{{{exec}}}}

<details><summary>Hints</summary>

{hints}

</details>

<details><summary>Solution (try first!)</summary>

{sol}
</details>
"""

# ---------------------------------------------------------------- shared shell glue
def prepare_sh(stage):
    extra = ""
    if stage == "1":
        extra += r'''
# podman to build images (the node runs containerd, not Docker)
command -v podman >/dev/null 2>&1 || { apt-get update -qq && DEBIAN_FRONTEND=noninteractive apt-get install -y -qq podman >/dev/null; }
# a StorageClass called "standard" (task 1.4), backed by local-path-provisioner
if ! kubectl get storageclass standard >/dev/null 2>&1; then
  kubectl apply -f https://raw.githubusercontent.com/rancher/local-path-provisioner/v0.0.30/deploy/local-path-storage.yaml >/dev/null
  kubectl apply -f - >/dev/null <<'EOF'
apiVersion: storage.k8s.io/v1
kind: StorageClass
metadata:
  name: standard
provisioner: rancher.io/local-path
volumeBindingMode: WaitForFirstConsumer
reclaimPolicy: Delete
EOF
fi
'''
    if stage in ("2", "mock"):
        extra += r'''
command -v helm >/dev/null 2>&1 || curl -fsSL https://raw.githubusercontent.com/helm/helm/main/scripts/get-helm-3 | bash >/dev/null 2>&1
'''
    if stage in ("5", "mock"):
        extra += r'''
source /opt/ckad-lab/lib.sh; ensure_metrics >/dev/null 2>&1 || true
'''
    return f'''#!/bin/bash
# Runs once when the scenario starts (background). Prepares the node for this lab.
export CKAD_LAB_OUT=/root/ckad-lab-out
for i in $(seq 1 30); do [ -f /opt/ckad-lab.tgz ] && break; sleep 1; done
tar xzf /opt/ckad-lab.tgz -C /opt
mkdir -p /root/ckad-lab-out
cat > /usr/local/bin/ckad-check <<'EOF'
#!/bin/bash
# ckad-check <task id> | ckad-check mock : grade in the terminal, with every check shown
export CKAD_LAB_OUT=/root/ckad-lab-out LAB_DIR=/opt/ckad-lab
if [ "$1" = mock ]; then exec bash /opt/ckad-lab/mock/grade.sh; fi
exec bash "/opt/ckad-lab/tasks/$1/check.sh"
EOF
cat > /usr/local/bin/ckad-reset <<'EOF'
#!/bin/bash
# ckad-reset <task id> : rebuild the starting state of one task and restart its timer
export CKAD_LAB_OUT=/root/ckad-lab-out LAB_DIR=/opt/ckad-lab
bash "/opt/ckad-lab/tasks/$1/setup.sh" && date +%s > "/root/ckad-lab-out/.start-$1" && echo "Task $1 is ready again."
EOF
cat > /usr/local/bin/ckad-wait <<'EOF'
#!/bin/bash
# ckad-wait <name> : wait until the background setup for a step has finished
printf 'Preparing your cluster'
for i in $(seq 1 300); do [ -f "/tmp/ckad-ready-$1" ] && break; printf '.'; sleep 2; done
echo; [ -f "/tmp/ckad-ready-$1" ] && echo "Ready. Read the task on the left and go." || echo "Setup is taking long. Check: kubectl get nodes"
EOF
chmod +x /usr/local/bin/ckad-check /usr/local/bin/ckad-reset /usr/local/bin/ckad-wait
# wait for the cluster
for i in $(seq 1 120); do kubectl get nodes 2>/dev/null | grep -q " Ready" && break; sleep 2; done
{extra}
touch /tmp/ckad-ready-prepare
'''

def step_bg(tid):
    return f'''#!/bin/bash
# Background setup for task {tid}: waits for the lab to be prepared, then builds the task's starting state.
for i in $(seq 1 300); do [ -f /tmp/ckad-ready-prepare ] && break; sleep 2; done
export CKAD_LAB_OUT=/root/ckad-lab-out LAB_DIR=/opt/ckad-lab
bash /opt/ckad-lab/tasks/{tid}/setup.sh > /tmp/ckad-setup-{tid}.log 2>&1
date +%s > /root/ckad-lab-out/.start-{tid}
touch /tmp/ckad-ready-{tid}
'''

def step_fg(name):
    return f"ckad-wait {name}\n"

def verify(path):
    return f'''#!/bin/bash
export CKAD_LAB_OUT=/root/ckad-lab-out LAB_DIR=/opt/ckad-lab
bash {path} >/dev/null 2>&1
'''

def copy_lab_assets(dst, task_ids, mock=False):
    """Pack lib.sh, files/, the tasks' setup+check scripts (and the mock) into assets/ckad-lab.tgz.
    One tarball keeps the folder layout exact; prepare.sh unpacks it to /opt/ckad-lab."""
    import tarfile, tempfile
    tmp = tempfile.mkdtemp()
    a = os.path.join(tmp, "ckad-lab")
    os.makedirs(a)
    shutil.copy(os.path.join(LAB, "lib.sh"), a)
    shutil.copytree(os.path.join(LAB, "files"), os.path.join(a, "files"))
    for tid in task_ids:
        os.makedirs(os.path.join(a, "tasks", tid))
        for f in ("setup.sh", "check.sh"):
            shutil.copy(os.path.join(LAB, "tasks", tid, f), os.path.join(a, "tasks", tid, f))
    if mock:
        os.makedirs(os.path.join(a, "mock"))
        for f in ("setup.sh", "grade.sh"):
            shutil.copy(os.path.join(LAB, "mock", f), os.path.join(a, "mock", f))
    os.makedirs(os.path.join(dst, "assets"), exist_ok=True)
    def norm(ti):
        ti.uid = ti.gid = 0; ti.uname = ti.gname = "root"; ti.mtime = 0
        if ti.name.endswith(".sh"): ti.mode = 0o755
        return ti
    with tarfile.open(os.path.join(dst, "assets", "ckad-lab.tgz"), "w:gz") as t:
        t.add(a, arcname="ckad-lab", filter=norm)
    shutil.rmtree(tmp)

def assets_json():
    return {"host01": [{"file": "ckad-lab.tgz", "target": "/opt"}]}

def intro_md(title, n, stage_blurb):
    return f"""# {title}

{stage_blurb}

**How it works**

- You get a real Kubernetes cluster in the terminal on the right, for one hour (free account).
- There are {n} tasks. Each one sets up its own starting state, so you can do them in any order you like by clicking through.
- Each task has a goal time, the apartment-building picture that explains the idea, hints, and the full solution.
- Click **Check** when you think you are done. Run `ckad-check <task>` to see every check in the terminal.
- Messed up a task? `ckad-reset <task>` rebuilds it and restarts the timer.

{YT_LINE}

Everything here can be solved in this browser terminal.

<small>{DISCLAIMER}</small>
"""

def finish_md(title):
    return f"""# Done: {title}

Nice work. If a task took longer than its goal time, do it again tomorrow: speed comes from repetition.

Next: pick the next lab in the NexNibTech CKAD series.

{YT_LINE}

<small>{DISCLAIMER}</small>
"""

BLURBS = {
    "1": "The building's floor plans and apartments: images, multi-container Pods, init containers and storage.",
    "2": "Renovating without kicking tenants out: rollouts, rollbacks, canary and blue-green, Jobs, CronJobs, Helm and Kustomize.",
    "3": "Keys, house rules and budgets: ConfigMaps, Secrets, ServiceAccounts with RBAC, securityContext, requests, limits and quotas.",
    "4": "Doors, hallways and the front gate: Services, Ingress and NetworkPolicies.",
    "5": "The building manager's logbook: probes, logs, events, kubectl top and custom columns.",
    "6": "Something is broken in the building. Find it and fix it, the way the exam expects.",
}

def build_stage(stage, slug, title, image):
    ids = sorted([d for d in os.listdir(os.path.join(LAB, "tasks")) if d.split(".")[0] == stage],
                 key=lambda x: int(x.split(".")[1]))
    dst = os.path.join(ROOT, slug)
    shutil.rmtree(dst, ignore_errors=True)
    steps = []
    for tid in ids:
        td = os.path.join(LAB, "tasks", tid)
        tt = read(os.path.join(td, "task.md")).splitlines()[0].lstrip("# ").strip()
        sd = f"step-{tid.replace('.', '-')}"
        w(os.path.join(dst, sd, "text.md"), step_text(tid, td))
        w(os.path.join(dst, sd, "background.sh"), step_bg(tid), True)
        w(os.path.join(dst, sd, "foreground.sh"), step_fg(tid), True)
        w(os.path.join(dst, sd, "verify.sh"), verify(f"/opt/ckad-lab/tasks/{tid}/check.sh"), True)
        steps.append({"title": tt, "text": f"{sd}/text.md", "background": f"{sd}/background.sh",
                      "foreground": f"{sd}/foreground.sh", "verify": f"{sd}/verify.sh"})
    w(os.path.join(dst, "intro.md"), intro_md(title, len(ids), BLURBS[stage]))
    w(os.path.join(dst, "prepare.sh"), prepare_sh(stage), True)
    w(os.path.join(dst, "finish.md"), finish_md(title))
    copy_lab_assets(dst, ids)
    idx = {"title": title,
           "description": f"{len(ids)} hands-on CKAD practice tasks with automatic checks. {BLURBS[stage]}",
           "details": {"intro": {"text": "intro.md", "background": "prepare.sh"},
                       "steps": steps,
                       "finish": {"text": "finish.md"},
                       "assets": assets_json()},
           "backend": {"imageid": image}}
    w(os.path.join(dst, "index.json"), json.dumps(idx, indent=2) + "\n")
    return slug, len(ids)

def build_mock():
    slug, title, image = MOCK
    dst = os.path.join(ROOT, slug)
    shutil.rmtree(dst, ignore_errors=True)
    mock_md = strip_lab_lines(text_fix(read(os.path.join(LAB, "mock", "MOCK.md"))))
    sols = exec_blocks(strip_lab_lines(text_fix(re.sub(r"^# .*\n", "", read(os.path.join(LAB, "mock", "SOLUTIONS.md"))))))
    w(os.path.join(dst, "step-mock", "text.md"), f"""{mock_md}
Start a 60-minute timer now. When the time is up, click **Check** (it passes at 66% or more), or see your full score in the terminal:

```plain
ckad-check mock
```{{{{exec}}}}

<details><summary>Solutions (only after you grade!)</summary>

{sols}
</details>
""")
    w(os.path.join(dst, "step-mock", "background.sh"), r'''#!/bin/bash
for i in $(seq 1 300); do [ -f /tmp/ckad-ready-prepare ] && break; sleep 2; done
export CKAD_LAB_OUT=/root/ckad-lab-out LAB_DIR=/opt/ckad-lab
bash /opt/ckad-lab/mock/setup.sh > /tmp/ckad-setup-mock.log 2>&1
date +%s > /root/ckad-lab-out/.start-mock
touch /tmp/ckad-ready-mock
''', True)
    w(os.path.join(dst, "step-mock", "foreground.sh"), step_fg("mock"), True)
    w(os.path.join(dst, "step-mock", "verify.sh"), r'''#!/bin/bash
export CKAD_LAB_OUT=/root/ckad-lab-out LAB_DIR=/opt/ckad-lab
score=$(bash /opt/ckad-lab/mock/grade.sh 2>/dev/null | sed 's/\x1b\[[0-9;]*m//g' | grep -oE 'Score: *[0-9]+' | grep -oE '[0-9]+' | tail -1)
[ -n "$score" ] && [ "$score" -ge 66 ]
''', True)
    w(os.path.join(dst, "intro.md"), f"""# {title}

Twelve tasks from all six labs, in one cluster, against the clock: 60 minutes, pass mark 66%.
Treat it like exam day: no hints, use only the terminal and kubernetes.io/docs.

{YT_LINE}

<small>{DISCLAIMER}</small>
""")
    w(os.path.join(dst, "prepare.sh"), prepare_sh("mock"), True)
    w(os.path.join(dst, "finish.md"), finish_md(title))
    copy_lab_assets(dst, [], mock=True)
    idx = {"title": title,
           "description": "A 60-minute CKAD-style mock exam with 12 original tasks and automatic grading.",
           "details": {"intro": {"text": "intro.md", "background": "prepare.sh"},
                       "steps": [{"title": "Mock exam (60 minutes)", "text": "step-mock/text.md",
                                  "background": "step-mock/background.sh", "foreground": "step-mock/foreground.sh",
                                  "verify": "step-mock/verify.sh"}],
                       "finish": {"text": "finish.md"},
                       "assets": assets_json()},
           "backend": {"imageid": image}}
    w(os.path.join(dst, "index.json"), json.dumps(idx, indent=2) + "\n")

def main():
    os.makedirs(ROOT, exist_ok=True)
    made = [build_stage(*s) for s in STAGES]
    build_mock()
    w(os.path.join(ROOT, "structure.json"), json.dumps({
        "title": "NexNibTech CKAD Labs",
        "description": f"32 hands-on CKAD practice tasks in 6 labs plus a 60-minute mock, with automatic checks. Free, in your browser. Video lessons: NexNibTech on YouTube, {YOUTUBE}",
        "items": [{"path": s} for s, _ in made] + [{"path": MOCK[0]}]}, indent=2) + "\n")
    w(os.path.join(REPO, "structure.json"), json.dumps({"items": [{"path": "ckad"}]}, indent=2) + "\n")
    print("built", sum(n for _, n in made), "tasks in", len(made), "labs + mock")

main()

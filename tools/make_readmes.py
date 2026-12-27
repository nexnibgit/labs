#!/usr/bin/env python3
"""Write a README.md into every folder of this repo, so each folder explains itself on GitHub.

Run from the repo root after rebuilding the labs:  python3 tools/make_readmes.py
The top-level README.md and local/ckad/README.md are written by hand and are left alone.
"""
import json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DISCLAIMER = ("_These are original practice tasks, not real exam questions. CKAD is a trademark of the "
              "Linux Foundation; these labs are not affiliated with it._")
HAND_WRITTEN = {"README.md", os.path.join("local", "ckad", "README.md")}

def p(*a):
    return os.path.join(ROOT, *a)

def read(path):
    with open(path) as f:
        return f.read()

def write(rel_dir, text):
    rel = os.path.join(rel_dir, "README.md") if rel_dir else "README.md"
    if rel in HAND_WRITTEN:
        return
    with open(p(rel), "w") as f:
        f.write(text.rstrip() + "\n")

def files_table(rows):
    out = ["| File | What it does |", "|---|---|"]
    out += [f"| `{n}` | {d} |" for n, d in rows]
    return "\n".join(out)

def task_title(md):
    return md.splitlines()[0].lstrip("# ").strip()

def clean_killercoda(md):
    """Killercoda markers like ```{{exec}} mean nothing on GitHub."""
    return md.replace("{{exec}}", "").replace("{{copy}}", "")

# ------------------------------------------------------------------ Killercoda side: ckad/
def killercoda():
    st = json.loads(read(p("ckad", "structure.json")))
    labs = [i["path"] for i in st["items"]]
    rows = []
    for slug in labs:
        idx = json.loads(read(p("ckad", slug, "index.json")))
        steps = idx["details"]["steps"]
        rows.append(f"| [{idx['title']}]({slug}/) | {len(steps)} | `{idx['backend']['imageid']}` |")
        lab_readme(slug, idx)
    write("ckad", f"""# CKAD labs for Killercoda

{st['description']}

Each folder below is one Killercoda scenario (a lab). Killercoda reads `structure.json` to show them
in this order as one course. Learners open them on Killercoda with a free account; nothing here needs
to be run by hand.

| Lab | Tasks | Killercoda machine |
|---|---|---|
""" + "\n".join(rows) + f"""

## Files in this folder

{files_table([("structure.json", "Lists the labs in order and gives the course its title and description."),
              ("ckad-*/", "One Killercoda scenario per folder. See the README inside each one.")])}

## How the labs are made

They are generated. Don't edit them by hand: change the tasks in `../tools/confidence-lab-src/`, then
rebuild with `../tools/build_killercoda.py` (see `../tools/README.md`).

Want to practise on your own computer instead? See [`../local/ckad`](../local/ckad/).

{DISCLAIMER}
""")

def lab_readme(slug, idx):
    steps = idx["details"]["steps"]
    rows = []
    for s in steps:
        folder = s["text"].split("/")[0]
        rows.append(f"| [{s['title']}]({folder}/) | `{folder}/` |")
        step_readme(slug, folder, s["title"])
    assets_readme(slug)
    write(os.path.join("ckad", slug), f"""# {idx['title']}

{idx['description']}

Killercoda machine: `{idx['backend']['imageid']}` (a real Kubernetes cluster in the browser, for one hour).

## Tasks

| Task | Folder |
|---|---|
""" + "\n".join(rows) + f"""

## How this lab runs on Killercoda

1. When the learner clicks **Start**, `prepare.sh` runs in the background. It unpacks `assets/ckad-lab.tgz`
   to `/opt/ckad-lab`, installs the helper commands `ckad-check`, `ckad-reset` and `ckad-wait`, and installs
   anything this lab needs (for example podman, Helm or metrics-server).
2. Each task is one step. When the learner reaches it, the step's `background.sh` builds the task's
   starting state and `foreground.sh` shows "Ready" in the terminal.
3. The **Check** button runs the step's `verify.sh`, which runs the task's grader.

## Files in this folder

{files_table([("index.json", "The Killercoda scenario definition: title, steps, scripts and machine type."),
              ("intro.md", "The first page the learner sees."),
              ("prepare.sh", "Runs once at start: unpacks the lab and installs tools."),
              ("finish.md", "The last page, after the final task."),
              ("step-*/", "One folder per task. See the README inside."),
              ("assets/", "The lab's setup and grading scripts, packed into one file.")])}

{DISCLAIMER}
""")

def step_readme(slug, folder, title):
    d = os.path.join("ckad", slug, folder)
    text = clean_killercoda(read(p(d, "text.md")))
    names = sorted(os.listdir(p(d)))
    desc = {"text.md": "The task page shown on Killercoda (task, hints, solution).",
            "background.sh": "Runs when the learner reaches this step: builds the starting state.",
            "foreground.sh": "Runs in the learner's terminal: waits until setup is done, then says Ready.",
            "verify.sh": "Runs when the learner clicks Check. Passes only if every check is green."}
    rows = [(n, desc[n]) for n in names if n in desc]
    write(d, f"""# {title}

This folder is one step of the Killercoda lab. Below is the page the learner sees.

## Files in this folder

{files_table(rows)}

---

{text}""")

def assets_readme(slug):
    write(os.path.join("ckad", slug, "assets"), f"""# Assets

`ckad-lab.tgz` holds everything this lab needs inside the Killercoda machine, packed into one file so
the folder layout stays exact:

- `lib.sh`: shared helper functions (namespaces, waits, the check helpers).
- `tasks/<id>/setup.sh` and `tasks/<id>/check.sh`: the starting state and the grader for each task.
- `files/`: the Helm chart and Kustomize base some tasks use.
- `mock/` (mock lab only): the mock's setup and grader.

Killercoda copies it to `/opt`, and `../prepare.sh` unpacks it to `/opt/ckad-lab`.
It is generated by `tools/build_killercoda.py`; don't edit it by hand.

{files_table([("ckad-lab.tgz", "The packed lab scripts for this scenario.")])}
""")

# ------------------------------------------------------------------ laptop side: local/
def local():
    write("local", f"""# Labs on your own computer

The same labs as the browser versions, for your own machine.

| Folder | What it is |
|---|---|
| [`ckad/`](ckad/) | The 32 CKAD tasks and the 60-minute mock, on a local kind cluster |

Start with the README inside the topic folder.
""")
    tasks_dir = os.path.join("local", "ckad", "tasks")
    ids = sorted([d for d in os.listdir(p(tasks_dir)) if os.path.isdir(p(tasks_dir, d))], key=lambda x: [int(n) for n in x.split(".")])
    rows = []
    for tid in ids:
        md = read(p(tasks_dir, tid, "task.md"))
        rows.append(f"| [{tid}]({tid}/) | {task_title(md).split(': ', 1)[-1]} | `./lab.sh start {tid}` |")
        write(os.path.join(tasks_dir, tid), f"""{md.rstrip()}

---

## Files in this folder

{files_table([("task.md", "The task (the same text as above)."),
              ("hints.md", "Hints. In the terminal: `./lab.sh hint " + tid + "`."),
              ("solution.md", "The full answer. In the terminal: `./lab.sh solution " + tid + "`."),
              ("setup.sh", "Builds the starting state. Run through `./lab.sh start " + tid + "`."),
              ("check.sh", "The grader. Run through `./lab.sh check " + tid + "`."),
              ("solve.sh", "Applies the official answer (`./lab.sh solve " + tid + "`). Use it only to see the end state.")])}

Hints: [hints.md](hints.md) · Solution: [solution.md](solution.md)
""")
    write(tasks_dir, f"""# CKAD tasks (laptop version)

Run every command from the `local/ckad` folder, not from here.

| Task | Title | Start it |
|---|---|---|
""" + "\n".join(rows) + f"""

Each task folder has the task, hints, the solution, and the scripts that set it up and grade it.

{DISCLAIMER}
""")
    write(os.path.join("local", "ckad", "mock"), f"""# 60-minute mock exam

Twelve tasks from all six stages, graded together. Pass mark: 66%.

```bash
./lab.sh mock start      # from the local/ckad folder: sets up every mock task
# open mock/MOCK.md, start a 60-minute timer, go
./lab.sh mock grade      # your score
```

Read [SOLUTIONS.md](SOLUTIONS.md) only after grading.

{files_table([("MOCK.md", "The 12 mock tasks."),
              ("SOLUTIONS.md", "Answers to every mock task."),
              ("setup.sh", "Builds the mock's starting state (`./lab.sh mock start`)."),
              ("grade.sh", "Grades the mock (`./lab.sh mock grade`)."),
              ("solve.sh", "Applies every official answer. Use it only to see the end state.")])}
""")
    f = os.path.join("local", "ckad", "files")
    write(f, """# Files used by some tasks

| Folder | Used by |
|---|---|
| [`charts/`](charts/) | Task 2.6 (Helm) |
| [`kustomize/`](kustomize/) | Task 2.7 (Kustomize) |

The task setup copies these where needed; you don't need to edit them.
""")
    write(os.path.join(f, "charts"), """# Helm charts

| Folder | What it is |
|---|---|
| [`bookstore-web/`](bookstore-web/) | A small chart for the bookstore web front, used in task 2.6 |
""")
    write(os.path.join(f, "charts", "bookstore-web"), """# bookstore-web Helm chart

A small chart for the bookstore web front (nginx). Task 2.6 installs it, then upgrades it with new values.

| File | What it does |
|---|---|
| `Chart.yaml` | The chart's name and version. |
| `values.yaml` | The default settings you can override with `--set` or `-f`. |
| `templates/` | The Deployment and Service the chart creates. |
""")
    write(os.path.join(f, "charts", "bookstore-web", "templates"), """# Chart templates

| File | What it does |
|---|---|
| `deployment.yaml` | The web Deployment, filled in from `values.yaml`. |
| `service.yaml` | The Service in front of it. |
""")
    write(os.path.join(f, "kustomize"), """# Kustomize

| Folder | What it is |
|---|---|
| [`base/`](base/) | The catalog app's base. In task 2.7 you build a `prod` overlay on top of it. |
""")
    write(os.path.join(f, "kustomize", "base"), """# Kustomize base

The starting point for task 2.7. The task copies it into `~/ckad-lab-out/2.7/base`; your `prod` overlay goes next to it.

| File | What it does |
|---|---|
| `kustomization.yaml` | Lists the resources in the base. |
| `deployment.yaml` | The catalog Deployment. |
| `service.yaml` | The catalog Service. |
""")

# ------------------------------------------------------------------ tools/
def tools():
    write("tools", """# Tools (for maintainers)

Learners never need this folder.

| File or folder | What it does |
|---|---|
| [`confidence-lab-src/`](confidence-lab-src/) | The source of every CKAD task: wording, hints, solutions, setup and checks. |
| `build_killercoda.py` | Turns the generated lab into the Killercoda scenarios in `ckad/`. |
| `make_readmes.py` | Writes the README in every folder (this one too). |
| `test_local.sh` | The test used before publishing: setup, check fails, solve, check passes, for every task. |

## Rebuild after changing a task

`local/ckad` is the full generated lab. The Killercoda labs are built from it.

```bash
cd tools/confidence-lab-src
python3 gen.py && python3 mock.py          # writes lab/tasks and lab/mock here
cd ../..
cp -r tools/confidence-lab-src/lab/tasks tools/confidence-lab-src/lab/mock local/ckad/
rm -rf tools/confidence-lab-src/lab
python3 tools/build_killercoda.py local/ckad .   # rebuilds the Killercoda labs in ckad/
python3 tools/make_readmes.py                    # refreshes every README
```

""")
    write(os.path.join("tools", "confidence-lab-src"), """# CKAD task source

Every task is defined once here, in Python, and the lab is generated from it.

| File | What it does |
|---|---|
| `tasks_a.py` | Stages 1-3 (Build, Release, Secure): wording, the apartment picture, hints, setup, solution steps, checks. |
| `tasks_b.py` | Stages 4-6 (Network, Observe, Break and fix). |
| `mock.py` | The 60-minute mock: setup, tasks, solutions and grader. |
| `gen.py` | Generates `lab/tasks/<id>/` (task.md, hints.md, solution.md, setup.sh, check.sh, solve.sh). |
| `mkpdf.py` | Builds the printable guide PDF. |

See `../README.md` for the full rebuild steps.
""")

killercoda()
local()
tools()
n = sum(1 for d, _, f in os.walk(ROOT) if ".git" not in d and "README.md" in f)
m = sum(1 for d, _, f in os.walk(ROOT) if ".git" not in d)
print(f"{n} of {m} folders have a README")

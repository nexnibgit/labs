#!/usr/bin/env python3
"""Generate the CKAD confidence lab task folders from tasks_a.py / tasks_b.py."""
import os, sys, stat, re, textwrap
sys.path.insert(0, os.path.dirname(__file__))
from tasks_a import T as TA
from tasks_b import T as TB
TASKS = TA + TB
LAB = os.path.join(os.path.dirname(__file__), "lab")

HEAD = '''#!/usr/bin/env bash
# {what} for task {id}: {title}. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${{LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
'''

def to_script(code):
    """Solution code as shown to a person -> code run by solve.sh."""
    c = code.replace("~/ckad-lab-out", '"$OUT"').replace("--name ckad", '--name "$(kind_cluster)"')
    c = c.replace('""$OUT"/', '"$OUT/')
    return c

def w(path, text, exe=False):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        f.write(text)
    if exe:
        os.chmod(path, 0o755)

def gen_task(t):
    d = os.path.join(LAB, "tasks", t["id"])
    goal = t.get("goal", 6)
    # task.md
    md = [f'# Task {t["id"]}: {t["title"]}', "",
          f'**The apartment picture.** {t["room"]}', "",
          f'**Goal time: {goal} minutes.**', "",
          "## Task", "", t["task"], "",
          f'When you are done: `./lab.sh check {t["id"]}`   Stuck? `./lab.sh hint {t["id"]}`', ""]
    w(os.path.join(d, "task.md"), "\n".join(md))
    hs = [f'# Hints for task {t["id"]}', ""] + [f"{i}. {h}" for i, h in enumerate(t["hints"], 1)] + \
         ["", f'Still stuck? `./lab.sh solution {t["id"]}` shows the full answer.', ""]
    w(os.path.join(d, "hints.md"), "\n".join(hs))
    sol = [f'# Solution for task {t["id"]}: {t["title"]}', ""]
    for i, (txt, code) in enumerate(t["steps"], 1):
        sol += [f"**Step {i}.** {txt}", "", "```bash", code.rstrip(), "```", ""]
    sol += [f'Then grade it: `./lab.sh check {t["id"]}`. To practise again from scratch: `./lab.sh start {t["id"]}`.', ""]
    w(os.path.join(d, "solution.md"), "\n".join(sol))
    # setup.sh
    w(os.path.join(d, "setup.sh"), HEAD.format(what="Setup", **t) + t["setup"].rstrip() + "\n", True)
    # solve.sh
    body = "\n\n".join(f"# Step {i}: {re.sub(r'[`*]', '', txt)}\n{to_script(code).rstrip()}" for i, (txt, code) in enumerate(t["steps"], 1))
    w(os.path.join(d, "solve.sh"), HEAD.format(what="Official solution", **t) + 'cd "$LAB_DIR"\n\n' + body + "\n", True)
    # check.sh
    fn, calls = [], []
    for i, (kind, label, expr) in enumerate(t["checks"], 1):
        fn.append(f"c{i}() {{\n  {expr.strip()}\n}}")
        calls.append(f'{kind} {sh_quote(label)} c{i}')
    w(os.path.join(d, "check.sh"), HEAD.format(what="Grader", **t) + "\n".join(fn) + "\n\n" + "\n".join(calls) +
      f'\nfinish {t["id"]} {goal}\n', True)

def sh_quote(s):
    return "'" + s.replace("'", "'\\''") + "'"

def main():
    import shutil
    shutil.rmtree(os.path.join(LAB, "tasks"), ignore_errors=True)
    for t in TASKS:
        gen_task(t)
    print(f"generated {len(TASKS)} tasks")

if __name__ == "__main__":
    main()

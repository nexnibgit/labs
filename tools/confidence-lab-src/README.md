# CKAD task source

Every task is defined once here, in Python, and the lab is generated from it.

| File | What it does |
|---|---|
| `tasks_a.py` | Stages 1-3 (Build, Release, Secure): wording, the apartment picture, hints, setup, solution steps, checks. |
| `tasks_b.py` | Stages 4-6 (Network, Observe, Break and fix). |
| `mock.py` | The 60-minute mock: setup, tasks, solutions and grader. |
| `gen.py` | Generates `lab/tasks/<id>/` (task.md, hints.md, solution.md, setup.sh, check.sh, solve.sh). |
| `mkpdf.py` | Builds the printable guide PDF. |

See `../README.md` for the full rebuild steps.

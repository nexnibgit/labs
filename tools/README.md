# Tools (for maintainers)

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

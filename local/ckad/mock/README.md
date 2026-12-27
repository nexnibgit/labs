# 60-minute mock exam

Twelve tasks from all six stages, graded together. Pass mark: 66%.

```bash
./lab.sh mock start      # from the local/ckad folder: sets up every mock task
# open mock/MOCK.md, start a 60-minute timer, go
./lab.sh mock grade      # your score
```

Read [SOLUTIONS.md](SOLUTIONS.md) only after grading.

| File | What it does |
|---|---|
| `MOCK.md` | The 12 mock tasks. |
| `SOLUTIONS.md` | Answers to every mock task. |
| `setup.sh` | Builds the mock's starting state (`./lab.sh mock start`). |
| `grade.sh` | Grades the mock (`./lab.sh mock grade`). |
| `solve.sh` | Applies every official answer. Use it only to see the end state. |

# Task 5.4: Top: which Pod burns the most CPU?

**The apartment picture.** `kubectl top` is the **electricity meter** for each flat. The metrics-server reads the meters every few seconds.

**Goal time: 6 minutes.**

## Task

Namespace: `observe`

Find the Pod in namespace `observe` that uses the most CPU right now. Write it as `namespace/pod-name` into `~/ckad-lab-out/5.4-top.txt` (for example `observe/abc`).

When you are done: `./lab.sh check 5.4`   Stuck? `./lab.sh hint 5.4`

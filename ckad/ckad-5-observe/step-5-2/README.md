# Task 5.2: Logs: a crashed run and one container of many

This folder is one step of the Killercoda lab. Below is the page the learner sees.

## Files in this folder

| File | What it does |
|---|---|
| `background.sh` | Runs when the learner reaches this step: builds the starting state. |
| `foreground.sh` | Runs in the learner's terminal: waits until setup is done, then says Ready. |
| `text.md` | The task page shown on Killercoda (task, hints, solution). |
| `verify.sh` | Runs when the learner clicks Check. Passes only if every check is green. |

---

# Task 5.2: Logs: a crashed run and one container of many

**The apartment picture.** **Logs** are the **apartment's diary**. `--previous` reads the diary of the tenant who just moved out (the crashed run). `-c` picks which room's diary when the flat has several rooms.

**Goal time: 6 minutes.**

## Task

Namespace: `observe`

1. Pod `ledger` keeps crashing. Save the logs of its **last crashed run** into `~/ckad-lab-out/5.2-ledger.log`.
2. Pod `checkout` has two containers. Its `audit` container logs an order number. Write just that number into `~/ckad-lab-out/5.2-order.txt`.

When you are done, click **Check**. To see exactly which parts pass, run this:

```plain
ckad-check 5.2
```

<details><summary>Hints</summary>

1. `kubectl logs ledger -n observe --previous` (or `-p`). Wait until the Pod has restarted at least once.
2. `kubectl logs checkout -c audit -n observe`. `kubectl get pod checkout -o jsonpath='{.spec.containers[*].name}'` lists the container names.
3. Write the number with `echo 8812 > file`, or cut it out with `grep -o` and `cut`.

</details>

<details><summary>Solution (try first!)</summary>


**Step 1.** The crashed run's diary.

```plain
kubectl -n observe get pod ledger      # RESTARTS should be 1 or more
kubectl -n observe logs ledger --previous > ~/ckad-lab-out/5.2-ledger.log
cat ~/ckad-lab-out/5.2-ledger.log
```

**Step 2.** One room's diary, then just the number.

```plain
kubectl -n observe logs checkout -c audit
kubectl -n observe logs checkout -c audit | grep -o 'order=[0-9]*' | cut -d= -f2 > ~/ckad-lab-out/5.2-order.txt
cat ~/ckad-lab-out/5.2-order.txt
```

</details>

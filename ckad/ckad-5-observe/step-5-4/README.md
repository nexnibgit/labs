# Task 5.4: Top: which Pod burns the most CPU?

This folder is one step of the Killercoda lab. Below is the page the learner sees.

## Files in this folder

| File | What it does |
|---|---|
| `background.sh` | Runs when the learner reaches this step: builds the starting state. |
| `foreground.sh` | Runs in the learner's terminal: waits until setup is done, then says Ready. |
| `text.md` | The task page shown on Killercoda (task, hints, solution). |
| `verify.sh` | Runs when the learner clicks Check. Passes only if every check is green. |

---

# Task 5.4: Top: which Pod burns the most CPU?

**The apartment picture.** `kubectl top` is the **electricity meter** for each flat. The metrics-server reads the meters every few seconds.

**Goal time: 6 minutes.**

## Task

Namespace: `observe`

Find the Pod in namespace `observe` that uses the most CPU right now. Write it as `namespace/pod-name` into `~/ckad-lab-out/5.4-top.txt` (for example `observe/abc`).

When you are done, click **Check**. To see exactly which parts pass, run this:

```plain
ckad-check 5.4
```

<details><summary>Hints</summary>

1. `kubectl top pod -n observe --sort-by=cpu`
2. If it says *metrics not available yet*, wait a minute: metrics-server has just been installed.
3. Write the answer with `echo observe/NAME > ~/ckad-lab-out/5.4-top.txt`.

</details>

<details><summary>Solution (try first!)</summary>


**Step 1.** Read the meters, sorted.

```plain
kubectl top pod -n observe --sort-by=cpu
```

**Step 2.** Write the top one.

```plain
P=$(kubectl top pod -n observe --sort-by=cpu --no-headers | head -1 | awk '{print $1}')
echo "observe/$P" > ~/ckad-lab-out/5.4-top.txt
cat ~/ckad-lab-out/5.4-top.txt
```

</details>

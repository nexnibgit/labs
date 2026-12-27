# Task 6.6: Fix: Pods Running but never Ready

This folder is one step of the Killercoda lab. Below is the page the learner sees.

## Files in this folder

| File | What it does |
|---|---|
| `background.sh` | Runs when the learner reaches this step: builds the starting state. |
| `foreground.sh` | Runs in the learner's terminal: waits until setup is done, then says Ready. |
| `text.md` | The task page shown on Killercoda (task, hints, solution). |
| `verify.sh` | Runs when the learner clicks Check. Passes only if every check is green. |

---

# Task 6.6: Fix: Pods Running but never Ready

**The apartment picture.** The manager **knocks on the wrong door** (port 8080) to ask "open for visitors?". Nobody answers there, so the flat is never marked ready and the front desk sends no calls, even though the tenant is home.

**Goal time: 6 minutes.**

## Task

Namespace: `fix`

The Pods of Deployment `front` are `Running` but show `0/1` Ready, and Service `front` has no endpoints. Fix the Deployment. Keep a readiness probe (don't remove it).

When you are done, click **Check**. To see exactly which parts pass, run this:

```plain
ckad-check 6.6
```

<details><summary>Hints</summary>

1. `kubectl describe pod -l app=front -n fix`: the events say *Readiness probe failed* and show the URL it tried.
2. nginx listens on port 80.
3. `kubectl edit deploy front -n fix`, or a `kubectl patch` with JSON patch on `/spec/template/spec/containers/0/readinessProbe/httpGet/port`.

</details>

<details><summary>Solution (try first!)</summary>


**Step 1.** See why it's not ready.

```plain
kubectl -n fix get pods -l app=front
kubectl -n fix describe pod -l app=front | grep -i readiness
```

**Step 2.** Point the probe at the right door.

```plain
kubectl -n fix patch deploy front --type=json -p '[{"op":"replace","path":"/spec/template/spec/containers/0/readinessProbe/httpGet/port","value":80}]'
kubectl -n fix rollout status deploy/front
```

</details>

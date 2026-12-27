# Task 5.1: Readiness and liveness probes

This folder is one step of the Killercoda lab. Below is the page the learner sees.

## Files in this folder

| File | What it does |
|---|---|
| `background.sh` | Runs when the learner reaches this step: builds the starting state. |
| `foreground.sh` | Runs in the learner's terminal: waits until setup is done, then says Ready. |
| `text.md` | The task page shown on Killercoda (task, hints, solution). |
| `verify.sh` | Runs when the learner clicks Check. Passes only if every check is green. |

---

# Task 5.1: Readiness and liveness probes

**The apartment picture.** **Probes** are the **manager knocking on the door**. Readiness: "are you open for visitors?" (if not, the front desk stops sending calls). Liveness: "are you still alive in there?" (if not, the flat is cleared and restarted).

**Goal time: 6 minutes.**

## Task

Namespace: `observe`

Add probes to container `web` of Deployment `shelf-web`:

- readiness probe: HTTP GET on path `/`, port `80`, first check after `5` seconds, then every `5` seconds
- liveness probe: TCP check on port `80`, every `10` seconds, restart after `3` failures

When you are done, click **Check**. To see exactly which parts pass, run this:

```plain
ckad-check 5.1
```

<details><summary>Hints</summary>

1. `kubectl edit deploy shelf-web -n observe`, then add `readinessProbe:` and `livenessProbe:` at the same level as `image:`.
2. Fields: `httpGet: {path: /, port: 80}`, `tcpSocket: {port: 80}`, `initialDelaySeconds`, `periodSeconds`, `failureThreshold`.
3. Docs page: "Configure Liveness, Readiness and Startup Probes".

</details>

<details><summary>Solution (try first!)</summary>


**Step 1.** In the exam you would `kubectl edit` and type the probes under the container. This patch adds the same thing:

```plain
kubectl -n observe patch deploy shelf-web -p '
spec:
  template:
    spec:
      containers:
      - name: web
        readinessProbe:
          httpGet:
            path: /
            port: 80
          initialDelaySeconds: 5
          periodSeconds: 5
        livenessProbe:
          tcpSocket:
            port: 80
          periodSeconds: 10
          failureThreshold: 3
'
```

**Step 2.** Prove it.

```plain
kubectl -n observe rollout status deploy/shelf-web
kubectl -n observe describe deploy shelf-web | grep -E 'Liveness|Readiness'
```

</details>

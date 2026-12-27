# Task 4.4: NetworkPolicy: only the API may reach the database

This folder is one step of the Killercoda lab. Below is the page the learner sees.

## Files in this folder

| File | What it does |
|---|---|
| `background.sh` | Runs when the learner reaches this step: builds the starting state. |
| `foreground.sh` | Runs in the learner's terminal: waits until setup is done, then says Ready. |
| `text.md` | The task page shown on Killercoda (task, hints, solution). |
| `verify.sh` | Runs when the learner clicks Check. Passes only if every check is green. |

---

# Task 4.4: NetworkPolicy: only the API may reach the database

**The apartment picture.** A **NetworkPolicy** is the **security list at an apartment door**. As soon as a door has a list, only visitors on the list get in. Here: only flats labelled `app=api` may knock on the database door 6379.

**Goal time: 6 minutes.**

## Task

Namespace: `net`

Pods `db` (label `app=db`, Redis on port 6379), `api` (label `app=api`) and `stranger` (label `app=stranger`) are running.

Create a NetworkPolicy `db-allow-api` so that Pods with label `app=db` accept incoming traffic **only** from Pods with label `app=api` in the same namespace, and only on TCP port `6379`. All other incoming traffic to `db` must be blocked.

When you are done, click **Check**. To see exactly which parts pass, run this:

```plain
ckad-check 4.4
```

<details><summary>Hints</summary>

1. `podSelector` (top level) = which doors get the list. `ingress.from.podSelector` = who is on the list.
2. `policyTypes: [Ingress]`. Once a Pod is selected by any Ingress policy, everything not listed is blocked.
3. Docs page "Network Policies" has a full example to copy.
4. Test: `kubectl -n net exec api -- sh -c 'printf "PING\r\n" | nc -w 2 db 6379'` should print `+PONG`; the same from `stranger` should hang and fail.

</details>

<details><summary>Solution (try first!)</summary>


**Step 1.** The list on the db door: only app=api, only TCP 6379.

```plain
kubectl apply -f - <<'EOF'
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: db-allow-api
  namespace: net
spec:
  podSelector:
    matchLabels:
      app: db
  policyTypes: ["Ingress"]
  ingress:
  - from:
    - podSelector:
        matchLabels:
          app: api
    ports:
    - protocol: TCP
      port: 6379
EOF
```

**Step 2.** Prove it: api gets +PONG, stranger times out.

```plain
kubectl -n net exec api -- sh -c 'printf "PING\r\n" | nc -w 2 db 6379'
kubectl -n net exec stranger -- sh -c 'printf "PING\r\n" | nc -w 2 db 6379' || echo "blocked, as wanted"
```

</details>

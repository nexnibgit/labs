# Task 6.5: Fix: a NetworkPolicy that blocks the client

This folder is one step of the Killercoda lab. Below is the page the learner sees.

## Files in this folder

| File | What it does |
|---|---|
| `background.sh` | Runs when the learner reaches this step: builds the starting state. |
| `foreground.sh` | Runs in the learner's terminal: waits until setup is done, then says Ready. |
| `text.md` | The task page shown on Killercoda (task, hints, solution). |
| `verify.sh` | Runs when the learner clicks Check. Passes only if every check is green. |

---

# Task 6.5: Fix: a NetworkPolicy that blocks the client

**The apartment picture.** Someone put a **strict security list** on every door in the wing: only `role=admin` may visit. The client flat now can't reach the web flat. Don't tear the list down: **add the client to the web door's list**.

**Goal time: 6 minutes.**

## Task

Namespace: `fix-net`

Pod `client` (label `app=client`) can't reach Service `web` (Pods with label `app=web`, port 80) because of the NetworkPolicy `lockdown`.

Allow `client` to reach `web` on TCP port 80. **Don't** delete or change `lockdown`, don't change any Pod labels, and don't open anything else.

When you are done, click **Check**. To see exactly which parts pass, run this:

```plain
ckad-check 6.5
```

<details><summary>Hints</summary>

1. `kubectl describe netpol lockdown -n fix-net`: what does it select, and who is allowed?
2. NetworkPolicies add up: a new policy that allows more is enough. Nothing ever blocks what another policy allows.
3. New policy: `podSelector: {matchLabels: {app: web}}`, ingress from `podSelector: {matchLabels: {app: client}}`, port 80.
4. Test: `kubectl -n fix-net exec client -- wget -qO- -T 3 http://web`

</details>

<details><summary>Solution (try first!)</summary>


**Step 1.** See what's blocking.

```plain
kubectl -n fix-net describe netpol lockdown
```

**Step 2.** Add a policy that lets client in, only to web, only on 80.

```plain
kubectl apply -f - <<'EOF'
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: allow-client-to-web
  namespace: fix-net
spec:
  podSelector:
    matchLabels:
      app: web
  policyTypes: ["Ingress"]
  ingress:
  - from:
    - podSelector:
        matchLabels:
          app: client
    ports:
    - protocol: TCP
      port: 80
EOF
```

**Step 3.** Prove it.

```plain
kubectl -n fix-net exec client -- wget -qO- -T 3 http://web | head -4
```

</details>

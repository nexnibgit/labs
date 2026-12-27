# Task 4.5: Default deny, then allow DNS

This folder is one step of the Killercoda lab. Below is the page the learner sees.

## Files in this folder

| File | What it does |
|---|---|
| `background.sh` | Runs when the learner reaches this step: builds the starting state. |
| `foreground.sh` | Runs in the learner's terminal: waits until setup is done, then says Ready. |
| `text.md` | The task page shown on Killercoda (task, hints, solution). |
| `verify.sh` | Runs when the learner clicks Check. Passes only if every check is green. |

---

# Task 4.5: Default deny, then allow DNS

**The apartment picture.** Lock **every door and window** in the wing (default deny), then open just one small hatch: the one to the **phone directory** (DNS on port 53), so residents can still look up names.

**Goal time: 6 minutes.**

## Task

Namespace: `locked` (already created)

1. Create a NetworkPolicy `default-deny` that blocks **all** incoming and outgoing traffic for **all** Pods in the namespace.
2. Create a NetworkPolicy `allow-dns` that allows all Pods in the namespace to send traffic to port `53` over **UDP and TCP** (any destination).

When you are done, click **Check**. To see exactly which parts pass, run this:

```plain
ckad-check 4.5
```

<details><summary>Hints</summary>

1. Empty `podSelector: {}` = every Pod in the namespace.
2. Deny all: list both `Ingress` and `Egress` in `policyTypes` and give no `ingress:` or `egress:` rules.
3. allow-dns: `policyTypes: [Egress]`, `egress: - ports: [{protocol: UDP, port: 53}, {protocol: TCP, port: 53}]`.

</details>

<details><summary>Solution (try first!)</summary>


**Step 1.** Lock everything, then open the DNS hatch.

```plain
kubectl apply -f - <<'EOF'
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: default-deny
  namespace: locked
spec:
  podSelector: {}
  policyTypes: ["Ingress", "Egress"]
---
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: allow-dns
  namespace: locked
spec:
  podSelector: {}
  policyTypes: ["Egress"]
  egress:
  - ports:
    - protocol: UDP
      port: 53
    - protocol: TCP
      port: 53
EOF
```

</details>

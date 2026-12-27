# Task 3.2: ServiceAccount and RBAC for the inventory app

This folder is one step of the Killercoda lab. Below is the page the learner sees.

## Files in this folder

| File | What it does |
|---|---|
| `background.sh` | Runs when the learner reaches this step: builds the starting state. |
| `foreground.sh` | Runs in the learner's terminal: waits until setup is done, then says Ready. |
| `text.md` | The task page shown on Killercoda (task, hints, solution). |
| `verify.sh` | Runs when the learner clicks Check. Passes only if every check is green. |

---

# Task 3.2: ServiceAccount and RBAC for the inventory app

**The apartment picture.** A **ServiceAccount** is the app's **resident badge**. **RBAC** decides which doors the badge opens: the Role lists the doors, the RoleBinding hands the key card to the badge.

**Goal time: 6 minutes.**

## Task

Namespace: `secure`

The Deployment `inventory` must be able to read Pods and their logs, and nothing else.

1. Create a ServiceAccount `inventory-sa`.
2. Create a Role `pod-reader` that allows `get`, `list`, `watch` on `pods`, and `get` on `pods/log`.
3. Bind the Role to the ServiceAccount with a RoleBinding named `inventory-reads`.
4. Make the Deployment `inventory` run as `inventory-sa`.

When you are done, click **Check**. To see exactly which parts pass, run this:

```plain
ckad-check 3.2
```

<details><summary>Hints</summary>

1. `kubectl create sa`, `kubectl create role ... --verb=get,list,watch --resource=pods`, `kubectl create rolebinding ... --role=... --serviceaccount=secure:inventory-sa`.
2. Two rules with different verbs: either add `pods/log` with `get,list,watch` too (allowed, but more than asked), or write the Role in YAML with two rules.
3. `kubectl set serviceaccount deploy/inventory inventory-sa -n secure`
4. Test: `kubectl auth can-i list pods -n secure --as=system:serviceaccount:secure:inventory-sa`

</details>

<details><summary>Solution (try first!)</summary>


**Step 1.** Badge, list of doors, key card.

```plain
kubectl -n secure create serviceaccount inventory-sa
kubectl apply -f - <<'EOF'
apiVersion: rbac.authorization.k8s.io/v1
kind: Role
metadata:
  name: pod-reader
  namespace: secure
rules:
- apiGroups: [""]
  resources: ["pods"]
  verbs: ["get", "list", "watch"]
- apiGroups: [""]
  resources: ["pods/log"]
  verbs: ["get"]
EOF
kubectl -n secure create rolebinding inventory-reads --role=pod-reader --serviceaccount=secure:inventory-sa
```

**Step 2.** Give the badge to the Deployment.

```plain
kubectl -n secure set serviceaccount deploy/inventory inventory-sa
```

**Step 3.** Prove it: yes, yes, no.

```plain
A=--as=system:serviceaccount:secure:inventory-sa
kubectl -n secure auth can-i list pods $A
kubectl -n secure auth can-i get pods/log $A
kubectl -n secure auth can-i delete pods $A
```

</details>

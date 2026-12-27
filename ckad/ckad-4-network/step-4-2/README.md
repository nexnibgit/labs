# Task 4.2: NodePort Service for the web front

This folder is one step of the Killercoda lab. Below is the page the learner sees.

## Files in this folder

| File | What it does |
|---|---|
| `background.sh` | Runs when the learner reaches this step: builds the starting state. |
| `foreground.sh` | Runs in the learner's terminal: waits until setup is done, then says Ready. |
| `text.md` | The task page shown on Killercoda (task, hints, solution). |
| `verify.sh` | Runs when the learner clicks Check. Passes only if every check is green. |

---

# Task 4.2: NodePort Service for the web front

**The apartment picture.** A **NodePort** opens the **same side door number on every building** (node), for example door 30080. Anyone outside who knows a building's address and that door number reaches the front desk.

**Goal time: 6 minutes.**

## Task

Namespace: `net`

Create a Service `web-np` of type `NodePort` for the Deployment `web` (label `app=web`, nginx on port 80): port `80`, target port `80`, node port `30080`.

When you are done, click **Check**. To see exactly which parts pass, run this:

```plain
ckad-check 4.2
```

<details><summary>Hints</summary>

1. `kubectl expose` has no `--node-port` flag. Generate YAML with `--dry-run=client -o yaml`, then add `nodePort: 30080` under the port.
2. Or `kubectl create service nodeport web-np --tcp=80:80 --node-port=30080` (but then fix the selector to `app: web`).
3. NodePorts must be in 30000-32767.

</details>

<details><summary>Solution (try first!)</summary>


**Step 1.** Write the Service with the fixed node port.

```plain
kubectl apply -f - <<'EOF'
apiVersion: v1
kind: Service
metadata:
  name: web-np
  namespace: net
spec:
  type: NodePort
  selector:
    app: web
  ports:
  - port: 80
    targetPort: 80
    nodePort: 30080
EOF
```

**Step 2.** Prove it: call a node's IP on 30080 from inside the cluster.

```plain
NODE=$(kubectl get nodes -o jsonpath='{.items[0].status.addresses[?(@.type=="InternalIP")].address}')
kubectl -n net run tmp --rm -i --restart=Never --image=busybox:1.36 -- wget -qO- http://$NODE:30080 | head -4
```

</details>

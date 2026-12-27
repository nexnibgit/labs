# Solution for task 4.2: NodePort Service for the web front

**Step 1.** Write the Service with the fixed node port.

```bash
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

```bash
NODE=$(kubectl get nodes -o jsonpath='{.items[0].status.addresses[?(@.type=="InternalIP")].address}')
kubectl -n net run tmp --rm -i --restart=Never --image=busybox:1.36 -- wget -qO- http://$NODE:30080 | head -4
```

Then grade it: `./lab.sh check 4.2`. To practise again from scratch: `./lab.sh start 4.2`.

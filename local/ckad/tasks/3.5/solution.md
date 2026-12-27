# Solution for task 3.5: Quota and default limits for a team

**Step 1.** Budget for the wing, then the default fuse.

```bash
kubectl -n team-books create quota books-quota --hard=pods=5,requests.cpu=1,requests.memory=1Gi,limits.cpu=2,limits.memory=2Gi
kubectl apply -f - <<'EOF'
apiVersion: v1
kind: LimitRange
metadata:
  name: books-limits
  namespace: team-books
spec:
  limits:
  - type: Container
    default:
      cpu: 200m
      memory: 256Mi
    defaultRequest:
      cpu: 100m
      memory: 128Mi
EOF
```

**Step 2.** A Pod with no resources now gets the defaults.

```bash
kubectl -n team-books run tester --image=nginx:1.27-alpine
kubectl -n team-books get pod tester -o jsonpath='{.spec.containers[0].resources}'; echo
kubectl -n team-books describe quota books-quota
```

Then grade it: `./lab.sh check 3.5`. To practise again from scratch: `./lab.sh start 3.5`.

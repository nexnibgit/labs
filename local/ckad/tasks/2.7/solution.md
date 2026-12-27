# Solution for task 2.7: Kustomize: a prod overlay for the catalog

**Step 1.** Write the overlay's list of changes.

```bash
mkdir -p ~/ckad-lab-out/2.7/overlays/prod
cat > ~/ckad-lab-out/2.7/overlays/prod/kustomization.yaml <<'EOF'
apiVersion: kustomize.config.k8s.io/v1beta1
kind: Kustomization
resources:
- ../../base
namespace: release
namePrefix: prod-
replicas:
- name: catalog
  count: 3
images:
- name: nginx
  newTag: 1.27-alpine
labels:
- pairs:
    env: prod
EOF
```

**Step 2.** Preview, then apply.

```bash
kubectl kustomize ~/ckad-lab-out/2.7/overlays/prod
kubectl apply -k ~/ckad-lab-out/2.7/overlays/prod
```

Then grade it: `./lab.sh check 2.7`. To practise again from scratch: `./lab.sh start 2.7`.

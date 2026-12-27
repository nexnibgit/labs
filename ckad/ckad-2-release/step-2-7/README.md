# Task 2.7: Kustomize: a prod overlay for the catalog

This folder is one step of the Killercoda lab. Below is the page the learner sees.

## Files in this folder

| File | What it does |
|---|---|
| `background.sh` | Runs when the learner reaches this step: builds the starting state. |
| `foreground.sh` | Runs in the learner's terminal: waits until setup is done, then says Ready. |
| `text.md` | The task page shown on Killercoda (task, hints, solution). |
| `verify.sh` | Runs when the learner clicks Check. Passes only if every check is green. |

---

# Task 2.7: Kustomize: a prod overlay for the catalog

**The apartment picture.** **Kustomize** keeps one **standard floor plan** (base) and a short **list of changes** for each building (overlay): "in the prod building, 3 apartments, newer paint, a prod sign on the door". The base file is never edited.

**Goal time: 6 minutes.**

## Task

Namespace: `release`

`~/ckad-lab-out/2.7/base` holds a Kustomize base (Deployment and Service named `catalog`).

Create an overlay in `~/ckad-lab-out/2.7/overlays/prod` that:

- uses the base, puts everything in namespace `release`, and adds the name prefix `prod-`
- sets the `catalog` Deployment to **3** replicas
- changes the `nginx` image tag to `1.27-alpine`
- adds the label `env=prod` to all resources

Apply the overlay. Don't edit the base files.

When you are done, click **Check**. To see exactly which parts pass, run this:

```plain
ckad-check 2.7
```

<details><summary>Hints</summary>

1. `kubectl kustomize DIR` prints what would be applied; `kubectl apply -k DIR` applies it.
2. In the overlay's `kustomization.yaml`: `resources: [../../base]`, `namespace:`, `namePrefix:`, `replicas:`, `images:`, `labels:`.
3. `replicas:` and `images:` refer to the ORIGINAL names (`catalog`, `nginx`), before the prefix.
4. Docs: search *kustomization* on kubernetes.io; the "Declarative Management with Kustomize" page has every field.

</details>

<details><summary>Solution (try first!)</summary>


**Step 1.** Write the overlay's list of changes.

```plain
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

```plain
kubectl kustomize ~/ckad-lab-out/2.7/overlays/prod
kubectl apply -k ~/ckad-lab-out/2.7/overlays/prod
```

</details>

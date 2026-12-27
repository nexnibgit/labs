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

When you are done: `./lab.sh check 2.7`   Stuck? `./lab.sh hint 2.7`

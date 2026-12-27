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

When you are done: `./lab.sh check 3.2`   Stuck? `./lab.sh hint 3.2`

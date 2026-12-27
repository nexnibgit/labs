# Task 3.3: A locked-down nginx Pod

**The apartment picture.** The **securityContext** is the **house rules** for an apartment: no master key (not root), no climbing to the landlord's floor (no privilege escalation), the walls can't be repainted (read-only filesystem), and the tool box is taken away (drop ALL capabilities).

**Goal time: 6 minutes.**

## Task

Namespace: `secure`

Create a Pod `safe-web`, image `nginxinc/nginx-unprivileged:1.27-alpine`, with:

- Pod level: run as user `101`, and refuse to run as root (`runAsNonRoot`)
- Container level: no privilege escalation, read-only root filesystem, drop **ALL** capabilities
- an `emptyDir` mounted at `/tmp` (nginx needs one writable folder)

The Pod must be `Running`.

When you are done: `./lab.sh check 3.3`   Stuck? `./lab.sh hint 3.3`

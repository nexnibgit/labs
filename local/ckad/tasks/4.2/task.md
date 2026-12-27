# Task 4.2: NodePort Service for the web front

**The apartment picture.** A **NodePort** opens the **same side door number on every building** (node), for example door 30080. Anyone outside who knows a building's address and that door number reaches the front desk.

**Goal time: 6 minutes.**

## Task

Namespace: `net`

Create a Service `web-np` of type `NodePort` for the Deployment `web` (label `app=web`, nginx on port 80): port `80`, target port `80`, node port `30080`.

When you are done: `./lab.sh check 4.2`   Stuck? `./lab.sh hint 4.2`

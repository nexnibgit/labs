# Task 4.1: ClusterIP Service for the API

**The apartment picture.** Apartments come and go, and each new one gets a new address (Pod IP). The **Service** is the **front desk with one fixed phone number**: callers dial the desk, and the desk forwards the call to any apartment with the right label.

**Goal time: 6 minutes.**

## Task

Namespace: `net`

The Deployment `api` (label `app=api`) answers HTTP on container port `5678`.

1. Expose it as a Service named `api`, type `ClusterIP`, on port `80`, forwarding to port `5678`.
2. From a temporary `busybox:1.36` Pod in the same namespace, request `http://api` and save the answer into `~/ckad-lab-out/4.1-curl.txt`.

When you are done: `./lab.sh check 4.1`   Stuck? `./lab.sh hint 4.1`

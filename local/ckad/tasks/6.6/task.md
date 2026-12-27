# Task 6.6: Fix: Pods Running but never Ready

**The apartment picture.** The manager **knocks on the wrong door** (port 8080) to ask "open for visitors?". Nobody answers there, so the flat is never marked ready and the front desk sends no calls, even though the tenant is home.

**Goal time: 6 minutes.**

## Task

Namespace: `fix`

The Pods of Deployment `front` are `Running` but show `0/1` Ready, and Service `front` has no endpoints. Fix the Deployment. Keep a readiness probe (don't remove it).

When you are done: `./lab.sh check 6.6`   Stuck? `./lab.sh hint 6.6`

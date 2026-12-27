# Task 5.1: Readiness and liveness probes

**The apartment picture.** **Probes** are the **manager knocking on the door**. Readiness: "are you open for visitors?" (if not, the front desk stops sending calls). Liveness: "are you still alive in there?" (if not, the flat is cleared and restarted).

**Goal time: 6 minutes.**

## Task

Namespace: `observe`

Add probes to container `web` of Deployment `shelf-web`:

- readiness probe: HTTP GET on path `/`, port `80`, first check after `5` seconds, then every `5` seconds
- liveness probe: TCP check on port `80`, every `10` seconds, restart after `3` failures

When you are done: `./lab.sh check 5.1`   Stuck? `./lab.sh hint 5.1`

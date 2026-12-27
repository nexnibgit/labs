# Task 2.3: Blue-green: switch all traffic to green

**The apartment picture.** Two identical buildings, **blue** and **green**. The front desk (Service) forwards calls to one of them. Switching the desk's list is the whole release: instant, and just as instant to switch back.

**Goal time: 6 minutes.**

## Task

Namespace: `release`

Deployments `shop-blue` (label `color=blue`) and `shop-green` (label `color=green`) both run behind Service `shop`, which currently sends all traffic to blue.

1. Switch Service `shop` so that it sends all traffic to green, in one step.
2. Scale `shop-blue` to 0 replicas. Don't delete it (you may need to switch back).

When you are done: `./lab.sh check 2.3`   Stuck? `./lab.sh hint 2.3`

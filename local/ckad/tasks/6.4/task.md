# Task 6.4: Fix: a Service with no endpoints

**The apartment picture.** The front desk has the **wrong name on its list** (selector) and the **wrong room number** (targetPort). Calls come in, but the desk can't find anyone to forward them to.

**Goal time: 6 minutes.**

## Task

Namespace: `fix`

`wget -qO- http://orders` from inside the namespace fails. The Deployment `orders` is fine and must **not** be changed.

Fix the Service `orders` so that the request returns `orders ok`.

When you are done: `./lab.sh check 6.4`   Stuck? `./lab.sh hint 6.4`

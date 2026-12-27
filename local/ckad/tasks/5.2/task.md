# Task 5.2: Logs: a crashed run and one container of many

**The apartment picture.** **Logs** are the **apartment's diary**. `--previous` reads the diary of the tenant who just moved out (the crashed run). `-c` picks which room's diary when the flat has several rooms.

**Goal time: 6 minutes.**

## Task

Namespace: `observe`

1. Pod `ledger` keeps crashing. Save the logs of its **last crashed run** into `~/ckad-lab-out/5.2-ledger.log`.
2. Pod `checkout` has two containers. Its `audit` container logs an order number. Write just that number into `~/ckad-lab-out/5.2-order.txt`.

When you are done: `./lab.sh check 5.2`   Stuck? `./lab.sh hint 5.2`

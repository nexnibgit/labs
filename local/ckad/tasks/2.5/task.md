# Task 2.5: Nightly CronJob, then run it now

**The apartment picture.** A **CronJob** is the **cleaning rota** pinned in the lobby: "every night at 02:30, someone cleans". Each night it sends a new one-off Job.

**Goal time: 6 minutes.**

## Task

Namespace: `release`

1. Create a CronJob named `nightly-report` that runs every day at **02:30**: image `busybox:1.36`, command `date; echo sales report done`.
   Keep **3** successful and **1** failed Job in history, never let two runs overlap, and restart failed containers in place (`OnFailure`).
2. Don't wait for tonight: create a Job named `report-now` from this CronJob, so it runs right away.

When you are done: `./lab.sh check 2.5`   Stuck? `./lab.sh hint 2.5`

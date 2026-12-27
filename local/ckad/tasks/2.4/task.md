# Task 2.4: One-off Job: count the books

**The apartment picture.** A **Job** is a **one-off repair visit**: the worker comes, does the job, and leaves. The building notes it as done (Completed) instead of restarting it forever.

**Goal time: 6 minutes.**

## Task

Namespace: `release`

Create a Job named `count-books`:

- image `busybox:1.36`, command `echo counted 42 books`
- it must complete **3** times, running at most **2** Pods at the same time
- give up after **2** retries (backoffLimit), and kill it if it runs longer than **60** seconds
- Pods must never be restarted in place (restartPolicy `Never`)

When you are done: `./lab.sh check 2.4`   Stuck? `./lab.sh hint 2.4`

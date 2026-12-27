# Task 3.1: ConfigMap and Secret into the API Pod

**The apartment picture.** A **ConfigMap** is the **notice board** in the lobby: anyone can read it. A **Secret** is the **locked mailbox**: the same idea, for passwords. The Pod can read them as env vars or as files.

**Goal time: 6 minutes.**

## Task

Namespace: `secure`

1. Create a ConfigMap `store-config` with `STORE_NAME=NexNib Books` and `CURRENCY=USD`.
2. Create a Secret `db-cred` with `user=bookadmin` and `password=Sh3lf-2026`.
3. Create a Pod `api`, image `busybox:1.36`, command `sleep 3600`, that:
   - gets **all** keys of `store-config` as environment variables
   - gets the env var `DB_PASSWORD` from key `password` of `db-cred`
   - mounts the Secret `db-cred` as files at `/etc/db`, read-only

When you are done: `./lab.sh check 3.1`   Stuck? `./lab.sh hint 3.1`

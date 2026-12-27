# Task 4.3: Ingress: one gate, two paths

**The apartment picture.** The **Ingress** is the **main gate of the whole estate**, with signs: visitors for `books.local/api` go to the API front desk, everyone else to the web front desk.

**Goal time: 6 minutes.**

## Task

Namespace: `net`

Services `books-api` and `books-web` (both on port 80) exist.

Create an Ingress named `bookstore` with ingress class `nginx` for host `books.local`:

- path `/api` (type `Prefix`) goes to Service `books-api` port `80`
- path `/` (type `Prefix`) goes to Service `books-web` port `80`

When you are done: `./lab.sh check 4.3`   Stuck? `./lab.sh hint 4.3`

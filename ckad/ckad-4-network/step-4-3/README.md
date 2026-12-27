# Task 4.3: Ingress: one gate, two paths

This folder is one step of the Killercoda lab. Below is the page the learner sees.

## Files in this folder

| File | What it does |
|---|---|
| `background.sh` | Runs when the learner reaches this step: builds the starting state. |
| `foreground.sh` | Runs in the learner's terminal: waits until setup is done, then says Ready. |
| `text.md` | The task page shown on Killercoda (task, hints, solution). |
| `verify.sh` | Runs when the learner clicks Check. Passes only if every check is green. |

---

# Task 4.3: Ingress: one gate, two paths

**The apartment picture.** The **Ingress** is the **main gate of the whole estate**, with signs: visitors for `books.local/api` go to the API front desk, everyone else to the web front desk.

**Goal time: 6 minutes.**

## Task

Namespace: `net`

Services `books-api` and `books-web` (both on port 80) exist.

Create an Ingress named `bookstore` with ingress class `nginx` for host `books.local`:

- path `/api` (type `Prefix`) goes to Service `books-api` port `80`
- path `/` (type `Prefix`) goes to Service `books-web` port `80`

When you are done, click **Check**. To see exactly which parts pass, run this:

```plain
ckad-check 4.3
```

<details><summary>Hints</summary>

1. `kubectl create ingress bookstore --class=nginx --rule='books.local/api*=books-api:80' --rule='books.local/*=books-web:80' -n net`
2. A `*` at the end of the path in `--rule` means `pathType: Prefix`; without it you get `Exact`.
3. The lab only creates the IngressClass. To really serve traffic, you would install an ingress controller; the check only needs the Ingress object.

</details>

<details><summary>Solution (try first!)</summary>


**Step 1.** One imperative line (the `*` makes it Prefix).

```plain
kubectl -n net create ingress bookstore --class=nginx \
  --rule='books.local/api*=books-api:80' \
  --rule='books.local/*=books-web:80'
```

**Step 2.** Prove it.

```plain
kubectl -n net describe ingress bookstore
```

</details>

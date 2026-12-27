# Solution for task 4.3: Ingress: one gate, two paths

**Step 1.** One imperative line (the `*` makes it Prefix).

```bash
kubectl -n net create ingress bookstore --class=nginx \
  --rule='books.local/api*=books-api:80' \
  --rule='books.local/*=books-web:80'
```

**Step 2.** Prove it.

```bash
kubectl -n net describe ingress bookstore
```

Then grade it: `./lab.sh check 4.3`. To practise again from scratch: `./lab.sh start 4.3`.

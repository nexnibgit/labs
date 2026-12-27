# Hints for task 4.3

1. `kubectl create ingress bookstore --class=nginx --rule='books.local/api*=books-api:80' --rule='books.local/*=books-web:80' -n net`
2. A `*` at the end of the path in `--rule` means `pathType: Prefix`; without it you get `Exact`.
3. The lab only creates the IngressClass. To really serve traffic, install ingress-nginx for kind (see README); the check only needs the Ingress object.

Still stuck? `./lab.sh solution 4.3` shows the full answer.

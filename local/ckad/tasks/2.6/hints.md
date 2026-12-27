# Hints for task 2.6

1. `helm show values files/charts/bookstore-web` shows the form you can fill in.
2. `helm install shelf files/charts/bookstore-web -n release --set replicaCount=2 --set image.tag=1.27-alpine`
3. Trap: `helm upgrade --set replicaCount=3` alone resets `image.tag` to the chart default. Add `--reuse-values`, or pass both values again.
4. `helm history shelf -n release` shows the revisions.

Still stuck? `./lab.sh solution 2.6` shows the full answer.

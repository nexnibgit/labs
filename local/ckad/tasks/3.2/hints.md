# Hints for task 3.2

1. `kubectl create sa`, `kubectl create role ... --verb=get,list,watch --resource=pods`, `kubectl create rolebinding ... --role=... --serviceaccount=secure:inventory-sa`.
2. Two rules with different verbs: either add `pods/log` with `get,list,watch` too (allowed, but more than asked), or write the Role in YAML with two rules.
3. `kubectl set serviceaccount deploy/inventory inventory-sa -n secure`
4. Test: `kubectl auth can-i list pods -n secure --as=system:serviceaccount:secure:inventory-sa`

Still stuck? `./lab.sh solution 3.2` shows the full answer.

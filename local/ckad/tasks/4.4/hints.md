# Hints for task 4.4

1. `podSelector` (top level) = which doors get the list. `ingress.from.podSelector` = who is on the list.
2. `policyTypes: [Ingress]`. Once a Pod is selected by any Ingress policy, everything not listed is blocked.
3. Docs page "Network Policies" has a full example to copy.
4. Test: `kubectl -n net exec api -- sh -c 'printf "PING\r\n" | nc -w 2 db 6379'` should print `+PONG`; the same from `stranger` should hang and fail.

Still stuck? `./lab.sh solution 4.4` shows the full answer.

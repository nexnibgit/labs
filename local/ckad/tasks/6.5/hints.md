# Hints for task 6.5

1. `kubectl describe netpol lockdown -n fix-net`: what does it select, and who is allowed?
2. NetworkPolicies add up: a new policy that allows more is enough. Nothing ever blocks what another policy allows.
3. New policy: `podSelector: {matchLabels: {app: web}}`, ingress from `podSelector: {matchLabels: {app: client}}`, port 80.
4. Test: `kubectl -n fix-net exec client -- wget -qO- -T 3 http://web`

Still stuck? `./lab.sh solution 6.5` shows the full answer.

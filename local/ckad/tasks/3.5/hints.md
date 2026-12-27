# Hints for task 3.5

1. `kubectl create quota books-quota --hard=pods=5,requests.cpu=1,requests.memory=1Gi,limits.cpu=2,limits.memory=2Gi -n team-books`
2. There's no `kubectl create limitrange`: copy the example from the docs page "Limit Ranges" (`type: Container`, `default:`, `defaultRequest:`).
3. Order matters: with a quota on cpu/memory, a Pod without resources is rejected unless the LimitRange exists first.
4. `kubectl describe quota -n team-books` shows Used vs Hard.

Still stuck? `./lab.sh solution 3.5` shows the full answer.

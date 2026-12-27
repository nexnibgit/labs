# Hints for task 4.1

1. `kubectl expose deploy api --name=api --port=80 --target-port=5678 -n net`
2. One-shot Pod: `kubectl run tmp --rm -i --restart=Never --image=busybox:1.36 -n net -- wget -qO- http://api`
3. Redirect with `> ~/ckad-lab-out/4.1-curl.txt` at the end of that line (it runs on your computer).
4. `kubectl get endpointslices -n net` shows the Pod IPs behind the Service. Empty = selector or port problem.

Still stuck? `./lab.sh solution 4.1` shows the full answer.

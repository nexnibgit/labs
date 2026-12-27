# Hints for task 6.4

1. `kubectl get endpointslices -n fix -l kubernetes.io/service-name=orders`: no addresses means the selector matches no Pods.
2. Compare `kubectl get svc orders -o yaml` (selector, targetPort) with `kubectl get pods --show-labels` and the container port.
3. There are two mistakes.
4. Test: `kubectl -n fix run t --rm -i --restart=Never --image=busybox:1.36 -- wget -qO- -T 3 http://orders`

Still stuck? `./lab.sh solution 6.4` shows the full answer.

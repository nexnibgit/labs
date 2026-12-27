# Hints for task 6.1

1. `kubectl get pods -n fix` shows `ErrImagePull` or `ImagePullBackOff`. Either is a correct answer.
2. `kubectl describe pod` shows the exact image it tried to pull. Look closely at the spelling.
3. `kubectl set image deploy/catalog CONTAINER=IMAGE -n fix`. The container name is in the Deployment.

Still stuck? `./lab.sh solution 6.1` shows the full answer.

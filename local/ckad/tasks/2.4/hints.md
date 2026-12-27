# Hints for task 2.4

1. `kubectl create job count-books --image=busybox:1.36 --dry-run=client -o yaml -- sh -c 'echo counted 42 books' > job.yaml`
2. Add under the Job's `spec:` (not the Pod's): `completions`, `parallelism`, `backoffLimit`, `activeDeadlineSeconds`.
3. `restartPolicy` lives in the Pod template spec.

Still stuck? `./lab.sh solution 2.4` shows the full answer.

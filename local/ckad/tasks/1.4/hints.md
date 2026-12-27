# Hints for task 1.4

1. There is no `kubectl create pvc`. Copy the PVC example from the docs page "Persistent Volumes" (search: *persistentvolumeclaim*).
2. In the Pod: `volumes: - name: data, persistentVolumeClaim: {claimName: books-data}` and a `volumeMount` at `/data`.
3. kind's `standard` class uses `WaitForFirstConsumer`: the claim stays `Pending` until a Pod uses it. That is normal.

Still stuck? `./lab.sh solution 1.4` shows the full answer.

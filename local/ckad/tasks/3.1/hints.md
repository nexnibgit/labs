# Hints for task 3.1

1. `kubectl create configmap store-config --from-literal=STORE_NAME='NexNib Books' --from-literal=CURRENCY=USD`
2. `kubectl create secret generic db-cred --from-literal=user=bookadmin --from-literal=password=Sh3lf-2026`
3. All keys at once: `envFrom: - configMapRef: {name: store-config}`. One key: `env: - name: DB_PASSWORD, valueFrom: secretKeyRef: {name: db-cred, key: password}`.
4. Volume: `secret: {secretName: db-cred}`, and the mount has `readOnly: true`.

Still stuck? `./lab.sh solution 3.1` shows the full answer.

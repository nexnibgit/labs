# Hints for task 4.2

1. `kubectl expose` has no `--node-port` flag. Generate YAML with `--dry-run=client -o yaml`, then add `nodePort: 30080` under the port.
2. Or `kubectl create service nodeport web-np --tcp=80:80 --node-port=30080` (but then fix the selector to `app: web`).
3. NodePorts must be in 30000-32767.

Still stuck? `./lab.sh solution 4.2` shows the full answer.

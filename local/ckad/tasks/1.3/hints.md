# Hints for task 1.3

1. `initContainers:` is a list next to `containers:`, with the same fields.
2. The init command: `["sh", "-c", "echo 'Welcome to NexNib Books' > /work/index.html"]`.
3. Same volume, different mountPath in each container: that is how the file appears where nginx looks for it.
4. Check: `kubectl -n build exec welcome -c web -- wget -qO- localhost`.

Still stuck? `./lab.sh solution 1.3` shows the full answer.

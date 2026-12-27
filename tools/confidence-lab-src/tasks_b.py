# Stage 4-6 task definitions.
T = []

ECHO_DEPLOY = r'''kubectl apply -f - >/dev/null <<EOF
apiVersion: apps/v1
kind: Deployment
metadata:
  name: {name}
  namespace: {ns}
spec:
  replicas: {replicas}
  selector:
    matchLabels: {{app: {label}}}
  template:
    metadata:
      labels: {{app: {label}}}
    spec:
      containers:
      - name: echo
        image: hashicorp/http-echo:1.0
        args: ["-listen=:5678", "-text={text}"]
        ports:
        - containerPort: 5678
EOF'''
def echo(name, ns, label, text, replicas=1):
    return ECHO_DEPLOY.format(name=name, ns=ns, label=label, text=text, replicas=replicas)

# ------------------------------------------------------------------ STAGE 4: NETWORK
T.append(dict(
id="4.1", title="ClusterIP Service for the API",
room="Apartments come and go, and each new one gets a new address (Pod IP). The **Service** is the **front desk with one fixed phone number**: callers dial the desk, and the desk forwards the call to any apartment with the right label.",
task=r'''Namespace: `net`

The Deployment `api` (label `app=api`) answers HTTP on container port `5678`.

1. Expose it as a Service named `api`, type `ClusterIP`, on port `80`, forwarding to port `5678`.
2. From a temporary `busybox:1.36` Pod in the same namespace, request `http://api` and save the answer into `~/ckad-lab-out/4.1-curl.txt`.''',
hints=[
"`kubectl expose deploy api --name=api --port=80 --target-port=5678 -n net`",
"One-shot Pod: `kubectl run tmp --rm -i --restart=Never --image=busybox:1.36 -n net -- wget -qO- http://api`",
"Redirect with `> ~/ckad-lab-out/4.1-curl.txt` at the end of that line (it runs on your Mac).",
"`kubectl get endpointslices -n net` shows the Pod IPs behind the Service. Empty = selector or port problem.",
],
setup=r'''keep_ns net
kubectl -n net delete deploy api --ignore-not-found --wait=true >/dev/null
kubectl -n net delete svc api --ignore-not-found >/dev/null
rm -f "$OUT/4.1-curl.txt"
''' + echo("api", "net", "api", "books api says hello", 2) + r'''
wait_deploy net api''',
steps=[
("Give the API a front desk.", r'''kubectl -n net expose deploy api --name=api --port=80 --target-port=5678'''),
("Call the desk from inside the cluster and save the answer.", r'''kubectl -n net run tmp --rm -i --restart=Never --image=busybox:1.36 -- wget -qO- http://api > ~/ckad-lab-out/4.1-curl.txt
cat ~/ckad-lab-out/4.1-curl.txt'''),
],
checks=[
("ok", "Service api is ClusterIP, port 80 -> 5678", r'''[ "$(jp net 'svc api' '{.spec.type}|{.spec.ports[0].port}|{.spec.ports[0].targetPort}')" = "ClusterIP|80|5678" ]'''),
("ok", "Service api selects app=api", r'''[ "$(jp net 'svc api' '{.spec.selector.app}')" = "api" ]'''),
("rt", "Service api has 2 endpoints", r'''[ "$(kubectl -n net get endpointslices -l kubernetes.io/service-name=api -o jsonpath='{range .items[*].endpoints[*]}{.addresses[0]} {end}' | wc -w | tr -d ' ')" = "2" ]'''),
("rt", "saved answer says 'books api says hello'", r'''filehas "$OUT/4.1-curl.txt" "books api says hello"'''),
]))

T.append(dict(
id="4.2", title="NodePort Service for the web front",
room="A **NodePort** opens the **same side door number on every building** (node), for example door 30080. Anyone outside who knows a building's address and that door number reaches the front desk.",
task=r'''Namespace: `net`

Create a Service `web-np` of type `NodePort` for the Deployment `web` (label `app=web`, nginx on port 80): port `80`, target port `80`, node port `30080`.''',
hints=[
"`kubectl expose` has no `--node-port` flag. Generate YAML with `--dry-run=client -o yaml`, then add `nodePort: 30080` under the port.",
"Or `kubectl create service nodeport web-np --tcp=80:80 --node-port=30080` (but then fix the selector to `app: web`).",
"NodePorts must be in 30000-32767.",
],
setup=r'''keep_ns net
kubectl -n net delete deploy web --ignore-not-found --wait=true >/dev/null
kubectl -n net delete svc web-np --ignore-not-found >/dev/null
kubectl -n net create deployment web --image=nginx:1.27-alpine --replicas=2 >/dev/null
wait_deploy net web''',
steps=[
("Write the Service with the fixed node port.", r'''kubectl apply -f - <<'EOF'
apiVersion: v1
kind: Service
metadata:
  name: web-np
  namespace: net
spec:
  type: NodePort
  selector:
    app: web
  ports:
  - port: 80
    targetPort: 80
    nodePort: 30080
EOF'''),
("Prove it: call a node's IP on 30080 from inside the cluster.", r'''NODE=$(kubectl get nodes -o jsonpath='{.items[0].status.addresses[?(@.type=="InternalIP")].address}')
kubectl -n net run tmp --rm -i --restart=Never --image=busybox:1.36 -- wget -qO- http://$NODE:30080 | head -4'''),
],
checks=[
("ok", "web-np is NodePort, port 80 -> 80", r'''[ "$(jp net 'svc web-np' '{.spec.type}|{.spec.ports[0].port}|{.spec.ports[0].targetPort}')" = "NodePort|80|80" ]'''),
("ok", "nodePort is 30080", r'''[ "$(jp net 'svc web-np' '{.spec.ports[0].nodePort}')" = "30080" ]'''),
("ok", "web-np selects app=web", r'''[ "$(jp net 'svc web-np' '{.spec.selector.app}')" = "web" ]'''),
("rt", "web-np has endpoints", r'''[ -n "$(kubectl -n net get endpointslices -l kubernetes.io/service-name=web-np -o jsonpath='{.items[*].endpoints[*].addresses[0]}')" ]'''),
]))

T.append(dict(
id="4.3", title="Ingress: one gate, two paths",
room="The **Ingress** is the **main gate of the whole estate**, with signs: visitors for `books.local/api` go to the API front desk, everyone else to the web front desk.",
task=r'''Namespace: `net`

Services `books-api` and `books-web` (both on port 80) exist.

Create an Ingress named `bookstore` with ingress class `nginx` for host `books.local`:

- path `/api` (type `Prefix`) goes to Service `books-api` port `80`
- path `/` (type `Prefix`) goes to Service `books-web` port `80`''',
hints=[
"`kubectl create ingress bookstore --class=nginx --rule='books.local/api*=books-api:80' --rule='books.local/*=books-web:80' -n net`",
"A `*` at the end of the path in `--rule` means `pathType: Prefix`; without it you get `Exact`.",
"The lab only creates the IngressClass. To really serve traffic, install ingress-nginx for kind (see README); the check only needs the Ingress object.",
],
setup=r'''keep_ns net
ensure_ingress_class
kubectl -n net delete ingress bookstore --ignore-not-found >/dev/null
kubectl -n net delete deploy books-api books-web --ignore-not-found --wait=true >/dev/null
kubectl -n net delete svc books-api books-web --ignore-not-found >/dev/null
''' + echo("books-api", "net", "books-api", "api") + "\n" + echo("books-web", "net", "books-web", "web") + r'''
kubectl -n net expose deploy books-api --port=80 --target-port=5678 >/dev/null
kubectl -n net expose deploy books-web --port=80 --target-port=5678 >/dev/null''',
steps=[
("One imperative line (the `*` makes it Prefix).", r'''kubectl -n net create ingress bookstore --class=nginx \
  --rule='books.local/api*=books-api:80' \
  --rule='books.local/*=books-web:80' '''),
("Prove it.", r'''kubectl -n net describe ingress bookstore'''),
],
checks=[
("ok", "class nginx, host books.local", r'''[ "$(jp net 'ingress bookstore' '{.spec.ingressClassName}|{.spec.rules[0].host}')" = "nginx|books.local" ]'''),
("ok", "/api (Prefix) -> books-api:80", r'''has "$(jp net 'ingress bookstore' '{range .spec.rules[0].http.paths[*]}{.path}={.pathType}={.backend.service.name}:{.backend.service.port.number} {end}')" "/api=Prefix=books-api:80"'''),
("ok", "/ (Prefix) -> books-web:80", r'''has " $(jp net 'ingress bookstore' '{range .spec.rules[0].http.paths[*]}{.path}={.pathType}={.backend.service.name}:{.backend.service.port.number} {end}')" " /=Prefix=books-web:80"'''),
]))

T.append(dict(
id="4.4", title="NetworkPolicy: only the API may reach the database",
room="A **NetworkPolicy** is the **security list at an apartment door**. As soon as a door has a list, only visitors on the list get in. Here: only flats labelled `app=api` may knock on the database door 6379.",
task=r'''Namespace: `net`

Pods `db` (label `app=db`, Redis on port 6379), `api` (label `app=api`) and `stranger` (label `app=stranger`) are running.

Create a NetworkPolicy `db-allow-api` so that Pods with label `app=db` accept incoming traffic **only** from Pods with label `app=api` in the same namespace, and only on TCP port `6379`. All other incoming traffic to `db` must be blocked.''',
hints=[
"`podSelector` (top level) = which doors get the list. `ingress.from.podSelector` = who is on the list.",
"`policyTypes: [Ingress]`. Once a Pod is selected by any Ingress policy, everything not listed is blocked.",
"Docs page \"Network Policies\" has a full example to copy.",
"Test: `kubectl -n net exec api -- sh -c 'printf \"PING\\r\\n\" | nc -w 2 db 6379'` should print `+PONG`; the same from `stranger` should hang and fail.",
],
setup=r'''keep_ns net
kubectl -n net delete netpol db-allow-api --ignore-not-found >/dev/null
kubectl -n net delete pod db api stranger --ignore-not-found --wait=true >/dev/null
kubectl -n net delete svc db --ignore-not-found >/dev/null
kubectl -n net run db --image=redis:7-alpine --labels=app=db --port=6379 >/dev/null
kubectl -n net expose pod db --port=6379 >/dev/null
kubectl -n net run api --image=busybox:1.36 --labels=app=api -- sleep 36000 >/dev/null
kubectl -n net run stranger --image=busybox:1.36 --labels=app=stranger -- sleep 36000 >/dev/null
wait_pod net db; wait_pod net api; wait_pod net stranger''',
steps=[
("The list on the db door: only app=api, only TCP 6379.", r'''kubectl apply -f - <<'EOF'
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: db-allow-api
  namespace: net
spec:
  podSelector:
    matchLabels:
      app: db
  policyTypes: ["Ingress"]
  ingress:
  - from:
    - podSelector:
        matchLabels:
          app: api
    ports:
    - protocol: TCP
      port: 6379
EOF'''),
("Prove it: api gets +PONG, stranger times out.", r'''kubectl -n net exec api -- sh -c 'printf "PING\r\n" | nc -w 2 db 6379'
kubectl -n net exec stranger -- sh -c 'printf "PING\r\n" | nc -w 2 db 6379' || echo "blocked, as wanted"'''),
],
checks=[
("ok", "policy selects app=db and is an Ingress policy", r'''[ "$(jp net 'netpol db-allow-api' '{.spec.podSelector.matchLabels.app}')" = "db" ] && has "$(jp net 'netpol db-allow-api' '{.spec.policyTypes}')" "Ingress"'''),
("ok", "only source is podSelector app=api (same namespace)", r'''[ "$(jp net 'netpol db-allow-api' '{.spec.ingress[*].from[*].podSelector.matchLabels.app}')" = "api" ] && [ -z "$(jp net 'netpol db-allow-api' '{.spec.ingress[*].from[*].namespaceSelector}{.spec.ingress[*].from[*].ipBlock}')" ]'''),
("ok", "only port TCP 6379", r'''[ "$(jp net 'netpol db-allow-api' '{.spec.ingress[*].ports[*].port}')" = "6379" ]'''),
("rt", "api reaches db (+PONG)", r'''kubectl -n net exec api -- sh -c 'printf "PING\r\n" | nc -w 3 db 6379' 2>/dev/null | grep -q PONG'''),
("info", "stranger is blocked (needs a kind network that enforces policies, kind v0.24+)", r'''! kubectl -n net exec stranger -- sh -c 'printf "PING\r\n" | nc -w 3 db 6379' 2>/dev/null | grep -q PONG'''),
]))

T.append(dict(
id="4.5", title="Default deny, then allow DNS",
room="Lock **every door and window** in the wing (default deny), then open just one small hatch: the one to the **phone directory** (DNS on port 53), so residents can still look up names.",
task=r'''Namespace: `locked` (already created)

1. Create a NetworkPolicy `default-deny` that blocks **all** incoming and outgoing traffic for **all** Pods in the namespace.
2. Create a NetworkPolicy `allow-dns` that allows all Pods in the namespace to send traffic to port `53` over **UDP and TCP** (any destination).''',
hints=[
"Empty `podSelector: {}` = every Pod in the namespace.",
"Deny all: list both `Ingress` and `Egress` in `policyTypes` and give no `ingress:` or `egress:` rules.",
"allow-dns: `policyTypes: [Egress]`, `egress: - ports: [{protocol: UDP, port: 53}, {protocol: TCP, port: 53}]`.",
],
setup=r'''fresh_ns locked''',
steps=[
("Lock everything, then open the DNS hatch.", r'''kubectl apply -f - <<'EOF'
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: default-deny
  namespace: locked
spec:
  podSelector: {}
  policyTypes: ["Ingress", "Egress"]
---
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: allow-dns
  namespace: locked
spec:
  podSelector: {}
  policyTypes: ["Egress"]
  egress:
  - ports:
    - protocol: UDP
      port: 53
    - protocol: TCP
      port: 53
EOF'''),
],
checks=[
("ok", "default-deny selects all Pods", r'''[ "$(jp locked 'netpol default-deny' '{.spec.podSelector}')" = "{}" ]'''),
("ok", "default-deny covers Ingress and Egress with no allow rules", r'''t="$(jp locked 'netpol default-deny' '{.spec.policyTypes}')"; has "$t" Ingress && has "$t" Egress && [ -z "$(jp locked 'netpol default-deny' '{.spec.ingress}{.spec.egress}')" ]'''),
("ok", "allow-dns selects all Pods, Egress", r'''[ "$(jp locked 'netpol allow-dns' '{.spec.podSelector}')" = "{}" ] && has "$(jp locked 'netpol allow-dns' '{.spec.policyTypes}')" "Egress"'''),
("ok", "allow-dns opens port 53 UDP and TCP", r'''p="$(jp locked 'netpol allow-dns' '{range .spec.egress[*].ports[*]}{.protocol}:{.port} {end}')"; has "$p" "UDP:53" && has "$p" "TCP:53"'''),
]))

# ------------------------------------------------------------------ STAGE 5: OBSERVE
T.append(dict(
id="5.1", title="Readiness and liveness probes",
room="**Probes** are the **manager knocking on the door**. Readiness: \"are you open for visitors?\" (if not, the front desk stops sending calls). Liveness: \"are you still alive in there?\" (if not, the flat is cleared and restarted).",
task=r'''Namespace: `observe`

Add probes to container `web` of Deployment `shelf-web`:

- readiness probe: HTTP GET on path `/`, port `80`, first check after `5` seconds, then every `5` seconds
- liveness probe: TCP check on port `80`, every `10` seconds, restart after `3` failures''',
hints=[
"`kubectl edit deploy shelf-web -n observe`, then add `readinessProbe:` and `livenessProbe:` at the same level as `image:`.",
"Fields: `httpGet: {path: /, port: 80}`, `tcpSocket: {port: 80}`, `initialDelaySeconds`, `periodSeconds`, `failureThreshold`.",
"Docs page: \"Configure Liveness, Readiness and Startup Probes\".",
],
setup=r'''keep_ns observe
kubectl -n observe delete deploy shelf-web --ignore-not-found --wait=true >/dev/null
kubectl -n observe create deployment shelf-web --image=nginx:1.27-alpine >/dev/null
kubectl -n observe patch deploy shelf-web --type=json -p '[{"op":"replace","path":"/spec/template/spec/containers/0/name","value":"web"}]' >/dev/null''',
steps=[
("In the exam you would `kubectl edit` and type the probes under the container. This patch adds the same thing:", r'''kubectl -n observe patch deploy shelf-web -p '
spec:
  template:
    spec:
      containers:
      - name: web
        readinessProbe:
          httpGet:
            path: /
            port: 80
          initialDelaySeconds: 5
          periodSeconds: 5
        livenessProbe:
          tcpSocket:
            port: 80
          periodSeconds: 10
          failureThreshold: 3
' '''),
("Prove it.", r'''kubectl -n observe rollout status deploy/shelf-web
kubectl -n observe describe deploy shelf-web | grep -E 'Liveness|Readiness' '''),
],
checks=[
("ok", "readiness: GET / on 80, delay 5, every 5s", r'''[ "$(jp observe 'deploy shelf-web' '{.spec.template.spec.containers[?(@.name=="web")].readinessProbe.httpGet.path}|{.spec.template.spec.containers[?(@.name=="web")].readinessProbe.httpGet.port}|{.spec.template.spec.containers[?(@.name=="web")].readinessProbe.initialDelaySeconds}|{.spec.template.spec.containers[?(@.name=="web")].readinessProbe.periodSeconds}')" = "/|80|5|5" ]'''),
("ok", "liveness: TCP 80, every 10s, 3 failures", r'''[ "$(jp observe 'deploy shelf-web' '{.spec.template.spec.containers[?(@.name=="web")].livenessProbe.tcpSocket.port}|{.spec.template.spec.containers[?(@.name=="web")].livenessProbe.periodSeconds}|{.spec.template.spec.containers[?(@.name=="web")].livenessProbe.failureThreshold}')" = "80|10|3" ]'''),
("rt", "shelf-web is ready", r'''[ "$(ready_count observe shelf-web)" = "1" ]'''),
]))

T.append(dict(
id="5.2", title="Logs: a crashed run and one container of many",
room="**Logs** are the **apartment's diary**. `--previous` reads the diary of the tenant who just moved out (the crashed run). `-c` picks which room's diary when the flat has several rooms.",
task=r'''Namespace: `observe`

1. Pod `ledger` keeps crashing. Save the logs of its **last crashed run** into `~/ckad-lab-out/5.2-ledger.log`.
2. Pod `checkout` has two containers. Its `audit` container logs an order number. Write just that number into `~/ckad-lab-out/5.2-order.txt`.''',
hints=[
"`kubectl logs ledger -n observe --previous` (or `-p`). Wait until the Pod has restarted at least once.",
"`kubectl logs checkout -c audit -n observe`. `kubectl get pod checkout -o jsonpath='{.spec.containers[*].name}'` lists the container names.",
"Write the number with `echo 8812 > file`, or cut it out with `grep -o` and `cut`.",
],
setup=r'''keep_ns observe
kubectl -n observe delete pod ledger checkout --ignore-not-found --wait=true >/dev/null
rm -f "$OUT/5.2-ledger.log" "$OUT/5.2-order.txt"
kubectl apply -f - >/dev/null <<'EOF'
apiVersion: v1
kind: Pod
metadata:
  name: ledger
  namespace: observe
spec:
  containers:
  - name: ledger
    image: busybox:1.36
    command: ["sh", "-c", "echo ledger starting; echo connecting to ledger-db:5432; sleep 3; echo 'ERROR ledger-db unreachable on port 5432'; exit 1"]
---
apiVersion: v1
kind: Pod
metadata:
  name: checkout
  namespace: observe
spec:
  containers:
  - name: web
    image: nginx:1.27-alpine
  - name: audit
    image: busybox:1.36
    command: ["sh", "-c", "echo 'AUDIT order=8812 status=PAID amount=49.90'; sleep 36000"]
EOF
if runtime_on; then say "Waiting for ledger's first crash..."; sleep 15; fi''',
steps=[
("The crashed run's diary.", r'''kubectl -n observe get pod ledger      # RESTARTS should be 1 or more
kubectl -n observe logs ledger --previous > ~/ckad-lab-out/5.2-ledger.log
cat ~/ckad-lab-out/5.2-ledger.log'''),
("One room's diary, then just the number.", r'''kubectl -n observe logs checkout -c audit
kubectl -n observe logs checkout -c audit | grep -o 'order=[0-9]*' | cut -d= -f2 > ~/ckad-lab-out/5.2-order.txt
cat ~/ckad-lab-out/5.2-order.txt'''),
],
checks=[
("rt", "ledger log file has the crash error", r'''filehas "$OUT/5.2-ledger.log" "ERROR ledger-db unreachable"'''),
("rt", "order file contains exactly 8812", r'''fileis "$OUT/5.2-order.txt" "8812"'''),
]))

T.append(dict(
id="5.3", title="Events: why is the Pod Pending?",
room="**Events** are the **building's incident book**. When a flat can't be placed, the scheduler writes why: \"no floor has 200 Gi of power free\".",
task=r'''Namespace: `observe`

Pod `big-order` stays `Pending`.

1. Find out why. Write the **reason** of the warning event (one word, as shown in the REASON column) into `~/ckad-lab-out/5.3-reason.txt`.
2. Fix it: re-create `big-order` (same name and image) with requests of `100m` CPU and `128Mi` memory so it runs.''',
hints=[
"`kubectl describe pod big-order -n observe` (look at Events at the bottom), or `kubectl get events -n observe --field-selector involvedObject.name=big-order`.",
"Most Pod fields can't be edited in place. `kubectl get pod big-order -o yaml > p.yaml`, edit, then `kubectl replace --force -f p.yaml`.",
],
setup=r'''keep_ns observe
kubectl -n observe delete pod big-order --ignore-not-found --wait=true >/dev/null
rm -f "$OUT/5.3-reason.txt"
kubectl apply -f - >/dev/null <<'EOF'
apiVersion: v1
kind: Pod
metadata:
  name: big-order
  namespace: observe
spec:
  containers:
  - name: app
    image: nginx:1.27-alpine
    resources:
      requests:
        cpu: 100m
        memory: 200Gi
EOF
sleep 3''',
steps=[
("Read the incident book.", r'''kubectl -n observe describe pod big-order | tail -5
kubectl -n observe get events --field-selector involvedObject.name=big-order -o jsonpath='{.items[-1].reason}' > ~/ckad-lab-out/5.3-reason.txt
cat ~/ckad-lab-out/5.3-reason.txt'''),
("Re-create it with a sane request. In the exam: dump the YAML, change `200Gi` to `128Mi` in vim, `kubectl replace --force -f`.", r'''kubectl -n observe get pod big-order -o yaml | sed 's/memory: 200Gi/memory: 128Mi/' | kubectl replace --force -f -'''),
],
checks=[
("ok", "reason file says FailedScheduling", r'''fileis "$OUT/5.3-reason.txt" "FailedScheduling"'''),
("ok", "big-order requests 100m CPU and 128Mi memory", r'''[ "$(jp observe 'pod big-order' '{.spec.containers[0].resources.requests.cpu}|{.spec.containers[0].resources.requests.memory}')" = "100m|128Mi" ]'''),
("ok", "still image nginx:1.27-alpine", r'''[ "$(jp observe 'pod big-order' '{.spec.containers[0].image}')" = "nginx:1.27-alpine" ]'''),
("rt", "big-order is Running", r'''[ "$(jp observe 'pod big-order' '{.status.phase}')" = "Running" ]'''),
]))

T.append(dict(
id="5.4", title="Top: which Pod burns the most CPU?",
room="`kubectl top` is the **electricity meter** for each flat. The metrics-server reads the meters every few seconds.",
task=r'''Namespace: `observe`

Find the Pod in namespace `observe` that uses the most CPU right now. Write it as `namespace/pod-name` into `~/ckad-lab-out/5.4-top.txt` (for example `observe/abc`).''',
hints=[
"`kubectl top pod -n observe --sort-by=cpu`",
"If it says *metrics not available yet*, wait a minute: metrics-server has just been installed.",
"Write the answer with `echo observe/NAME > ~/ckad-lab-out/5.4-top.txt`.",
],
setup=r'''keep_ns observe
ensure_metrics
kubectl -n observe delete pod meter-idle meter-busy meter-sleepy --ignore-not-found --wait=true >/dev/null
rm -f "$OUT/5.4-top.txt"
kubectl -n observe run meter-idle --image=busybox:1.36 -- sleep 36000 >/dev/null
kubectl -n observe run meter-sleepy --image=busybox:1.36 -- sh -c 'while true; do sleep 1; done' >/dev/null
kubectl apply -f - >/dev/null <<'EOF'
apiVersion: v1
kind: Pod
metadata:
  name: meter-busy
  namespace: observe
spec:
  containers:
  - name: spin
    image: busybox:1.36
    command: ["sh", "-c", "while true; do :; done"]
    resources:
      limits:
        cpu: 300m
EOF
say "Give metrics-server about 60 seconds before running kubectl top."''',
steps=[
("Read the meters, sorted.", r'''kubectl top pod -n observe --sort-by=cpu'''),
("Write the top one.", r'''P=$(kubectl top pod -n observe --sort-by=cpu --no-headers | head -1 | awk '{print $1}')
echo "observe/$P" > ~/ckad-lab-out/5.4-top.txt
cat ~/ckad-lab-out/5.4-top.txt'''),
],
checks=[
("rt", "answer is observe/meter-busy", r'''fileis "$OUT/5.4-top.txt" "observe/meter-busy"'''),
]))

T.append(dict(
id="5.5", title="Report: custom columns, filtered and sorted",
room="This is the **resident list** you pin on the board: just names and paint colours (images), only for the back-office flats, in alphabetical order.",
task=r'''Namespace: `observe`

Write a list of all Pods in namespace `observe` that have the label `tier=backend` into `~/ckad-lab-out/5.5-backend.txt`, with exactly two columns named `NAME` and `IMAGE` (the first container's image), sorted by Pod name.''',
hints=[
"`-l tier=backend` filters by label.",
"`-o custom-columns=NAME:.metadata.name,IMAGE:.spec.containers[0].image`",
"`--sort-by=.metadata.name`",
],
setup=r'''keep_ns observe
kubectl -n observe delete pod -l tier --ignore-not-found --wait=true >/dev/null
rm -f "$OUT/5.5-backend.txt"
kubectl -n observe run orders-db --image=redis:7-alpine --labels=tier=backend >/dev/null
kubectl -n observe run billing --image=busybox:1.36 --labels=tier=backend -- sleep 36000 >/dev/null
kubectl -n observe run auth --image=nginx:1.27-alpine --labels=tier=backend >/dev/null
kubectl -n observe run storefront --image=nginx:1.27-alpine --labels=tier=frontend >/dev/null''',
steps=[
("One line.", r'''kubectl -n observe get pods -l tier=backend --sort-by=.metadata.name \
  -o custom-columns=NAME:.metadata.name,IMAGE:.spec.containers[0].image > ~/ckad-lab-out/5.5-backend.txt
cat ~/ckad-lab-out/5.5-backend.txt'''),
],
checks=[
("ok", "header is NAME and IMAGE", r'''head -1 "$OUT/5.5-backend.txt" | grep -qE '^NAME +IMAGE *$' '''),
("ok", "rows are auth, billing, orders-db in that order, with images", r'''[ "$(sed 1d "$OUT/5.5-backend.txt" | awk '{print $1"="$2}' | tr '\n' ' ')" = "auth=nginx:1.27-alpine billing=busybox:1.36 orders-db=redis:7-alpine " ]'''),
("ok", "frontend Pod storefront is not listed", r'''! grep -q storefront "$OUT/5.5-backend.txt"'''),
]))

# ------------------------------------------------------------------ STAGE 6: FIX
T.append(dict(
id="6.1", title="Fix: ImagePullBackOff",
room="The building manager ordered furniture from a **catalogue number that doesn't exist** (a typo in the image name). The delivery keeps failing, so the flat stays empty.",
task=r'''Namespace: `fix`

The Deployment `catalog` has no running Pods.

1. Write the status shown for its Pods (the STATUS column) into `~/ckad-lab-out/6.1-status.txt`.
2. Fix the Deployment so both replicas are Ready. It is meant to run nginx `1.27-alpine`.''',
hints=[
"`kubectl get pods -n fix` shows `ErrImagePull` or `ImagePullBackOff`. Either is a correct answer.",
"`kubectl describe pod` shows the exact image it tried to pull. Look closely at the spelling.",
"`kubectl set image deploy/catalog CONTAINER=IMAGE -n fix`. The container name is in the Deployment.",
],
setup=r'''keep_ns fix
kubectl -n fix delete deploy catalog --ignore-not-found --wait=true >/dev/null
rm -f "$OUT/6.1-status.txt"
kubectl -n fix create deployment catalog --image=nginx:1.27-alpne --replicas=2 >/dev/null
if runtime_on; then sleep 10; fi''',
steps=[
("Look at the status and the exact error.", r'''kubectl -n fix get pods -l app=catalog
kubectl -n fix get pods -l app=catalog --no-headers | awk '{print $3}' | head -1 > ~/ckad-lab-out/6.1-status.txt
kubectl -n fix describe pod -l app=catalog | grep -A2 -i 'failed' | head -6'''),
("The image tag is misspelled (`alpne`). Fix it.", r'''kubectl -n fix set image deploy/catalog nginx=nginx:1.27-alpine
kubectl -n fix rollout status deploy/catalog'''),
],
checks=[
("rt", "status file says ErrImagePull or ImagePullBackOff", r'''grep -qE 'ErrImagePull|ImagePullBackOff' "$OUT/6.1-status.txt"'''),
("ok", "image is nginx:1.27-alpine", r'''[ "$(jp fix 'deploy catalog' '{.spec.template.spec.containers[0].image}')" = "nginx:1.27-alpine" ]'''),
("ok", "still 2 replicas", r'''[ "$(jp fix 'deploy catalog' '{.spec.replicas}')" = "2" ]'''),
("rt", "2 replicas Ready", r'''[ "$(ready_count fix catalog)" = "2" ]'''),
]))

T.append(dict(
id="6.2", title="Fix: CrashLoopBackOff",
room="The tenant moves in, **reads a missing note** (an env var), panics and leaves; the manager lets them back in, they leave again... The diary (logs) says exactly which note is missing.",
task=r'''Namespace: `fix`

The Deployment `worker` is in `CrashLoopBackOff`. Find out why from its logs and fix it.
The queue it needs is at `redis://queue:6379`. The Pod must stay Running.''',
hints=[
"`kubectl logs deploy/worker -n fix` (add `--previous` if the current run has just started).",
"The log names an environment variable. `kubectl set env deploy/worker NAME=VALUE -n fix`.",
],
setup=r'''keep_ns fix
kubectl -n fix delete deploy worker --ignore-not-found --wait=true >/dev/null
kubectl -n fix create deployment worker --image=busybox:1.36 -- sh -c 'if [ -z "$QUEUE_URL" ]; then echo "FATAL: env var QUEUE_URL is not set"; exit 1; fi; echo "worker connected to $QUEUE_URL"; sleep 36000' >/dev/null
if runtime_on; then sleep 10; fi''',
steps=[
("The diary tells you what's missing.", r'''kubectl -n fix get pods -l app=worker
kubectl -n fix logs deploy/worker'''),
("Give it the missing note.", r'''kubectl -n fix set env deploy/worker QUEUE_URL=redis://queue:6379
kubectl -n fix rollout status deploy/worker
kubectl -n fix logs deploy/worker'''),
],
checks=[
("ok", "QUEUE_URL is redis://queue:6379", r'''[ "$(jp fix 'deploy worker' '{.spec.template.spec.containers[0].env[?(@.name=="QUEUE_URL")].value}')" = "redis://queue:6379" ]'''),
("rt", "worker is ready", r'''[ "$(ready_count fix worker)" = "1" ]'''),
("rt", "log says worker connected", r'''kubectl -n fix logs deploy/worker | grep -q "worker connected"'''),
]))

T.append(dict(
id="6.3", title="Fix: OOMKilled",
room="The flat's **fuse is too small** for the tenant's appliances. Every time they switch everything on (the app needs about 150 Mi), the fuse blows (OOMKilled) and the flat restarts.",
task=r'''Namespace: `fix`

The Pods of Deployment `indexer` keep restarting.

1. Write the reason for the last termination into `~/ckad-lab-out/6.3-reason.txt`.
2. The app needs about 150Mi of memory. Fix the Deployment: memory request `128Mi`, memory limit `256Mi`.''',
hints=[
"`kubectl describe pod -l app=indexer -n fix`: look for `Last State: Terminated, Reason: ...`.",
"jsonpath: `.status.containerStatuses[0].lastState.terminated.reason`",
"`kubectl set resources deploy/indexer --requests=memory=128Mi --limits=memory=256Mi -n fix`",
],
setup=r'''keep_ns fix
kubectl -n fix delete deploy indexer --ignore-not-found --wait=true >/dev/null
rm -f "$OUT/6.3-reason.txt"
kubectl apply -f - >/dev/null <<'EOF'
apiVersion: apps/v1
kind: Deployment
metadata:
  name: indexer
  namespace: fix
spec:
  replicas: 1
  selector:
    matchLabels: {app: indexer}
  template:
    metadata:
      labels: {app: indexer}
    spec:
      containers:
      - name: indexer
        image: python:3.13-alpine
        command: ["python", "-c", "import time; data = b'x' * (150 * 1024 * 1024); print('index loaded', flush=True); time.sleep(36000)"]
        resources:
          requests:
            memory: 50Mi
          limits:
            memory: 100Mi
EOF
if runtime_on; then say "Waiting for the first OOM kill..."; sleep 25; fi''',
steps=[
("Find the reason.", r'''kubectl -n fix get pods -l app=indexer
kubectl -n fix get pod -l app=indexer -o jsonpath='{.items[0].status.containerStatuses[0].lastState.terminated.reason}' > ~/ckad-lab-out/6.3-reason.txt
cat ~/ckad-lab-out/6.3-reason.txt'''),
("Give it a bigger fuse.", r'''kubectl -n fix set resources deploy/indexer --requests=memory=128Mi --limits=memory=256Mi
kubectl -n fix rollout status deploy/indexer'''),
],
checks=[
("rt", "reason file says OOMKilled", r'''fileis "$OUT/6.3-reason.txt" "OOMKilled"'''),
("ok", "memory request 128Mi, limit 256Mi", r'''[ "$(jp fix 'deploy indexer' '{.spec.template.spec.containers[0].resources.requests.memory}|{.spec.template.spec.containers[0].resources.limits.memory}')" = "128Mi|256Mi" ]'''),
("rt", "indexer is ready", r'''[ "$(ready_count fix indexer)" = "1" ]'''),
]))

T.append(dict(
id="6.4", title="Fix: a Service with no endpoints",
room="The front desk has the **wrong name on its list** (selector) and the **wrong room number** (targetPort). Calls come in, but the desk can't find anyone to forward them to.",
task=r'''Namespace: `fix`

`wget -qO- http://orders` from inside the namespace fails. The Deployment `orders` is fine and must **not** be changed.

Fix the Service `orders` so that the request returns `orders ok`.''',
hints=[
"`kubectl get endpointslices -n fix -l kubernetes.io/service-name=orders`: no addresses means the selector matches no Pods.",
"Compare `kubectl get svc orders -o yaml` (selector, targetPort) with `kubectl get pods --show-labels` and the container port.",
"There are two mistakes.",
"Test: `kubectl -n fix run t --rm -i --restart=Never --image=busybox:1.36 -- wget -qO- -T 3 http://orders`",
],
setup=r'''keep_ns fix
kubectl -n fix delete deploy orders --ignore-not-found --wait=true >/dev/null
kubectl -n fix delete svc orders --ignore-not-found >/dev/null
''' + echo("orders", "fix", "orders-api", "orders ok", 2) + r'''
kubectl apply -f - >/dev/null <<'EOF'
apiVersion: v1
kind: Service
metadata:
  name: orders
  namespace: fix
spec:
  selector: {app: orders}
  ports:
  - port: 80
    targetPort: 8080
EOF''',
steps=[
("Compare what the desk looks for with what the Pods are.", r'''kubectl -n fix get svc orders -o jsonpath='{.spec.selector} {.spec.ports}'; echo
kubectl -n fix get pods -l app=orders-api --show-labels
kubectl -n fix get deploy orders -o jsonpath='{.spec.template.spec.containers[0].ports}'; echo'''),
("Fix both the selector and the target port.", r'''kubectl -n fix patch svc orders --type=json -p '[
  {"op":"replace","path":"/spec/selector","value":{"app":"orders-api"}},
  {"op":"replace","path":"/spec/ports/0/targetPort","value":5678}]' '''),
("Prove it.", r'''kubectl -n fix run t --rm -i --restart=Never --image=busybox:1.36 -- wget -qO- -T 3 http://orders'''),
],
checks=[
("ok", "selector is app=orders-api", r'''[ "$(jp fix 'svc orders' '{.spec.selector}')" = '{"app":"orders-api"}' ]'''),
("ok", "targetPort is 5678", r'''[ "$(jp fix 'svc orders' '{.spec.ports[0].targetPort}')" = "5678" ]'''),
("ok", "Deployment orders unchanged", r'''[ "$(jp fix 'deploy orders' '{.spec.template.metadata.labels.app}|{.spec.replicas}')" = "orders-api|2" ]'''),
("rt", "Service orders has endpoints", r'''[ -n "$(kubectl -n fix get endpointslices -l kubernetes.io/service-name=orders -o jsonpath='{.items[*].endpoints[*].addresses[0]}')" ]'''),
("rt", "http://orders answers 'orders ok'", r'''kubectl -n fix run chk-$$ --rm -i --restart=Never --image=busybox:1.36 -- wget -qO- -T 3 http://orders 2>/dev/null | grep -q "orders ok"'''),
]))

T.append(dict(
id="6.5", title="Fix: a NetworkPolicy that blocks the client",
room="Someone put a **strict security list** on every door in the wing: only `role=admin` may visit. The client flat now can't reach the web flat. Don't tear the list down: **add the client to the web door's list**.",
task=r'''Namespace: `fix-net`

Pod `client` (label `app=client`) can't reach Service `web` (Pods with label `app=web`, port 80) because of the NetworkPolicy `lockdown`.

Allow `client` to reach `web` on TCP port 80. **Don't** delete or change `lockdown`, don't change any Pod labels, and don't open anything else.''',
hints=[
"`kubectl describe netpol lockdown -n fix-net`: what does it select, and who is allowed?",
"NetworkPolicies add up: a new policy that allows more is enough. Nothing ever blocks what another policy allows.",
"New policy: `podSelector: {matchLabels: {app: web}}`, ingress from `podSelector: {matchLabels: {app: client}}`, port 80.",
"Test: `kubectl -n fix-net exec client -- wget -qO- -T 3 http://web`",
],
setup=r'''fresh_ns fix-net
kubectl -n fix-net run web --image=nginx:1.27-alpine --labels=app=web --port=80 >/dev/null
kubectl -n fix-net expose pod web --port=80 >/dev/null
kubectl -n fix-net run client --image=busybox:1.36 --labels=app=client -- sleep 36000 >/dev/null
kubectl apply -f - >/dev/null <<'EOF'
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: lockdown
  namespace: fix-net
spec:
  podSelector: {}
  policyTypes: ["Ingress"]
  ingress:
  - from:
    - podSelector:
        matchLabels:
          role: admin
EOF
wait_pod fix-net web; wait_pod fix-net client''',
steps=[
("See what's blocking.", r'''kubectl -n fix-net describe netpol lockdown'''),
("Add a policy that lets client in, only to web, only on 80.", r'''kubectl apply -f - <<'EOF'
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: allow-client-to-web
  namespace: fix-net
spec:
  podSelector:
    matchLabels:
      app: web
  policyTypes: ["Ingress"]
  ingress:
  - from:
    - podSelector:
        matchLabels:
          app: client
    ports:
    - protocol: TCP
      port: 80
EOF'''),
("Prove it.", r'''kubectl -n fix-net exec client -- wget -qO- -T 3 http://web | head -4'''),
],
checks=[
("ok", "lockdown still exists unchanged", r'''[ "$(jp fix-net 'netpol lockdown' '{.spec.podSelector}|{.spec.ingress[0].from[0].podSelector.matchLabels.role}')" = "{}|admin" ]'''),
("ok", "a policy lets app=client reach app=web on port 80", r'''kubectl -n fix-net get netpol -o jsonpath='{range .items[*]}{.spec.podSelector.matchLabels.app}|{.spec.ingress[*].from[*].podSelector.matchLabels.app}|{.spec.ingress[*].ports[*].port}{"\n"}{end}' | grep -qE '^web\|client\|80$' '''),
("ok", "Pod labels unchanged", r'''[ "$(jp fix-net 'pod web' '{.metadata.labels.app}')|$(jp fix-net 'pod client' '{.metadata.labels.app}')" = "web|client" ]'''),
("rt", "client reaches web", r'''kubectl -n fix-net exec client -- wget -qO- -T 3 http://web 2>/dev/null | grep -qi nginx'''),
]))

T.append(dict(
id="6.6", title="Fix: Pods Running but never Ready",
room="The manager **knocks on the wrong door** (port 8080) to ask \"open for visitors?\". Nobody answers there, so the flat is never marked ready and the front desk sends no calls, even though the tenant is home.",
task=r'''Namespace: `fix`

The Pods of Deployment `front` are `Running` but show `0/1` Ready, and Service `front` has no endpoints. Fix the Deployment. Keep a readiness probe (don't remove it).''',
hints=[
"`kubectl describe pod -l app=front -n fix`: the events say *Readiness probe failed* and show the URL it tried.",
"nginx listens on port 80.",
"`kubectl edit deploy front -n fix`, or a `kubectl patch` with JSON patch on `/spec/template/spec/containers/0/readinessProbe/httpGet/port`.",
],
setup=r'''keep_ns fix
kubectl -n fix delete deploy front --ignore-not-found --wait=true >/dev/null
kubectl -n fix delete svc front --ignore-not-found >/dev/null
kubectl apply -f - >/dev/null <<'EOF'
apiVersion: apps/v1
kind: Deployment
metadata:
  name: front
  namespace: fix
spec:
  replicas: 2
  selector:
    matchLabels: {app: front}
  template:
    metadata:
      labels: {app: front}
    spec:
      containers:
      - name: nginx
        image: nginx:1.27-alpine
        readinessProbe:
          httpGet:
            path: /
            port: 8080
          periodSeconds: 5
---
apiVersion: v1
kind: Service
metadata:
  name: front
  namespace: fix
spec:
  selector: {app: front}
  ports:
  - port: 80
EOF''',
steps=[
("See why it's not ready.", r'''kubectl -n fix get pods -l app=front
kubectl -n fix describe pod -l app=front | grep -i readiness'''),
("Point the probe at the right door.", r'''kubectl -n fix patch deploy front --type=json -p '[{"op":"replace","path":"/spec/template/spec/containers/0/readinessProbe/httpGet/port","value":80}]'
kubectl -n fix rollout status deploy/front'''),
],
checks=[
("ok", "readiness probe is still there and uses port 80", r'''[ "$(jp fix 'deploy front' '{.spec.template.spec.containers[0].readinessProbe.httpGet.port}')" = "80" ]'''),
("rt", "2 replicas Ready", r'''[ "$(ready_count fix front)" = "2" ]'''),
("rt", "Service front has endpoints", r'''[ -n "$(kubectl -n fix get endpointslices -l kubernetes.io/service-name=front -o jsonpath='{.items[*].endpoints[?(@.conditions.ready==true)].addresses[0]}')" ]'''),
]))

#!/usr/bin/env python3
"""Final mock: 12 tasks mixing all 6 stages, 60 minutes. Generates lab/mock/*."""
import os, re
from gen import w, to_script

SETUP = r'''#!/usr/bin/env bash
# Builds the starting state for the final mock. Safe to re-run: it deletes the mock namespaces first.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
say "Resetting mock namespaces..."
fresh_ns m-build m-release m-secure m-net m-fix m-observe
ensure_ingress_class
mkdir -p "$OUT/mock"; rm -f "$OUT/mock/"*

# M3: Deployment novels, 2 replicas on nginx 1.26
kubectl -n m-release create deployment novels --image=nginx:1.26-alpine --replicas=2 >/dev/null

# M5: properties file + Deployment ui
cat > "$OUT/mock/ui.properties" <<'EOF'
theme=dark
items.per.page=24
EOF
kubectl -n m-secure create deployment ui --image=nginx:1.27-alpine >/dev/null

# M8/M9/M10: the pay API
kubectl apply -f - >/dev/null <<'EOF'
apiVersion: apps/v1
kind: Deployment
metadata:
  name: pay
  namespace: m-net
spec:
  replicas: 2
  selector:
    matchLabels: {app: pay}
  template:
    metadata:
      labels: {app: pay}
    spec:
      containers:
      - name: echo
        image: hashicorp/http-echo:1.0
        args: ["-listen=:5678", "-text=pay ok"]
        ports:
        - containerPort: 5678
EOF

# M11: stock needs a ConfigMap that does not exist yet
kubectl apply -f - >/dev/null <<'EOF'
apiVersion: apps/v1
kind: Deployment
metadata:
  name: stock
  namespace: m-fix
spec:
  replicas: 1
  selector:
    matchLabels: {app: stock}
  template:
    metadata:
      labels: {app: stock}
    spec:
      containers:
      - name: stock
        image: busybox:1.36
        command: ["sh", "-c", "echo stock mode=$MODE; sleep 36000"]
        env:
        - name: MODE
          valueFrom:
            configMapKeyRef:
              name: stock-config
              key: MODE
EOF

# M12: tracker
kubectl -n m-observe create deployment tracker --image=busybox:1.36 -- sh -c 'touch /tmp/healthy; sleep 36000' >/dev/null
say "Mock ready. Output files go in $OUT/mock"
'''

TASKS = [
dict(n=1, w=5, stage="1 Build", title="Pod with labels",
task="Namespace `m-build`. Create a Pod `quick`, image `busybox:1.36`, command `sleep 3600`, with labels `app=quick` and `tier=tools`.",
steps=[r'''kubectl -n m-build run quick --image=busybox:1.36 --labels=app=quick,tier=tools -- sleep 3600'''],
check=[r'''[ "$(jp m-build 'pod quick' '{.spec.containers[0].image}|{.metadata.labels.app}|{.metadata.labels.tier}')" = "busybox:1.36|quick|tools" ]''',
       r'''has "$(jp m-build 'pod quick' '{.spec.containers[0].command}{.spec.containers[0].args}')" "3600"''']),
dict(n=2, w=9, stage="1 Build", title="Init container and shared volume",
task="Namespace `m-build`. Create a Pod `reader` with an `emptyDir` volume `data`. An init container `seed` (`busybox:1.36`) writes `chapter-1` into `/data/book.txt`. The main container `read` (`busybox:1.36`) runs `cat /data/book.txt && sleep 3600`. Both mount `data` at `/data`.",
steps=[r'''kubectl apply -f - <<'EOF'
apiVersion: v1
kind: Pod
metadata:
  name: reader
  namespace: m-build
spec:
  volumes:
  - name: data
    emptyDir: {}
  initContainers:
  - name: seed
    image: busybox:1.36
    command: ["sh", "-c", "echo chapter-1 > /data/book.txt"]
    volumeMounts:
    - name: data
      mountPath: /data
  containers:
  - name: read
    image: busybox:1.36
    command: ["sh", "-c", "cat /data/book.txt && sleep 3600"]
    volumeMounts:
    - name: data
      mountPath: /data
EOF'''],
check=[r'''[ "$(jp m-build 'pod reader' '{.spec.initContainers[0].name}|{.spec.containers[0].name}')" = "seed|read" ]''',
       r'''[ -n "$(jp m-build 'pod reader' '{.spec.volumes[?(@.name=="data")].emptyDir}')" ]''',
       r'''[ "$(jp m-build 'pod reader' '{.spec.initContainers[0].volumeMounts[0].mountPath}|{.spec.containers[0].volumeMounts[0].mountPath}')" = "/data|/data" ]''',
       r'''has "$(jp m-build 'pod reader' '{.spec.initContainers[0].command}{.spec.initContainers[0].args}')" "chapter-1"'''],
rt=[r'''kubectl -n m-build logs reader -c read | grep -q chapter-1''']),
dict(n=3, w=8, stage="2 Release", title="Rolling update with a change-cause",
task="Namespace `m-release`. Update Deployment `novels` to image `nginx:1.27-alpine`. During the update at most **2** extra Pods may be created and **0** may be unavailable. Set the annotation `kubernetes.io/change-cause` to `mock upgrade`.",
steps=[r'''kubectl -n m-release patch deploy novels -p '{"spec":{"strategy":{"rollingUpdate":{"maxSurge":2,"maxUnavailable":0}}}}'
kubectl -n m-release set image deploy/novels nginx=nginx:1.27-alpine
kubectl -n m-release annotate deploy novels kubernetes.io/change-cause="mock upgrade" --overwrite'''],
check=[r'''[ "$(jp m-release 'deploy novels' '{.spec.template.spec.containers[0].image}|{.spec.strategy.rollingUpdate.maxSurge}|{.spec.strategy.rollingUpdate.maxUnavailable}')" = "nginx:1.27-alpine|2|0" ]''',
       r'''[ "$(jp m-release 'deploy novels' '{.metadata.annotations.kubernetes\.io/change-cause}')" = "mock upgrade" ]''']),
dict(n=4, w=8, stage="2 Release", title="CronJob with a deadline",
task="Namespace `m-release`. Create a CronJob `cleanup` that runs every 10 minutes, image `busybox:1.36`, command `echo cleanup done`. Each Job must be stopped after **30** seconds, and only **1** successful Job is kept in history.",
steps=[r'''kubectl -n m-release create cronjob cleanup --image=busybox:1.36 --schedule='*/10 * * * *' --dry-run=client -o yaml -- sh -c 'echo cleanup done' > /tmp/cj.yaml
# in vim: add successfulJobsHistoryLimit: 1 under spec, activeDeadlineSeconds: 30 under jobTemplate.spec
kubectl apply -f - <<'EOF'
apiVersion: batch/v1
kind: CronJob
metadata:
  name: cleanup
  namespace: m-release
spec:
  schedule: "*/10 * * * *"
  successfulJobsHistoryLimit: 1
  jobTemplate:
    spec:
      activeDeadlineSeconds: 30
      template:
        spec:
          restartPolicy: OnFailure
          containers:
          - name: cleanup
            image: busybox:1.36
            command: ["sh", "-c", "echo cleanup done"]
EOF'''],
check=[r'''[ "$(jp m-release 'cronjob cleanup' '{.spec.schedule}|{.spec.successfulJobsHistoryLimit}|{.spec.jobTemplate.spec.activeDeadlineSeconds}')" = "*/10 * * * *|1|30" ]''',
       r'''[ "$(jp m-release 'cronjob cleanup' '{.spec.jobTemplate.spec.template.spec.containers[0].image}')" = "busybox:1.36" ]''',
       r'''has "$(jp m-release 'cronjob cleanup' '{.spec.jobTemplate.spec.template.spec.containers[0].command}{.spec.jobTemplate.spec.template.spec.containers[0].args}')" "cleanup done"''']),
dict(n=5, w=8, stage="3 Secure", title="ConfigMap from a file, mounted",
task="Namespace `m-secure`. Create a ConfigMap `ui-config` from the file `~/ckad-lab-out/mock/ui.properties` (the key must be `ui.properties`). Mount it into Deployment `ui` at `/etc/ui`.",
steps=[r'''cd ~/ckad-lab-out/mock
kubectl -n m-secure create configmap ui-config --from-file=ui.properties
kubectl -n m-secure patch deploy ui -p '
spec:
  template:
    spec:
      volumes:
      - name: ui-config
        configMap:
          name: ui-config
      containers:
      - name: nginx
        volumeMounts:
        - name: ui-config
          mountPath: /etc/ui
' '''],
check=[r'''has "$(jp m-secure 'cm ui-config' '{.data.ui\.properties}')" "theme=dark"''',
       r'''[ "$(jp m-secure 'deploy ui' '{.spec.template.spec.volumes[*].configMap.name}')" = "ui-config" ]''',
       r'''has "$(jp m-secure 'deploy ui' '{.spec.template.spec.containers[0].volumeMounts[*].mountPath}')" "/etc/ui"''']),
dict(n=6, w=9, stage="3 Secure", title="ServiceAccount that can read ConfigMaps",
task="Namespace `m-secure`. Create a ServiceAccount `auditor`, a Role `cm-viewer` that can `get` and `list` ConfigMaps, and a RoleBinding `auditor-cm` that gives the Role to the ServiceAccount.",
steps=[r'''kubectl -n m-secure create sa auditor
kubectl -n m-secure create role cm-viewer --verb=get,list --resource=configmaps
kubectl -n m-secure create rolebinding auditor-cm --role=cm-viewer --serviceaccount=m-secure:auditor'''],
check=[r'''[ "$(kubectl -n m-secure auth can-i list configmaps --as=system:serviceaccount:m-secure:auditor)" = yes ]''',
       r'''[ "$(kubectl -n m-secure auth can-i get configmaps --as=system:serviceaccount:m-secure:auditor)" = yes ]''',
       r'''[ "$(kubectl -n m-secure auth can-i delete configmaps --as=system:serviceaccount:m-secure:auditor 2>/dev/null)" = no ]''',
       r'''[ "$(jp m-secure 'rolebinding auditor-cm' '{.roleRef.name}')" = "cm-viewer" ]''']),
dict(n=7, w=8, stage="3 Secure", title="Security context and resources",
task="Namespace `m-secure`. Create a Pod `locked`, image `busybox:1.36`, command `sleep 3600`. It runs as user `1000` and group `3000`, privilege escalation is not allowed, and the container requests `50m` CPU / `32Mi` memory with limits `100m` / `64Mi`.",
steps=[r'''kubectl apply -f - <<'EOF'
apiVersion: v1
kind: Pod
metadata:
  name: locked
  namespace: m-secure
spec:
  securityContext:
    runAsUser: 1000
    runAsGroup: 3000
  containers:
  - name: locked
    image: busybox:1.36
    command: ["sleep", "3600"]
    securityContext:
      allowPrivilegeEscalation: false
    resources:
      requests:
        cpu: 50m
        memory: 32Mi
      limits:
        cpu: 100m
        memory: 64Mi
EOF'''],
check=[r'''has "$(jp m-secure 'pod locked' '{.spec.securityContext.runAsUser}{.spec.containers[0].securityContext.runAsUser}')" "1000"''',
       r'''has "$(jp m-secure 'pod locked' '{.spec.securityContext.runAsGroup}{.spec.containers[0].securityContext.runAsGroup}')" "3000"''',
       r'''[ "$(jp m-secure 'pod locked' '{.spec.containers[0].securityContext.allowPrivilegeEscalation}')" = "false" ]''',
       r'''[ "$(jp m-secure 'pod locked' '{.spec.containers[0].resources.requests.cpu}|{.spec.containers[0].resources.requests.memory}|{.spec.containers[0].resources.limits.cpu}|{.spec.containers[0].resources.limits.memory}')" = "50m|32Mi|100m|64Mi" ]''']),
dict(n=8, w=8, stage="4 Network", title="ClusterIP Service on a custom port",
task="Namespace `m-net`. Expose Deployment `pay` (container port `5678`) as a ClusterIP Service `pay` on port `8080`.",
steps=[r'''kubectl -n m-net expose deploy pay --port=8080 --target-port=5678'''],
check=[r'''[ "$(jp m-net 'svc pay' '{.spec.type}|{.spec.ports[0].port}|{.spec.ports[0].targetPort}|{.spec.selector.app}')" = "ClusterIP|8080|5678|pay" ]'''],
rt=[r'''[ -n "$(kubectl -n m-net get endpointslices -l kubernetes.io/service-name=pay -o jsonpath='{.items[*].endpoints[*].addresses[0]}')" ]''']),
dict(n=9, w=9, stage="4 Network", title="Ingress for the pay API",
task="Namespace `m-net`. Create an Ingress `store` with class `nginx`, host `shop.local`, path `/pay` of type `Prefix` going to Service `pay` port `8080`.",
steps=[r'''kubectl -n m-net create ingress store --class=nginx --rule='shop.local/pay*=pay:8080' '''],
check=[r'''[ "$(jp m-net 'ingress store' '{.spec.ingressClassName}|{.spec.rules[0].host}|{.spec.rules[0].http.paths[0].path}|{.spec.rules[0].http.paths[0].pathType}|{.spec.rules[0].http.paths[0].backend.service.name}|{.spec.rules[0].http.paths[0].backend.service.port.number}')" = "nginx|shop.local|/pay|Prefix|pay|8080" ]''']),
dict(n=10, w=9, stage="4 Network", title="NetworkPolicy for the pay Pods",
task="Namespace `m-net`. Create a NetworkPolicy `pay-from-front` so that Pods with label `app=pay` accept incoming traffic only from Pods with label `role=frontend` (same namespace), on TCP port `5678`.",
steps=[r'''kubectl apply -f - <<'EOF'
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: pay-from-front
  namespace: m-net
spec:
  podSelector:
    matchLabels:
      app: pay
  policyTypes: ["Ingress"]
  ingress:
  - from:
    - podSelector:
        matchLabels:
          role: frontend
    ports:
    - protocol: TCP
      port: 5678
EOF'''],
check=[r'''[ "$(jp m-net 'netpol pay-from-front' '{.spec.podSelector.matchLabels.app}|{.spec.ingress[0].from[0].podSelector.matchLabels.role}|{.spec.ingress[0].ports[0].port}')" = "pay|frontend|5678" ]''',
       r'''has "$(jp m-net 'netpol pay-from-front' '{.spec.policyTypes}')" "Ingress"''']),
dict(n=11, w=9, stage="6 Fix", title="Fix: CreateContainerConfigError",
task="Namespace `m-fix`. The Deployment `stock` doesn't start. Find out why and fix it **without changing the Deployment**. The app must run in mode `live`.",
steps=[r'''kubectl -n m-fix get pods                       # CreateContainerConfigError
kubectl -n m-fix describe pod -l app=stock | tail -3   # configmap "stock-config" not found
kubectl -n m-fix create configmap stock-config --from-literal=MODE=live'''],
check=[r'''[ "$(jp m-fix 'cm stock-config' '{.data.MODE}')" = "live" ]''',
       r'''[ "$(jp m-fix 'deploy stock' '{.spec.template.spec.containers[0].env[0].valueFrom.configMapKeyRef.name}')" = "stock-config" ]'''],
rt=[r'''[ "$(ready_count m-fix stock)" = "1" ]''']),
dict(n=12, w=10, stage="5 Observe", title="Liveness probe with a command",
task="Namespace `m-observe`. Add a liveness probe to the container of Deployment `tracker` that runs the command `cat /tmp/healthy`, starts after `5` seconds and repeats every `5` seconds.",
steps=[r'''kubectl -n m-observe patch deploy tracker --type=json -p '[{"op":"add","path":"/spec/template/spec/containers/0/livenessProbe","value":{"exec":{"command":["cat","/tmp/healthy"]},"initialDelaySeconds":5,"periodSeconds":5}}]' '''],
check=[r'''[ "$(jp m-observe 'deploy tracker' '{.spec.template.spec.containers[0].livenessProbe.exec.command}')" = '["cat","/tmp/healthy"]' ]''',
       r'''[ "$(jp m-observe 'deploy tracker' '{.spec.template.spec.containers[0].livenessProbe.initialDelaySeconds}|{.spec.template.spec.containers[0].livenessProbe.periodSeconds}')" = "5|5" ]'''],
rt=[r'''[ "$(ready_count m-observe tracker)" = "1" ]''']),
]

def main():
    d = os.path.join(os.path.dirname(__file__), "lab", "mock")
    assert sum(t["w"] for t in TASKS) == 100
    md = ["# Final mock: the whole bookstore in 60 minutes", "",
          "12 tasks, every stage mixed, scored out of 100. **66 passes**, like the real exam. "
          "Set a 60-minute timer and use only kubernetes.io/docs, as in the exam.", "",
          "Set up: `./lab.sh mock start`. Grade: `./lab.sh mock grade`. Answers: `mock/SOLUTIONS.md` (only after grading).", "",
          "Tips: skip any task that takes more than 6 minutes and come back to it. Each task says its namespace: always add `-n`.", ""]
    for t in TASKS:
        md += [f'## M{t["n"]}. {t["title"]}  ({t["w"]}%, stage {t["stage"]})', "", t["task"], ""]
    w(os.path.join(d, "MOCK.md"), "\n".join(md))
    sol = ["# Final mock: solutions", ""]
    for t in TASKS:
        sol += [f'## M{t["n"]}. {t["title"]}', "", "```bash"] + [s.rstrip() for s in t["steps"]] + ["```", ""]
    w(os.path.join(d, "SOLUTIONS.md"), "\n".join(sol))
    w(os.path.join(d, "setup.sh"), SETUP, True)
    solve = ['#!/usr/bin/env bash', '# Applies the official mock solutions (to test the grader).', 'set -uo pipefail',
             'LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/.." && pwd)}"; export LAB_DIR', 'source "$LAB_DIR/lib.sh"', '']
    for t in TASKS:
        solve += [f'# M{t["n"]}'] + [to_script(s).rstrip() for s in t["steps"]] + ['']
    w(os.path.join(d, "solve.sh"), "\n".join(solve), True)
    g = ['#!/usr/bin/env bash', '# Grades the final mock from the cluster end state. Read-only.', 'set -uo pipefail',
         'LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/.." && pwd)}"; export LAB_DIR', 'source "$LAB_DIR/lib.sh"', '',
         'SCORE=0; TOTAL=0; GOT=0', 'mark() {  # mark <weight> <label> <fn>',
         '  TOTAL=$((TOTAL+$1))',
         '  if "$3" >/dev/null 2>&1; then SCORE=$((SCORE+$1)); GOT=$((GOT+1)); printf "  \\033[32m✔\\033[0m %-4s %3s%%  %s\\n" "${3#q}" "$1" "$2"',
         '  else printf "  \\033[31m✘\\033[0m %-4s %3s%%  %s\\n" "${3#q}" "$1" "$2"; fi', '}', '']
    for t in TASKS:
        parts = [c.strip() for c in t["check"]]
        rts = [c.strip() for c in t.get("rt", [])]
        body = " \\\n  && ".join(f"{{ {p}; }}" for p in parts)
        if rts:
            body += " \\\n  && { ! runtime_on || { " + " && ".join(f"{{ {r}; }}" for r in rts) + "; }; }"
        g.append(f'qM{t["n"]}() {{\n  {body}\n}}')
    g += ['', 'echo "Final mock results"']
    for t in TASKS:
        g.append(f'mark {t["w"]} {repr_sh(t["title"])} qM{t["n"]}')
    g += ['echo', 'printf "Score: \\033[1m%s%%\\033[0m  (%s of 12 tasks fully right)\\n" "$SCORE" "$GOT"',
          'if [ -f "$OUT/.start-mock" ]; then m=$(( ($(date +%s) - $(cat "$OUT/.start-mock")) / 60 )); echo "Time since mock start: ${m} min (limit 60)."; fi',
          'if [ "$SCORE" -ge 66 ]; then echo "PASS (66 needed). Do it again in a week to keep the speed."; else echo "Below 66. Redo the stages of the ✘ tasks (stage shown in mock/MOCK.md), then run the mock again."; fi',
          'echo "All-or-nothing per task here; the real exam can give partial credit."']
    w(os.path.join(d, "grade.sh"), "\n".join(g) + "\n", True)
    print("mock generated")

def repr_sh(s):
    return "'" + s.replace("'", "'\\''") + "'"

if __name__ == "__main__":
    main()

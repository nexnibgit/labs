#!/usr/bin/env bash
# Grades the final mock from the cluster end state. Read-only.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"

SCORE=0; TOTAL=0; GOT=0
mark() {  # mark <weight> <label> <fn>
  TOTAL=$((TOTAL+$1))
  if "$3" >/dev/null 2>&1; then SCORE=$((SCORE+$1)); GOT=$((GOT+1)); printf "  \033[32m✔\033[0m %-4s %3s%%  %s\n" "${3#q}" "$1" "$2"
  else printf "  \033[31m✘\033[0m %-4s %3s%%  %s\n" "${3#q}" "$1" "$2"; fi
}

qM1() {
  { [ "$(jp m-build 'pod quick' '{.spec.containers[0].image}|{.metadata.labels.app}|{.metadata.labels.tier}')" = "busybox:1.36|quick|tools" ]; } \
  && { has "$(jp m-build 'pod quick' '{.spec.containers[0].command}{.spec.containers[0].args}')" "3600"; }
}
qM2() {
  { [ "$(jp m-build 'pod reader' '{.spec.initContainers[0].name}|{.spec.containers[0].name}')" = "seed|read" ]; } \
  && { [ -n "$(jp m-build 'pod reader' '{.spec.volumes[?(@.name=="data")].emptyDir}')" ]; } \
  && { [ "$(jp m-build 'pod reader' '{.spec.initContainers[0].volumeMounts[0].mountPath}|{.spec.containers[0].volumeMounts[0].mountPath}')" = "/data|/data" ]; } \
  && { has "$(jp m-build 'pod reader' '{.spec.initContainers[0].command}{.spec.initContainers[0].args}')" "chapter-1"; } \
  && { ! runtime_on || { { kubectl -n m-build logs reader -c read | grep -q chapter-1; }; }; }
}
qM3() {
  { [ "$(jp m-release 'deploy novels' '{.spec.template.spec.containers[0].image}|{.spec.strategy.rollingUpdate.maxSurge}|{.spec.strategy.rollingUpdate.maxUnavailable}')" = "nginx:1.27-alpine|2|0" ]; } \
  && { [ "$(jp m-release 'deploy novels' '{.metadata.annotations.kubernetes\.io/change-cause}')" = "mock upgrade" ]; }
}
qM4() {
  { [ "$(jp m-release 'cronjob cleanup' '{.spec.schedule}|{.spec.successfulJobsHistoryLimit}|{.spec.jobTemplate.spec.activeDeadlineSeconds}')" = "*/10 * * * *|1|30" ]; } \
  && { [ "$(jp m-release 'cronjob cleanup' '{.spec.jobTemplate.spec.template.spec.containers[0].image}')" = "busybox:1.36" ]; } \
  && { has "$(jp m-release 'cronjob cleanup' '{.spec.jobTemplate.spec.template.spec.containers[0].command}{.spec.jobTemplate.spec.template.spec.containers[0].args}')" "cleanup done"; }
}
qM5() {
  { has "$(jp m-secure 'cm ui-config' '{.data.ui\.properties}')" "theme=dark"; } \
  && { [ "$(jp m-secure 'deploy ui' '{.spec.template.spec.volumes[*].configMap.name}')" = "ui-config" ]; } \
  && { has "$(jp m-secure 'deploy ui' '{.spec.template.spec.containers[0].volumeMounts[*].mountPath}')" "/etc/ui"; }
}
qM6() {
  { [ "$(kubectl -n m-secure auth can-i list configmaps --as=system:serviceaccount:m-secure:auditor)" = yes ]; } \
  && { [ "$(kubectl -n m-secure auth can-i get configmaps --as=system:serviceaccount:m-secure:auditor)" = yes ]; } \
  && { [ "$(kubectl -n m-secure auth can-i delete configmaps --as=system:serviceaccount:m-secure:auditor 2>/dev/null)" = no ]; } \
  && { [ "$(jp m-secure 'rolebinding auditor-cm' '{.roleRef.name}')" = "cm-viewer" ]; }
}
qM7() {
  { has "$(jp m-secure 'pod locked' '{.spec.securityContext.runAsUser}{.spec.containers[0].securityContext.runAsUser}')" "1000"; } \
  && { has "$(jp m-secure 'pod locked' '{.spec.securityContext.runAsGroup}{.spec.containers[0].securityContext.runAsGroup}')" "3000"; } \
  && { [ "$(jp m-secure 'pod locked' '{.spec.containers[0].securityContext.allowPrivilegeEscalation}')" = "false" ]; } \
  && { [ "$(jp m-secure 'pod locked' '{.spec.containers[0].resources.requests.cpu}|{.spec.containers[0].resources.requests.memory}|{.spec.containers[0].resources.limits.cpu}|{.spec.containers[0].resources.limits.memory}')" = "50m|32Mi|100m|64Mi" ]; }
}
qM8() {
  { [ "$(jp m-net 'svc pay' '{.spec.type}|{.spec.ports[0].port}|{.spec.ports[0].targetPort}|{.spec.selector.app}')" = "ClusterIP|8080|5678|pay" ]; } \
  && { ! runtime_on || { { [ -n "$(kubectl -n m-net get endpointslices -l kubernetes.io/service-name=pay -o jsonpath='{.items[*].endpoints[*].addresses[0]}')" ]; }; }; }
}
qM9() {
  { [ "$(jp m-net 'ingress store' '{.spec.ingressClassName}|{.spec.rules[0].host}|{.spec.rules[0].http.paths[0].path}|{.spec.rules[0].http.paths[0].pathType}|{.spec.rules[0].http.paths[0].backend.service.name}|{.spec.rules[0].http.paths[0].backend.service.port.number}')" = "nginx|shop.local|/pay|Prefix|pay|8080" ]; }
}
qM10() {
  { [ "$(jp m-net 'netpol pay-from-front' '{.spec.podSelector.matchLabels.app}|{.spec.ingress[0].from[0].podSelector.matchLabels.role}|{.spec.ingress[0].ports[0].port}')" = "pay|frontend|5678" ]; } \
  && { has "$(jp m-net 'netpol pay-from-front' '{.spec.policyTypes}')" "Ingress"; }
}
qM11() {
  { [ "$(jp m-fix 'cm stock-config' '{.data.MODE}')" = "live" ]; } \
  && { [ "$(jp m-fix 'deploy stock' '{.spec.template.spec.containers[0].env[0].valueFrom.configMapKeyRef.name}')" = "stock-config" ]; } \
  && { ! runtime_on || { { [ "$(ready_count m-fix stock)" = "1" ]; }; }; }
}
qM12() {
  { [ "$(jp m-observe 'deploy tracker' '{.spec.template.spec.containers[0].livenessProbe.exec.command}')" = '["cat","/tmp/healthy"]' ]; } \
  && { [ "$(jp m-observe 'deploy tracker' '{.spec.template.spec.containers[0].livenessProbe.initialDelaySeconds}|{.spec.template.spec.containers[0].livenessProbe.periodSeconds}')" = "5|5" ]; } \
  && { ! runtime_on || { { [ "$(ready_count m-observe tracker)" = "1" ]; }; }; }
}

echo "Final mock results"
mark 5 'Pod with labels' qM1
mark 9 'Init container and shared volume' qM2
mark 8 'Rolling update with a change-cause' qM3
mark 8 'CronJob with a deadline' qM4
mark 8 'ConfigMap from a file, mounted' qM5
mark 9 'ServiceAccount that can read ConfigMaps' qM6
mark 8 'Security context and resources' qM7
mark 8 'ClusterIP Service on a custom port' qM8
mark 9 'Ingress for the pay API' qM9
mark 9 'NetworkPolicy for the pay Pods' qM10
mark 9 'Fix: CreateContainerConfigError' qM11
mark 10 'Liveness probe with a command' qM12
echo
printf "Score: \033[1m%s%%\033[0m  (%s of 12 tasks fully right)\n" "$SCORE" "$GOT"
if [ -f "$OUT/.start-mock" ]; then m=$(( ($(date +%s) - $(cat "$OUT/.start-mock")) / 60 )); echo "Time since mock start: ${m} min (limit 60)."; fi
if [ "$SCORE" -ge 66 ]; then echo "PASS (66 needed). Do it again in a week to keep the speed."; else echo "Below 66. Redo the stages of the ✘ tasks (stage shown in mock/MOCK.md), then run the mock again."; fi
echo "All-or-nothing per task here; the real exam can give partial credit."

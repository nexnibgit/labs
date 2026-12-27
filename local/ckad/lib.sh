# shellcheck shell=bash
# Shared helpers for the CKAD confidence lab. Sourced by lab.sh and every task script.
# Works with the macOS default bash 3.2 and with Linux bash. You never run this file yourself.

LAB_DIR="${LAB_DIR:-$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)}"
OUT="${CKAD_LAB_OUT:-$HOME/ckad-lab-out}"     # files that tasks ask you to write go here
mkdir -p "$OUT" 2>/dev/null || true

say()  { printf '\033[1;34m==>\033[0m %s\n' "$*"; }
warn() { printf '\033[1;33m!!\033[0m %s\n' "$*"; }
die()  { printf '\033[1;31mxx\033[0m %s\n' "$*"; exit 1; }
need() { command -v "$1" >/dev/null 2>&1 || die "'$1' is not installed. See README.md, step 1."; }

# LAB_NO_RUNTIME=1 skips checks that need Pods to really run (used when testing the lab without a kubelet).
runtime_on() { [ -z "${LAB_NO_RUNTIME:-}" ]; }

# The kind cluster behind the current kubectl context, or KIND_CLUSTER from the environment.
kind_cluster() {
  if [ -n "${KIND_CLUSTER:-}" ]; then echo "$KIND_CLUSTER"; return; fi
  local ctx; ctx="$(kubectl config current-context 2>/dev/null)"
  case "$ctx" in
    kind-*) echo "${ctx#kind-}" ;;
    *) kubectl config view -o jsonpath="{.contexts[?(@.name==\"$ctx\")].context.cluster}" 2>/dev/null | sed 's/^kind-//' ;;
  esac
}

# Create a lab namespace (labelled so reset can find it). Re-creates it empty if it exists.
fresh_ns() {
  local ns
  for ns in "$@"; do
    if kubectl get ns "$ns" >/dev/null 2>&1; then
      kubectl delete ns "$ns" --wait=true --timeout=120s >/dev/null 2>&1 || true
    fi
    kubectl create ns "$ns" >/dev/null
    kubectl label ns "$ns" ckad-lab=true --overwrite >/dev/null
  done
}
# Create a lab namespace only if it is missing (keeps what is in it).
keep_ns() {
  local ns
  for ns in "$@"; do
    kubectl get ns "$ns" >/dev/null 2>&1 || kubectl create ns "$ns" >/dev/null
    kubectl label ns "$ns" ckad-lab=true --overwrite >/dev/null
  done
}

# Wait for a Deployment to be ready, quietly. Skipped without a kubelet.
wait_deploy() { runtime_on || return 0; kubectl -n "$1" rollout status "deploy/$2" --timeout="${3:-120s}" >/dev/null 2>&1 || warn "deploy/$2 in $1 is not ready yet (it may still be pulling images)."; }
wait_pod()    { runtime_on || return 0; kubectl -n "$1" wait --for=condition=Ready "pod/$2" --timeout="${3:-120s}" >/dev/null 2>&1 || warn "pod/$2 in $1 is not ready yet."; }

ensure_metrics() {
  if kubectl get apiservice v1beta1.metrics.k8s.io >/dev/null 2>&1; then return; fi
  say "Installing metrics-server (needed for 'kubectl top')..."
  kubectl apply -f https://github.com/kubernetes-sigs/metrics-server/releases/latest/download/components.yaml >/dev/null
  kubectl -n kube-system patch deploy metrics-server --type=json \
    -p '[{"op":"add","path":"/spec/template/spec/containers/0/args/-","value":"--kubelet-insecure-tls"}]' >/dev/null
  say "metrics-server needs about a minute before 'kubectl top' shows numbers."
}

ensure_ingress_class() {
  kubectl get ingressclass nginx >/dev/null 2>&1 && return
  kubectl apply -f - >/dev/null <<'EOF'
apiVersion: networking.k8s.io/v1
kind: IngressClass
metadata:
  name: nginx
  labels: {ckad-lab: "true"}
spec:
  controller: k8s.io/ingress-nginx
EOF
}

# ---------------------------------------------------------------- check helpers
g()  { kubectl get "$@" 2>/dev/null; }
# jp <namespace> <resource> <jsonpath>
jp() { kubectl -n "$1" get $2 -o jsonpath="$3" 2>/dev/null; }
has() { case "$1" in *"$2"*) return 0;; *) return 1;; esac; }
filehas() { [ -f "$1" ] && grep -q -- "$2" "$1"; }
fileis() { [ -f "$1" ] && [ "$(tr -d '[:space:]' < "$1")" = "$2" ]; }
# Pod of a Deployment (first one) by label selector
podof() { kubectl -n "$1" get po -l "$2" -o jsonpath='{.items[0].metadata.name}' 2>/dev/null; }
ready_count() { kubectl -n "$1" get deploy "$2" -o jsonpath='{.status.readyReplicas}' 2>/dev/null; }
# Bytes in memory quantity "128Mi" -> Mi number (handles Mi and Gi only)
mi() { case "$1" in *Gi) echo $(( ${1%Gi} * 1024 ));; *Mi) echo "${1%Mi}";; *) echo 0;; esac; }

PASS=0; FAIL=0; SKIP=0
ok() {                     # ok "label" function_name
  if "$2" >/dev/null 2>&1; then PASS=$((PASS+1)); printf '  \033[32m✔\033[0m %s\n' "$1"
  else FAIL=$((FAIL+1)); printf '  \033[31m✘\033[0m %s\n' "$1"; fi
}
rt() {                     # like ok, but needs running Pods
  if ! runtime_on; then SKIP=$((SKIP+1)); printf '  \033[90m-\033[0m %s (skipped: LAB_NO_RUNTIME)\n' "$1"; return; fi
  ok "$1" "$2"
}
info() {                   # shown, never counted
  if ! runtime_on; then return; fi
  if "$2" >/dev/null 2>&1; then printf '  \033[36mi\033[0m %s: yes\n' "$1"; else printf '  \033[36mi\033[0m %s: no\n' "$1"; fi
}
finish() {                 # finish <task id> <goal minutes>
  local id="$1" goal="${2:-6}" t0 now mins secs
  echo
  if [ "$FAIL" -eq 0 ]; then printf '\033[1;32mPASS\033[0m  task %s: all %s checks are green.\n' "$id" "$PASS"
  else printf '\033[1;31mNOT YET\033[0m  task %s: %s of %s checks pass. Fix the ✘ lines and run the check again.\n' "$id" "$PASS" "$((PASS+FAIL))"; fi
  if [ -f "$OUT/.start-$id" ]; then
    t0="$(cat "$OUT/.start-$id")"; now="$(date +%s)"; mins=$(( (now - t0) / 60 )); secs=$(( (now - t0) % 60 ))
    if [ "$FAIL" -eq 0 ]; then
      if [ $((now - t0)) -le $((goal * 60)) ]; then printf 'Time: %dm %02ds (goal %d min). Exam speed. \n' "$mins" "$secs" "$goal"
      else printf 'Time: %dm %02ds (goal %d min). Correct, now do it again faster: ./lab.sh start %s\n' "$mins" "$secs" "$goal" "$id"; fi
    fi
  fi
  [ "$FAIL" -eq 0 ]
}

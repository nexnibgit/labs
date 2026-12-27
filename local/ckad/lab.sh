#!/usr/bin/env bash
# CKAD confidence lab: one command for everything. Run ./lab.sh with no arguments for help.
set -uo pipefail
LAB_DIR="$(cd "$(dirname "$0")" && pwd)"
export LAB_DIR
source "$LAB_DIR/lib.sh"

usage() {
  cat <<'EOF'
CKAD confidence lab (bookstore app)

  ./lab.sh list                 all tasks, by stage
  ./lab.sh start 1.2            set up task 1.2, show it, start its timer
  ./lab.sh task 1.2             show the task again
  ./lab.sh hint 1.2             show the hints
  ./lab.sh check 1.2            grade your work (prints ✔/✘ and your time)
  ./lab.sh solution 1.2         show the full solution (commands + YAML)
  ./lab.sh solve 1.2            apply the official solution for you (spoiler: use it only
                                when stuck, then reset with 'start' and do it yourself)
  ./lab.sh stage 3              set up every task of stage 3 at once
  ./lab.sh check-stage 3        grade every task of stage 3
  ./lab.sh mock start           set up the final 60-minute mock (all stages mixed)
  ./lab.sh mock grade           grade the mock
  ./lab.sh reset                delete everything the lab created
EOF
}

task_dir() { local d="$LAB_DIR/tasks/$1"; [ -d "$d" ] || die "No task '$1'. Run ./lab.sh list"; echo "$d"; }
show() { if command -v glow >/dev/null 2>&1; then glow "$1"; else cat "$1"; fi; }
preflight() {
  need kubectl
  kubectl get ns default >/dev/null 2>&1 || die "kubectl can't reach a cluster. Start one: kind create cluster --name ckad --config kind-config.yaml (README step 1)."
}
tasks_of_stage() { (cd "$LAB_DIR/tasks" && ls -d "$1".* 2>/dev/null | sort -t. -k2 -n); }

start_task() {
  local id="$1" d; d="$(task_dir "$id")"
  say "Setting up task $id..."
  bash "$d/setup.sh" || die "Setup of task $id failed. Open an issue at github.com/nexnibgit/labs with the output above."
  date +%s > "$OUT/.start-$id"
}

cmd="${1:-help}"; arg="${2:-}"
case "$cmd" in
  list)
    for s in 1 2 3 4 5 6; do
      case $s in 1) n="Build: images and Pods";; 2) n="Release: Deployments, Jobs, Helm, Kustomize";; 3) n="Secure: config, RBAC, limits";;
                 4) n="Network: Services, Ingress, NetworkPolicy";; 5) n="Observe: probes, logs, events, top";; 6) n="Fix: break-and-fix drills";; esac
      printf '\n\033[1mStage %s  %s\033[0m\n' "$s" "$n"
      for t in $(tasks_of_stage $s); do printf '  %-5s %s\n' "$t" "$(head -1 "$LAB_DIR/tasks/$t/task.md" | sed 's/^# Task [0-9.]*: //')"; done
    done
    echo; echo "Final mock: ./lab.sh mock start   (12 tasks, 60 minutes)";;
  start)  [ -n "$arg" ] || die "Which task? e.g. ./lab.sh start 1.1"; preflight; start_task "$arg"; echo; show "$(task_dir "$arg")/task.md"
          echo; say "Timer started. Goal: under 6 minutes. When done: ./lab.sh check $arg";;
  task)   show "$(task_dir "$arg")/task.md";;
  hint)   show "$(task_dir "$arg")/hints.md";;
  solution) show "$(task_dir "$arg")/solution.md";;
  check)  [ -n "$arg" ] || die "Which task?"; preflight; d="$(task_dir "$arg")"; printf '\033[1mChecking task %s\033[0m\n' "$arg"; bash "$d/check.sh";;
  solve)  [ -n "$arg" ] || die "Which task?"; preflight; d="$(task_dir "$arg")"; warn "Applying the official solution for $arg."; bash "$d/solve.sh" && say "Done. Now run ./lab.sh check $arg";;
  stage)  [ -n "$arg" ] || die "Which stage (1-6)?"; preflight; for t in $(tasks_of_stage "$arg"); do start_task "$t"; done
          say "Stage $arg is set up. Read each task with ./lab.sh task <id>. Grade all with ./lab.sh check-stage $arg";;
  check-stage) [ -n "$arg" ] || die "Which stage?"; preflight; p=0; f=0
          for t in $(tasks_of_stage "$arg"); do printf '\n\033[1mTask %s\033[0m\n' "$t"; if bash "$LAB_DIR/tasks/$t/check.sh"; then p=$((p+1)); else f=$((f+1)); fi; done
          echo; say "Stage $arg: $p tasks pass, $f not yet.";;
  mock)   preflight
          case "$arg" in
            start) bash "$LAB_DIR/mock/setup.sh" && date +%s > "$OUT/.start-mock" && echo && say "Mock is ready. Open mock/MOCK.md, start a 60-minute timer, go.";;
            grade) bash "$LAB_DIR/mock/grade.sh";;
            solve) warn "Applying the official mock solutions."; bash "$LAB_DIR/mock/solve.sh";;
            *) die "Use: ./lab.sh mock start | mock grade";;
          esac;;
  reset)  preflight; say "Deleting lab namespaces (label ckad-lab=true) and lab-wide objects..."
          kubectl delete ns -l ckad-lab=true --wait=true --timeout=180s >/dev/null 2>&1 || true
          kubectl delete ingressclass -l ckad-lab=true >/dev/null 2>&1 || true
          command -v helm >/dev/null 2>&1 && helm uninstall shelf -n release >/dev/null 2>&1 || true
          rm -f "$OUT"/.start-* ; say "Clean. Your output files in $OUT are kept.";;
  *) usage;;
esac

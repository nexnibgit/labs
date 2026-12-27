#!/bin/bash
# Test each Killercoda scenario's glue: prepare -> step background -> verify fails -> solve -> verify passes
export PATH=/tmp/stubs:/tmp/testbin:$PATH LAB_NO_RUNTIME=1
REPO=/tmp/kcbuild/repo/ckad; SRC=/tmp/lab0/ckad-confidence-lab
for sc in "$@"; do
  d=$REPO/$sc; echo "######## $sc"
  rm -rf /opt/ckad-lab /opt/ckad-lab.tgz /tmp/ckad-ready-* /root/ckad-lab-out
  cp $d/assets/ckad-lab.tgz /opt/
  SKIP_PREP=${SKIP_PREP:-}; [ -n "$SKIP_PREP" ] && { touch /tmp/ckad-ready-prepare; tar xzf /opt/ckad-lab.tgz -C /opt; true; } || timeout 600 bash $d/prepare.sh > /tmp/prep-$sc.log 2>&1 || { echo "PREPARE FAILED"; tail -5 /tmp/prep-$sc.log; }
  [ -f /tmp/ckad-ready-prepare ] || echo "no ready marker"
  for st in $(python3 -c "import json;print(' '.join(s['background'].split('/')[0] for s in json.load(open('$d/index.json'))['details']['steps']))"); do
    tid=$(echo $st | sed 's/step-//; s/-/./'); [ "$st" = step-mock ] && tid=mock
    timeout 300 bash $d/$st/background.sh
    out=$(timeout 30 bash $d/$st/foreground.sh | tail -1)
    if bash $d/$st/verify.sh; then pre="PASSES-BEFORE-SOLVE"; else pre="fails-before(ok)"; fi
    if [ $tid = mock ]; then cp $SRC/mock/solve.sh /opt/ckad-lab/mock/; LAB_DIR=/opt/ckad-lab CKAD_LAB_OUT=/root/ckad-lab-out timeout 300 bash /opt/ckad-lab/mock/solve.sh > /tmp/solve-$tid.log 2>&1
    else cp $SRC/tasks/$tid/solve.sh /opt/ckad-lab/tasks/$tid/; LAB_DIR=/opt/ckad-lab CKAD_LAB_OUT=/root/ckad-lab-out timeout 120 bash /opt/ckad-lab/tasks/$tid/solve.sh > /tmp/solve-$tid.log 2>&1; fi
    if bash $d/$st/verify.sh; then post="PASS"; else post="FAIL-AFTER-SOLVE"; fi
    echo "$tid: [$out] $pre -> $post"
  done
done

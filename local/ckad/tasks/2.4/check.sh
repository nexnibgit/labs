#!/usr/bin/env bash
# Grader for task 2.4: One-off Job: count the books. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
c1() {
  [ "$(jp release 'job count-books' '{.spec.completions}|{.spec.parallelism}')" = "3|2" ]
}
c2() {
  [ "$(jp release 'job count-books' '{.spec.backoffLimit}|{.spec.activeDeadlineSeconds}')" = "2|60" ]
}
c3() {
  [ "$(jp release 'job count-books' '{.spec.template.spec.containers[0].image}|{.spec.template.spec.restartPolicy}')" = "busybox:1.36|Never" ]
}
c4() {
  has "$(jp release 'job count-books' '{.spec.template.spec.containers[0].command}{.spec.template.spec.containers[0].args}')" "counted 42 books"
}
c5() {
  [ "$(jp release 'job count-books' '{.status.succeeded}')" = "3" ]
}

ok 'completions 3, parallelism 2' c1
ok 'backoffLimit 2, activeDeadlineSeconds 60' c2
ok 'busybox:1.36 with restartPolicy Never' c3
ok 'command echoes counted 42 books' c4
rt 'Job succeeded 3 times' c5
finish 2.4 6

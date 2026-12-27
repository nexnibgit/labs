#!/usr/bin/env bash
# Grader for task 2.5: Nightly CronJob, then run it now. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
c1() {
  [ "$(jp release 'cronjob nightly-report' '{.spec.schedule}')" = "30 2 * * *" ]
}
c2() {
  [ "$(jp release 'cronjob nightly-report' '{.spec.successfulJobsHistoryLimit}|{.spec.failedJobsHistoryLimit}|{.spec.concurrencyPolicy}')" = "3|1|Forbid" ]
}
c3() {
  [ "$(jp release 'cronjob nightly-report' '{.spec.jobTemplate.spec.template.spec.containers[0].image}|{.spec.jobTemplate.spec.template.spec.restartPolicy}')" = "busybox:1.36|OnFailure" ] && has "$(jp release 'cronjob nightly-report' '{.spec.jobTemplate.spec.template.spec.containers[0].command}{.spec.jobTemplate.spec.template.spec.containers[0].args}')" "sales report done"
}
c4() {
  [ "$(jp release 'job report-now' '{.metadata.annotations.cronjob\.kubernetes\.io/instantiate}')" = "manual" ]
}
c5() {
  [ "$(jp release 'job report-now' '{.status.succeeded}')" = "1" ]
}

ok 'schedule is 30 2 * * *' c1
ok 'history 3/1 and concurrencyPolicy Forbid' c2
ok 'busybox:1.36, restartPolicy OnFailure, prints the report line' c3
ok 'Job report-now was created from the CronJob' c4
rt 'report-now completed' c5
finish 2.5 6

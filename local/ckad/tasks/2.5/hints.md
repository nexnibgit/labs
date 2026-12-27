# Hints for task 2.5

1. `kubectl create cronjob nightly-report --image=busybox:1.36 --schedule='30 2 * * *' --dry-run=client -o yaml -- sh -c 'date; echo sales report done'`
2. Add `successfulJobsHistoryLimit`, `failedJobsHistoryLimit` and `concurrencyPolicy: Forbid` under the CronJob's `spec:`.
3. `kubectl create job report-now --from=cronjob/nightly-report`
4. Cron format: minute hour day-of-month month day-of-week.

Still stuck? `./lab.sh solution 2.5` shows the full answer.

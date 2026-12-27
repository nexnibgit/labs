# Solution for task 5.2: Logs: a crashed run and one container of many

**Step 1.** The crashed run's diary.

```bash
kubectl -n observe get pod ledger      # RESTARTS should be 1 or more
kubectl -n observe logs ledger --previous > ~/ckad-lab-out/5.2-ledger.log
cat ~/ckad-lab-out/5.2-ledger.log
```

**Step 2.** One room's diary, then just the number.

```bash
kubectl -n observe logs checkout -c audit
kubectl -n observe logs checkout -c audit | grep -o 'order=[0-9]*' | cut -d= -f2 > ~/ckad-lab-out/5.2-order.txt
cat ~/ckad-lab-out/5.2-order.txt
```

Then grade it: `./lab.sh check 5.2`. To practise again from scratch: `./lab.sh start 5.2`.

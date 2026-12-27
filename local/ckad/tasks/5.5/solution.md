# Solution for task 5.5: Report: custom columns, filtered and sorted

**Step 1.** One line.

```bash
kubectl -n observe get pods -l tier=backend --sort-by=.metadata.name \
  -o custom-columns=NAME:.metadata.name,IMAGE:.spec.containers[0].image > ~/ckad-lab-out/5.5-backend.txt
cat ~/ckad-lab-out/5.5-backend.txt
```

Then grade it: `./lab.sh check 5.5`. To practise again from scratch: `./lab.sh start 5.5`.

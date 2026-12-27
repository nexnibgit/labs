# Solution for task 5.4: Top: which Pod burns the most CPU?

**Step 1.** Read the meters, sorted.

```bash
kubectl top pod -n observe --sort-by=cpu
```

**Step 2.** Write the top one.

```bash
P=$(kubectl top pod -n observe --sort-by=cpu --no-headers | head -1 | awk '{print $1}')
echo "observe/$P" > ~/ckad-lab-out/5.4-top.txt
cat ~/ckad-lab-out/5.4-top.txt
```

Then grade it: `./lab.sh check 5.4`. To practise again from scratch: `./lab.sh start 5.4`.

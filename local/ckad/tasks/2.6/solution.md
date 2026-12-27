# Solution for task 2.6: Helm: install, then upgrade the shelf chart

**Step 1.** Install with your two values (run from the lab folder).

```bash
cd "$LAB_DIR"   # the ckad-confidence-lab folder
helm install shelf files/charts/bookstore-web -n release --set replicaCount=2 --set image.tag=1.27-alpine
```

**Step 2.** Upgrade, keeping the earlier values.

```bash
helm upgrade shelf files/charts/bookstore-web -n release --reuse-values --set replicaCount=3
helm history shelf -n release
```

**Step 3.** Save the list.

```bash
helm list -n release > ~/ckad-lab-out/2.6-releases.txt
```

Then grade it: `./lab.sh check 2.6`. To practise again from scratch: `./lab.sh start 2.6`.

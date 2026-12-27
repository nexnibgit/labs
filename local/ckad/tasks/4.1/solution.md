# Solution for task 4.1: ClusterIP Service for the API

**Step 1.** Give the API a front desk.

```bash
kubectl -n net expose deploy api --name=api --port=80 --target-port=5678
```

**Step 2.** Call the desk from inside the cluster and save the answer.

```bash
kubectl -n net run tmp --rm -i --restart=Never --image=busybox:1.36 -- wget -qO- http://api > ~/ckad-lab-out/4.1-curl.txt
cat ~/ckad-lab-out/4.1-curl.txt
```

Then grade it: `./lab.sh check 4.1`. To practise again from scratch: `./lab.sh start 4.1`.

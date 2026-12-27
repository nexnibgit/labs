# Solution for task 1.1: Build the web image and run it

**Step 1.** Write the Dockerfile (the floor plan).

```bash
cd ~/ckad-lab-out/1.1
cat > Dockerfile <<'EOF'
FROM nginx:1.27-alpine
COPY index.html /usr/share/nginx/html/index.html
EOF
```

**Step 2.** Build it, save it as a tar, and load it into kind. Replace `ckad` with your cluster name if it is different (`kind get clusters`).

```bash
docker build -t bookstore/web:1.0 .
docker save -o web-1.0.tar bookstore/web:1.0
kind load docker-image bookstore/web:1.0 --name ckad
```

**Step 3.** Run the Pod.

```bash
kubectl -n build run web --image=bookstore/web:1.0 --image-pull-policy=IfNotPresent --labels=app=web
```

**Step 4.** Prove it: the page from inside the Pod should say NexNib Books.

```bash
kubectl -n build wait --for=condition=Ready pod/web --timeout=60s
kubectl -n build exec web -- wget -qO- localhost
```

Then grade it: `./lab.sh check 1.1`. To practise again from scratch: `./lab.sh start 1.1`.

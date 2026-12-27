#!/bin/bash
# Runs once when the scenario starts (background). Prepares the node for this lab.
export CKAD_LAB_OUT=/root/ckad-lab-out
for i in $(seq 1 30); do [ -f /opt/ckad-lab.tgz ] && break; sleep 1; done
tar xzf /opt/ckad-lab.tgz -C /opt
mkdir -p /root/ckad-lab-out
cat > /usr/local/bin/ckad-check <<'EOF'
#!/bin/bash
# ckad-check <task id> | ckad-check mock : grade in the terminal, with every check shown
export CKAD_LAB_OUT=/root/ckad-lab-out LAB_DIR=/opt/ckad-lab
if [ "$1" = mock ]; then exec bash /opt/ckad-lab/mock/grade.sh; fi
exec bash "/opt/ckad-lab/tasks/$1/check.sh"
EOF
cat > /usr/local/bin/ckad-reset <<'EOF'
#!/bin/bash
# ckad-reset <task id> : rebuild the starting state of one task and restart its timer
export CKAD_LAB_OUT=/root/ckad-lab-out LAB_DIR=/opt/ckad-lab
bash "/opt/ckad-lab/tasks/$1/setup.sh" && date +%s > "/root/ckad-lab-out/.start-$1" && echo "Task $1 is ready again."
EOF
cat > /usr/local/bin/ckad-wait <<'EOF'
#!/bin/bash
# ckad-wait <name> : wait until the background setup for a step has finished
printf 'Preparing your cluster'
for i in $(seq 1 300); do [ -f "/tmp/ckad-ready-$1" ] && break; printf '.'; sleep 2; done
echo; [ -f "/tmp/ckad-ready-$1" ] && echo "Ready. Read the task on the left and go." || echo "Setup is taking long. Check: kubectl get nodes"
EOF
chmod +x /usr/local/bin/ckad-check /usr/local/bin/ckad-reset /usr/local/bin/ckad-wait
# wait for the cluster
for i in $(seq 1 120); do kubectl get nodes 2>/dev/null | grep -q " Ready" && break; sleep 2; done

# podman to build images (the node runs containerd, not Docker)
command -v podman >/dev/null 2>&1 || { apt-get update -qq && DEBIAN_FRONTEND=noninteractive apt-get install -y -qq podman >/dev/null; }
# a StorageClass called "standard" (task 1.4), backed by local-path-provisioner
if ! kubectl get storageclass standard >/dev/null 2>&1; then
  kubectl apply -f https://raw.githubusercontent.com/rancher/local-path-provisioner/v0.0.30/deploy/local-path-storage.yaml >/dev/null
  kubectl apply -f - >/dev/null <<'EOF'
apiVersion: storage.k8s.io/v1
kind: StorageClass
metadata:
  name: standard
provisioner: rancher.io/local-path
volumeBindingMode: WaitForFirstConsumer
reclaimPolicy: Delete
EOF
fi

touch /tmp/ckad-ready-prepare

#!/bin/bash
# Background setup for task 6.3: waits for the lab to be prepared, then builds the task's starting state.
for i in $(seq 1 300); do [ -f /tmp/ckad-ready-prepare ] && break; sleep 2; done
export CKAD_LAB_OUT=/root/ckad-lab-out LAB_DIR=/opt/ckad-lab
bash /opt/ckad-lab/tasks/6.3/setup.sh > /tmp/ckad-setup-6.3.log 2>&1
date +%s > /root/ckad-lab-out/.start-6.3
touch /tmp/ckad-ready-6.3

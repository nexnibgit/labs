#!/bin/bash
# Background setup for task 4.4: waits for the lab to be prepared, then builds the task's starting state.
for i in $(seq 1 300); do [ -f /tmp/ckad-ready-prepare ] && break; sleep 2; done
export CKAD_LAB_OUT=/root/ckad-lab-out LAB_DIR=/opt/ckad-lab
bash /opt/ckad-lab/tasks/4.4/setup.sh > /tmp/ckad-setup-4.4.log 2>&1
date +%s > /root/ckad-lab-out/.start-4.4
touch /tmp/ckad-ready-4.4

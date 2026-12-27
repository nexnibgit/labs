#!/bin/bash
# Background setup for task 5.5: waits for the lab to be prepared, then builds the task's starting state.
for i in $(seq 1 300); do [ -f /tmp/ckad-ready-prepare ] && break; sleep 2; done
export CKAD_LAB_OUT=/root/ckad-lab-out LAB_DIR=/opt/ckad-lab
bash /opt/ckad-lab/tasks/5.5/setup.sh > /tmp/ckad-setup-5.5.log 2>&1
date +%s > /root/ckad-lab-out/.start-5.5
touch /tmp/ckad-ready-5.5

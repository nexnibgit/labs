#!/bin/bash
for i in $(seq 1 300); do [ -f /tmp/ckad-ready-prepare ] && break; sleep 2; done
export CKAD_LAB_OUT=/root/ckad-lab-out LAB_DIR=/opt/ckad-lab
bash /opt/ckad-lab/mock/setup.sh > /tmp/ckad-setup-mock.log 2>&1
date +%s > /root/ckad-lab-out/.start-mock
touch /tmp/ckad-ready-mock

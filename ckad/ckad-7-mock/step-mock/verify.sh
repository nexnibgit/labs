#!/bin/bash
export CKAD_LAB_OUT=/root/ckad-lab-out LAB_DIR=/opt/ckad-lab
score=$(bash /opt/ckad-lab/mock/grade.sh 2>/dev/null | sed 's/\x1b\[[0-9;]*m//g' | grep -oE 'Score: *[0-9]+' | grep -oE '[0-9]+' | tail -1)
[ -n "$score" ] && [ "$score" -ge 66 ]

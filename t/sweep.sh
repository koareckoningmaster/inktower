#!/bin/bash
# sweep.sh size out rooms... : pictures of rooms, then contact sheets of six
size=$1;out=$2;shift 2
python3 rooms.py $size "$@" 2>&1 | cut -c1-200

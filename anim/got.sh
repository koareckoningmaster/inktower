#!/bin/bash
# got.sh N url url ...: downloads (full addresses, as the video service gives them) the finished clips of order N in order ("-" = missing)
n=$1;shift;cd /home/claude/g/anim;i=1
for u in "$@";do c=$(sed -n "${i}p" r$n.txt);[ "$u" != "-" ] && (curl -sS -o v/$c.mp4 "$u" || echo FAIL $c) & i=$((i+1));done;wait;ls v | wc -l

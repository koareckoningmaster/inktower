#!/bin/bash
# order.sh N clip clip ...: writes order list rN.json and puts it where the video service can read it
n=$1;shift;cd /home/claude/g/anim;python3 req.py /home/claude/animrepo/r$n.json "$@" || exit 1
printf '%s\n' "$@" > /home/claude/g/anim/r$n.txt
cd /home/claude/animrepo && git add -A && git commit -qm "orders $n" && git push -q origin anim 2>&1 | grep -v "negotiation\|acknowl\|^remote";echo pushed r$n

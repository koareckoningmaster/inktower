#!/bin/bash
# films every enemy; two at a time
cd /home/claude/g/t
F="1:egg 1:wisp 1:water 1:post 1:shoe 1:scare 1:dog 1:wrestler 1:jangsanbeom 1:imugi 2:bride 2:noble 2:sackman 2:dark 2:tigerghost 2:rat 2:exec 2:yeongno 2:jeongisu 2:gumiho 3:soldier 3:historian 3:lady 3:bell 3:haetae 3:painter 3:bulgasari 3:gangcheori 3:mukwang"
echo $F | tr ' ' '\n' | xargs -P 2 -I{} sh -c 'n=$(echo {} | cut -d: -f2); python3 movie.py pc f_$n foe:{} > /home/claude/mov/f_$n.txt 2>&1; tail -1 /home/claude/mov/f_$n.txt'

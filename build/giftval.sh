#!/bin/bash
# giftval.sh N skill gifts... : win rate when the helper's gift is always this one
N=$1;SK=$2;shift 2
one(){ node bot.js $N .75 skill=$SK seed=rv ${1:+gift=$1} 2>&1 | grep -o "won [0-9.]*%\|CRASH.*" | head -2 | tr '\n' ' ' | sed "s/^/$1 /";echo; }
export -f one;export N SK
printf '%s\n' "$@" | xargs -P 2 -I{} bash -c 'one {}'

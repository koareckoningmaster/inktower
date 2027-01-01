#!/bin/bash
# relval.sh N skill ids... : how much does one relic help when he has it from the first floor
N=$1;SK=$2;shift 2
one(){ node bot.js $N .75 skill=$SK seed=rv ${1:+rel=$1} 2>&1 | grep -o "won [0-9.]*%" | sed "s/^/$1 /"; }
export -f one;export N SK
printf '%s\n' "$@" | xargs -P 2 -I{} bash -c 'one {}'

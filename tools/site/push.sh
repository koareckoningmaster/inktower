#!/bin/bash
# push.sh "what changed": checks the code, builds the site from the game folder and sends it to GitHub
set -e
# a name that is used but never made stops the game in the middle of a fight, so it stops the push first
if [ -d /home/claude/g/lint/node_modules ]; then rm -rf /home/claude/g/lint/src; cp -r /home/claude/g/app/js /home/claude/g/lint/src; (cd /home/claude/g/lint && npx eslint src) || { echo "STOP: fix the code first"; exit 1; }; fi
python3 /home/claude/g/site/mksite.py
mkdir -p /home/claude/inktower/tools/site; cp /home/claude/g/site/{mksite.py,sw.tmpl.js,push.sh} /home/claude/inktower/tools/site/; cp /home/claude/g/lint/{package.json,eslint.config.mjs} /home/claude/inktower/tools/site/
cd /home/claude/inktower && git add -A && git commit -qm "$1" && timeout 900 git push -q origin main 2>&1 | grep -v "negotiation\|acknowledgments" || true
git log --oneline | head -1

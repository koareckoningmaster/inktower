#!/bin/bash
# push.sh "what changed": builds the site from the game folder and sends it to GitHub
set -e
python3 /home/claude/g/site/mksite.py
cp /home/claude/g/site/{mksite.py,sw.tmpl.js,push.sh} /home/claude/inktower/tools/site/
cd /home/claude/inktower && git add -A && git commit -qm "$1" && timeout 550 git push -q origin main 2>&1 | grep -v "negotiation\|acknowledgments" || true
git log --oneline | head -1

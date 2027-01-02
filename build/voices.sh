#!/bin/bash
# voices.sh: after any change to the lines or the recordings. Always all steps:
# story lines -> which lines the game needs -> their text and speaker -> the text as it is spoken -> records what is missing (say/), the many voices of the last boss, and the amalgam he becomes (sfx/amalgam.py, from the actors in act/) -> packs -> sounds -> sheets
set -e
cd /home/claude/g/build && node story.js && node need.js && node saylist.js && python3 saynorm.py | tail -1 && python3 voice.py saytts.json say 0 1 && python3 many.py && (cd ../sfx && python3 amalgam.py say) && node need.js && python3 pack.py && (cd ../sfx && python3 mix.py >/dev/null && python3 amb.py >/dev/null) && python3 sheets.py && cp study.json ../app/data/study.json

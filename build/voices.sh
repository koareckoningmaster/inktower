#!/bin/bash
# voices.sh: after any change to the lines or the recordings. Packs every voice and the sounds, always all steps.
set -e
cd /home/claude/g/build && node story.js && python3 tts.py story.json tts1 && python3 tts.py fix/voice3.json tts1 && node need.js && python3 unpack.py && python3 pack.py && (cd ../sfx && python3 mix.py >/dev/null && python3 amb.py >/dev/null) && python3 sheets.py && cp study.json ../app/data/study.json

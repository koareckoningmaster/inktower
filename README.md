# 묵탑 Ink Tower: the working files

This branch holds what the game is made from. The game itself is on [`main`](https://github.com/koareckoningmaster/inktower/tree/main); start with its [docs/START-HERE.md](https://github.com/koareckoningmaster/inktower/blob/main/docs/START-HERE.md).

| Folder | What is in it |
|---|---|
| `build/` | study content (`study.json`), the scripts that wrote and corrected it, robots that measure balance, voice recordings (`tts1/`) and `voices.sh`, which records and packs everything |
| `originals/src`, `originals/p3` | every picture from ChatGPT, packs 1 to 3, as WebP in high quality |
| `gpt/` | the scripts that cut out, color and pack the pictures |
| `art/`, `art2/`, `art3/` | the prompts for the three picture packs |
| `anim/` | orders, marks and scripts for the drawn animation; `anim/v/` holds the clips from Higgsfield |
| `sheetsrc/` | word and grammar pictures before they are put on sheets |
| `sfx/` | recipes for all sound effects and backgrounds |
| `music/` | the songs from Suno as they were downloaded, and the script that sets their loudness |
| `site/` | builds and publishes the site; `mksource.py` fills this branch |
| `t/` | browser robots that play the game and take pictures |

## Setting it up again

The scripts expect everything under `/home/claude/g`, with the game in `/home/claude/g/app`.

```
git clone -b main   https://github.com/koareckoningmaster/inktower /home/claude/inktower
git clone -b source https://github.com/koareckoningmaster/inktower /home/claude/srcrepo
python3 /home/claude/srcrepo/restore.py      # makes /home/claude/g from the two branches
pip install pillow numpy scipy opencv-python-headless supertonic playwright && playwright install chromium
```

`ffmpeg` with rubberband is needed for the sounds and songs.

## What is not here

- **The recorded sound effects themselves.** The finished ones are in the game (`audio/sfx.mp3`, cut points in `data/sfx.json`). The rules of ElevenLabs do not allow handing recordings on by themselves, so they stay in the owner's account. `sfx/mix.py` names every take it uses.
- **The TOPIK app**, whose lessons, voices and order the game uses: repository [`koareckoningmaster/topik`](https://github.com/koareckoningmaster/topik). `build/unpack.py` reads the voices from a copy in `/home/claude/koareckoningmaster/topik`.
- **Keys and links of the services.** None are needed to build the game from these files.

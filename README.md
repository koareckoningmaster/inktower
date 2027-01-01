# 신호 없음 No Signal: the working files

This branch holds what the game is made from. The game itself is on [`main`](https://github.com/koareckoningmaster/inktower/tree/main); start with its [docs/START-HERE.md](https://github.com/koareckoningmaster/inktower/blob/main/docs/START-HERE.md).

**The world of today** (since December 31, 2026)

| Folder | What is in it |
|---|---|
| `p/prompts/` | every prompt for Seedream and for the drawn moves. `art1.js` holds the style text that goes into all of them |
| `originals/w2/` | every painting as it came, as WebP. `restore.py` puts them back as PNG into `p/raw/` |
| `p/tools/` | cuts out figures, builds the interface, cards, icons, backgrounds, horror versions, scene changes and word pictures. `reg.py` tells the game which pictures exist and runs after every change |
| `ui2/` | the look of the interface: `theme.py` turns `ink.css` plus `add.css` and `add2.css` into `css/game.css`. Edit only the two `add` files |
| `live/` | the living paintings: start pictures, orders, films and `slow.py` |
| `sfx/` | recipes for all sound effects and backgrounds |
| `music/songs_new.json` | which song of the new soundtrack belongs to which place |

**Shared by both worlds**

| Folder | What is in it |
|---|---|
| `build/` | study content (`study.json`), the scripts that wrote and corrected it, robots that measure balance, and `voices.sh`, which records and packs everything that is spoken |
| `site/` | builds and publishes the site; `mksource.py` fills this branch |
| `t/` | browser robots that play the game and take pictures |

**The ink world** (the first version, last published state on branch `ink-final`): `art/`, `art2/`, `art3/` prompts, `originals/src`, `originals/p3` pictures, `gpt/` tools, `anim/` drawn moves, `sheetsrc/` word pictures, `music/raw` songs.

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
- **The new songs.** They wait on the owner's Suno account until downloads are available again. The game plays the songs of the ink world until then.
- **The TOPIK app**, whose lessons, voices and order the game uses: repository [`koareckoningmaster/topik`](https://github.com/koareckoningmaster/topik). `build/unpack.py` reads the voices from a copy in `/home/claude/koareckoningmaster/topik`.
- **Keys and links of the services.** None are needed to build the game from these files.

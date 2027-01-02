# 신호 없음 No Signal: the working files

This branch holds what the game is made from. The story bible and all notes are in the game's [docs](https://github.com/koareckoningmaster/inktower/tree/main/docs): read [WORLD.md](https://github.com/koareckoningmaster/inktower/blob/main/docs/WORLD.md) before writing a line. The game itself is on [`main`](https://github.com/koareckoningmaster/inktower/tree/main); start with its [docs/START-HERE.md](https://github.com/koareckoningmaster/inktower/blob/main/docs/START-HERE.md).

**The world of today** (since December 31, 2026)

| Folder | What is in it |
|---|---|
| `p/prompts/` | every prompt for Seedream and for the drawn moves. `art1.js` holds the style text that goes into all of them. `world-brief.txt` is the first description of the world for the painter; parts of it were never confirmed, WORLD.md says which |
| `originals/w2/` | every painting as it came, as WebP. `restore.py` puts them back as PNG into `p/raw/` |
| `p/tools/` | cuts out figures, builds the interface, cards, icons, backgrounds, horror versions, scene changes and word pictures. `reg.py` tells the game which pictures exist and runs after every change |
| `ui2/` | the look of the interface: `theme.py` turns `ink.css` plus `add.css` and `add2.css` into `css/game.css`. Edit only the two `add` files |
| `live/` | the living paintings: start pictures, orders, films and `slow.py` |
| `sfx/` | recipes for all sound effects and backgrounds. `amalgam2.py` to `amalgam4.py` make the voice of the last form, `giant.py` puts it into the game, `giant/o20_*.flac` is the chosen one |
| `music/pick.json`, `music/lib/round*.json` | which song belongs to which place, and what was heard and decided in every round |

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
- **The song files as they came.** The finished songs are in the game (`music/` on `main`). The originals and all takes that were not chosen are on the owner's Suno account.
- **The actors' recordings for the last fight** (`build/act`, `build/act2`) and the nineteen other voices that were tried. The recordings are in the owner's ElevenLabs account; the scripts here make most of the other voices again from them (the ordinary voice of the boss: `build/boss_plain.py`, then `boss_join.py` and `boss_join2.py`).
- **Paintings that were rejected**, and the films and clips that were sent to the owner.
- **The TOPIK app**, whose lessons, voices and order the game uses: repository [`koareckoningmaster/topik`](https://github.com/koareckoningmaster/topik). `build/unpack.py` reads the voices from a copy in `/home/claude/koareckoningmaster/topik`.
- **Keys and links of the services.** None are needed to build the game from these files.

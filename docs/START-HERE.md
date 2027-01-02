# Start here

Notes for whoever works on 신호 없음 No Signal next, person or AI (until December 31, 2026 the game was called 묵탑 Ink Tower; the address and the name of the repository stay). Read this page first, then the one you need:

| Page | What is in it |
|---|---|
| [WORLD.md](WORLD.md) | **the story bible**: world, hero, enemies, bosses, helpers, ending, tone, words to use, banned words, what the owner decided and what is still open. Read it before you write a single line |
| [DESIGN.md](DESIGN.md) | the world, the hero, how Korean powers the cards, picture, screen and sound rules |
| [STUDY.md](STUDY.md) | what is taught, in which order, where every sentence comes from, what was checked and corrected |
| [BALANCE.md](BALANCE.md) | targets, Slay the Spire 2 reference numbers, measurements, how to measure again |
| [TODO.md](TODO.md) | what is still open |
| [KNOWN.md](KNOWN.md) | known problems, things that look wrong but are intended, lessons that cost time |
| [MUSIC.md](MUSIC.md) | the songs the owner chose, and his notes |
| [CHANGELOG.md](CHANGELOG.md) | what changed and why |

## Rules that never change

1. **Play drives study.** Nothing is a quiz screen that interrupts a game. Right answers make the hero stronger, wrong answers cost a little and come back later.
2. **The study order is the order of the TOPIK app** (grammar stories, then question types), with a foundation in front of it for someone who has just finished level 1A.
3. **Everything factual is checked.** Korean, meanings, folklore, and the numbers printed on cards. Real past TOPIK questions are never used.
4. **One look.** Everything is painted with Seedream from the same style text and the same reference pictures. Color changes only through masks on the accents, never as a tint over a whole picture. Everyone stands on the ground of the arena. Nothing that looks like an animated film, no enemies in the interface, no second hero.
5. **What has to be read stays whole.** Glitches tear pictures, frames and signs, never a Korean sentence, a card text or a question. How much breaks depends on the hero's health and on the setting.
6. **Songs play to the end** and then blend into the next one. Only the big moments own a single song; everything else has a pool.
7. **Phone first.** Every screen works with one thumb, on a slow connection and without internet.
8. **Nobody invents story.** What [WORLD.md](WORLD.md) marks as OPEN is the owner's to decide. Every new decision goes into it the same day.
9. **Never reorder or delete words in `data/study.json`.** Saves remember words by their position. Add new ones at the end.

## Where things are

The site is the `main` branch, served by GitHub Pages from the root folder. There is no bundler: `index.html` loads plain scripts in this order.

| File | Job |
|---|---|
| `js/core.js` | the rules: run, deck, fight, statuses, difficulty levels. No page code, so it also runs in Node |
| `js/cards.js`, `js/items.js`, `js/foes.js` | every card, engraving, relic, item, event, spirit, enemy and encounter |
| `js/map.js` | the map and the shop |
| `js/study.js` | what to ask next, spaced review, exam items |
| `js/stage.js` | the WebGL stage: backgrounds, fighters, light, particles, living paintings |
| `js/haunt.js` | the rogue AI over enemies, places and pictures: who breaks when and how |
| `js/infect.js` | the same for everything he sees of himself: health, cards, piles, signs, map |
| `js/juice.js` | what happens above the pages: sparks, cards that fly into the deck, the torch when a card is fixed, the eye that looks past a page |
| `js/post.js` | the four full-screen breaks on the enemies' side |
| `js/glitch.js`, `js/glitch-worklet.js` | the breaks you hear: the song gets stuck, sinks, tears; and the setting for all of it |
| `js/wipe.js` | every way from one place to the next, healthy and sick |
| `js/battle.js`, `js/rooms.js`, `js/pages.js`, `js/ui.js`, `js/main.js` | everything you see and touch |
| `js/audio.js` | music, voices, sounds |
| `js/cloud.js` | saves shared between devices through a secret gist on the player's own account |
| `js/offline.js`, `sw.js` | install, offline use, updates |
| `data/study.json` | all study content · `aud.json` where each voice clip sits in `audio/*.mp3` · `art.json` picture lists and accent colors · `songs.json` · `sfx.json` · `lines.json` which voice clip belongs to which story line · `anim.json` drawn clips · `img/units.json` size and feet of every figure · `live.json` living paintings · `fit.json` text sizes on cards |

`sw.js` is written by `tools/site/mksite.py`. Never edit it by hand, and always run that script after changing any file, or devices will not notice the update. A new version waits until the title screen, so nobody loses a fight to it.

The working files (study sources, original pictures, music and sound originals, the scripts that turn them into the game) live on the branch **`source`**.

## Working on it

Get the working files with `git fetch origin source && git worktree add ../source source`. Its README says how to turn the stored originals back into the folders that the scripts expect.

```
python3 -m http.server 8123            # in the game folder, then open localhost:8123
node build/truth.js cards              # plays every card once and prints what it really does next to what it says
node build/cards_test.js               # every card with every engraving: nothing may get stuck
node build/bot.js 80 .75 skill=.5 v=1  # 80 whole climbs by a robot that gets 75% right
node build/course.js 130 .75           # 100 days of study at 130 questions a day
bash build/voices.sh                   # after any change to a Korean line: records, packs, rebuilds the sounds
python3 sfx/mix.py                     # after a change to a sound recipe
bash site/push.sh "what changed"       # checks the code, builds and publishes
```

The `t/` folder has the browser robots (Playwright). They play in a real browser and take pictures on a computer, a tablet and a phone:

| Robot | What it is for |
|---|---|
| `auto.py size seconds seed act` | plays very fast by calling the game directly: finds errors and dead ends |
| `hand.py size seconds seed act` | plays with a real pointer, taps, drags, hovers and keys: finds what the fast one cannot |
| `view.py size name act:enemies:kind mode` | one picture of a fight (plain, hover, aim, tip, end) |
| `rooms.py size room[:act] …` | one picture of any room, page or question |
| `film.py`, `dom.py`, `chest.py` | a strip of pictures of a movement |
| `movie.py size name scenario fps`, then `look.py` | films real play in exact game time, picture by picture (`scenes.py` has the scenarios: a turn, one enemy, a room, the way from room to map to fight) |
| `cuts.py size out kinds` | every change of scene, moment by moment |
| `scan.py sizes languages` | opens every screen and lists text that is cut, tiny, overlapping, and buttons that are covered or too small |
| `asr/hear.py`, `asr/redo.py` | a speech recognizer listens to new recordings, and unclear lines are recorded again |
| `rec.py`, `mus.py` | record what comes out of the speakers, and check that songs play to the end |

**A mistake that only shows while a finger drags a card is invisible to a robot that calls functions.** Run `hand.py` before every push, and let `push.sh` check for undefined names.

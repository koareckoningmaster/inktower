# Start here

Notes for whoever works on 묵탑 Ink Tower next, person or AI. Read this page first, then the one you need:

| Page | What is in it |
|---|---|
| [DESIGN.md](DESIGN.md) | the world, the hero, how Korean powers the cards, picture, screen and sound rules |
| [STUDY.md](STUDY.md) | what is taught, in which order, where every sentence comes from, what was checked and corrected |
| [BALANCE.md](BALANCE.md) | targets, Slay the Spire 2 reference numbers, measurements, how to measure again |
| [TODO.md](TODO.md) | what is still open |
| [CHANGELOG.md](CHANGELOG.md) | what changed and why |

## Rules that never change

1. **Play drives study.** Nothing is a quiz screen that interrupts a game. Right answers make the hero stronger, wrong answers cost a little and come back later.
2. **The study order is the order of the TOPIK app** (grammar stories, then question types), with a foundation in front of it for someone who has just finished level 1A.
3. **Everything factual is checked.** Korean, meanings, folklore, and the numbers printed on cards. Real past TOPIK questions are never used.
4. **One look.** Ink, paper and one accent color per creature. Color changes only through masks on the accents, never as a tint over a whole picture. Everyone stands on the ground of the arena.
5. **Songs play to the end** and then blend into the next one. Only the big moments own a single song; everything else has a pool.
6. **Phone first.** Every screen works with one thumb, on a slow connection and without internet.
7. **Never reorder or delete words in `data/study.json`.** Saves remember words by their position. Add new ones at the end.

## Where things are

The site is the `main` branch, served by GitHub Pages from the root folder. There is no bundler: `index.html` loads plain scripts in this order.

| File | Job |
|---|---|
| `js/core.js` | the rules: run, deck, fight, statuses, difficulty levels. No page code, so it also runs in Node |
| `js/cards.js`, `js/items.js`, `js/foes.js` | every card, engraving, relic, item, event, spirit, enemy and encounter |
| `js/map.js` | the map and the shop |
| `js/study.js` | what to ask next, spaced review, exam items |
| `js/stage.js` | the WebGL stage: backgrounds, fighters, ink, light, particles |
| `js/battle.js`, `js/rooms.js`, `js/pages.js`, `js/ui.js`, `js/main.js` | everything you see and touch |
| `js/audio.js` | music, voices, sounds |
| `js/cloud.js` | saves shared between devices through a secret gist on the player's own account |
| `js/offline.js`, `sw.js` | install, offline use, updates |
| `data/study.json` | all study content · `aud.json` where each voice clip sits in `audio/*.mp3` · `art.json` picture lists and accent colors · `songs.json` · `sfx.json` |

`sw.js` is written by `tools/site/mksite.py`. Never edit it by hand, and always run that script after changing any file, or devices will not notice the update. A new version waits until the title screen, so nobody loses a fight to it.

The working files (study sources, original pictures, music and sound originals, the scripts that turn them into the game) live on the branch **`source`**.

## Working on it

```
python3 -m http.server 8123            # in the game folder, then open localhost:8123
node build/truth.js cards              # plays every card once and prints what it really does next to what it says
node build/cards_test.js               # every card with every engraving: nothing may get stuck
node build/bot.js 80 .75 skill=.5 v=1  # 80 whole climbs by a robot that gets 75% right
node build/course.js 130 .75           # 100 days of study at 130 questions a day
site/push.sh "what changed"            # build and publish
```

The `t/` folder on `source` has the browser robots (Playwright): they play in a real browser and take pictures on a computer, a tablet and a phone.

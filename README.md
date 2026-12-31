# 묵탑 Ink Tower

A Korean card-battle roguelike for the browser. You climb a tower that erased the words of a city, and win them back one fight at a time: every card carries a word, every enemy guards a grammar step, and right answers make your cards stronger.

**Play:** https://koareckoningmaster.github.io/inktower/

- Three acts, one hero, ink, type blocks and paper.
- Starts at beginner level and works up to TOPIK II level 4: 46 foundation steps, 14 listening scenes, 50 grammar stories, 42 question types and a list of 3,100 words, all with voices.
- Works on phones, tablets and computers. Add it to the Home Screen (iPhone: Share, then Add to Home Screen) and it runs full screen and without internet.
- A gentle climb for relaxed days and ten harder levels for later.
- No tracking, no ads, no accounts. Progress stays on the device. If you connect your own GitHub key, it is shared between your devices through a secret gist on your own account.

## Where things come from

| What | Source | License |
|---|---|---|
| Game code, cards, enemies, scenes, foundation steps | written for this game | all rights reserved |
| Grammar stories, question types, word list | from the [TOPIK II Picture Book](https://github.com/koareckoningmaster/topik) app | see that project |
| Korean voices | synthesized with Supertonic 3, Supertone Inc. They are not recordings of people. | BigScience Open RAIL-M |
| Music | made with Suno | |
| Sound effects | recorded with ElevenLabs (elevenlabs.io), mixed for this game by `tools/sfx/mix.py` | |
| Pictures | made with ChatGPT, then cut out and colored by hand-written tools | |
| Animation | drawn from those pictures with Higgsfield, then cut out, timed and colored by hand-written tools | |
| Fonts | Hahmlet, IBM Plex Sans KR, Noto Emoji (one-color signs) | SIL Open Font License 1.1 |
| Reading the connect code | jsQR (`lib/jsQR.js`) | Apache License 2.0 |
| Drawing the connect code | uqr (`lib/uqr.mjs`) | MIT |

No past TOPIK exam questions are used. TOPIK is run by the National Institute for International Education (NIIED), which has nothing to do with this game.

## Working on it

Start with [docs/START-HERE.md](docs/START-HERE.md). The originals and all tools are on the branch [`source`](https://github.com/koareckoningmaster/inktower/tree/source).

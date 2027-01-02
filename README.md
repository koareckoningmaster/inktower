# 신호 없음 · No Signal

A Korean card-battle roguelike for the browser. Seoul has gone dark for good. A sign maker who has lost his name climbs toward the last light in the city, and every card he plays carries a Korean word.

**Play:** https://koareckoningmaster.github.io/inktower/

- Three acts, one hero, 115 cards, 29 enemies: people, strays, and people with a rogue AI in the head.
- Right answers make your cards stronger. Every word, sentence and question has a voice.
- Starts at beginner level and works up to TOPIK II level 4: 46 foundation steps, 14 listening scenes, 50 grammar stories, 42 question types and a list of 3,100 words.
- Works on phones, tablets and computers. Add it to the Home Screen (iPhone: Share, then Add to Home Screen) and it runs full screen and without internet.
- A gentle climb for relaxed days and ten harder levels for later.
- Dark pictures, flashes and glitch effects with body horror. The settings turn them down or off.
- No tracking, no ads, no accounts. Progress stays on the device. If you connect your own GitHub key, it is shared between your devices through a secret gist on your own account.

The game used to be called 묵탑 Ink Tower. The address stayed the same, and so do all saves.

## Where things come from

| What | Source | License |
|---|---|---|
| Game code, cards, enemies, scenes, foundation steps | written for this game | all rights reserved |
| Grammar stories, question types, word list | from the [TOPIK II Picture Book](https://github.com/koareckoningmaster/topik) app | see that project |
| Korean voices | synthesized with Supertonic 3, Supertone Inc. They are not recordings of people. | BigScience Open RAIL-M |
| Voice of the last form, and the answer at the end | generated with ElevenLabs from library voices (Azrak, Ma Hyeon, Matthew Schmitz, Lord Nyx, Felix, Seolyeon, Sungbae, Minjun, Lisa, Miranda, Chaemong, Seulki, Sigma Centauri, Eva, Freaky Robot, Bartholomeus, Ancient Beast, Raging Rex, Alien, Gorex, Grumble) and the boss's own voice made with Supertonic, cut and mixed by hand | ElevenLabs terms, paid plan |
| Music | made with Suno | |
| Sound effects | recorded with ElevenLabs (elevenlabs.io), mixed for this game by `sfx/mix.py` | |
| Pictures | painted with Seedream through Higgsfield, then cut out and assembled by hand-written tools | |
| Animation and living paintings | made from those pictures with Higgsfield, then cut out, timed and colored by hand-written tools | |
| Fonts | Do Hyeon, Gugi, Black Han Sans, IBM Plex Sans KR, Noto Emoji (one-color signs) | SIL Open Font License 1.1 |
| Reading the connect code | jsQR (`lib/jsQR.js`) | Apache License 2.0 |
| Drawing the connect code | uqr (`lib/uqr.mjs`) | MIT |

No past TOPIK exam questions are used. TOPIK is run by the National Institute for International Education (NIIED), which has nothing to do with this game.

## Working on it

Start with [docs/START-HERE.md](docs/START-HERE.md). The originals and all tools are on the branch [`source`](https://github.com/koareckoningmaster/inktower/tree/source).

# Design

## The world

**묵탑, the Ink Tower.** One night a black tower drank every word of a talkative city. Shop signs went blank, books turned white, people forgot their own names. You are a carver of printing type. You have no name either. You climb with one carving knife, win the words back, and at the top you find that the first word the tower took was the name you had carved for yourself.

| Act | Place | Feeling |
|---|---|---|
| 1 | 물에 잠긴 골목, the drowned alleys | black water, wet stone, neon under the surface |
| 2 | 끊어진 장터, the severed market | masks, ropes, drums, a performance that never ends |
| 3 | 말 없는 궁, the wordless palace | empty throne, ink rain, soldiers made of ink |

The three spirits between the acts are 산신령 (the mountain spirit with the axes), 삼신할머니 (the grandmother who gives children) and 용왕 (the dragon king).

### The creatures come from real Korean stories

달걀귀신 has no face. 도깨비불 are goblin fires. 물귀신 pulls people under. 장승 are village guardian posts. 야광귀 steals shoes on New Year's night. 삼목구 is the three-eyed dog. A 도깨비 loves 씨름 wrestling and 메밀묵 buckwheat jelly. 장산범 copies voices. 이무기 is a serpent waiting to become a dragon. 각시탈 and 양반탈 are masks of the mask dance. 망태 할아범 carries children off in a net sack. 어둑시니 grows the more you look up at it. 창귀 is the ghost of someone eaten by a tiger and calls people by name. The rat that ate fingernails turns into the person it copied. 망나니 is the executioner who spits wine on his blade. 영노 eats noblemen, and a hundred of them make it a dragon. 전기수 are storytellers who stop just before the climax. 구미호 is the nine-tailed fox. 사관 write down everything the king does. 해태 knows right from wrong. 불가사리 eats iron. 강철이 scorches the fields it passes. Their fight rules are those stories: look at the 어둑시니 and it grows, answer right in front of the 해태 and its judgment is halved.

## The hero plays like the Silent

| In Slay the Spire | Here |
|---|---|
| Poison | 먹 Ink: soaks in at the start of the enemy's turn, then drops by 1 |
| Shivs | 활자 Type blocks: cost 0, 4 damage. Two or three of them spell a real word; finish the word and it stamps every enemy for 6 |
| Sly | 몰래 Sneaky: discard the card on your turn and it plays itself for free |
| Weak, Vulnerable, Frail, Strength, Dexterity, Thorns, Block | the same rules |
| Ancients | the three spirits |
| Enchantments | engravings, one per finished grammar ladder; the engraving's text *is* an example of that grammar |

## How Korean powers the cards

- Each turn offers one to three sentences. A right answer gives an **각인 Imprint** (the next attack or block card is 50% stronger). Answering by ear alone gives one more.
- Every card carries a word. Win it back twice and the card gets a permanent engraving mark (+2, up to three times).
- A finished grammar ladder can be engraved on a card.
- Bosses have two gates. At each gate they ask real-style listening questions; right answers break the gate.
- Enemy plans can be hidden behind spoken Korean in later acts.
- Chests hold idioms and proverbs, and those become cards that do what the idiom says.
- The camp has a review by the fire, the peddler haggles, and the carved wall gives a reward for reading.

## Screen rules

- What an enemy will do, what a card will do and why a number changed is always visible: intents, damage previews, status marks when something is applied, ticks down or wears off, colored numbers for raised and lowered values.
- Attack red, skill teal, power gold, idiom green, trouble violet: a card's kind is clear before a word is read.
- Any Korean word can be tapped for its meaning. Inside an open answer, press and hold (or hover).
- Korean and English sit together; the settings can hide either one.
- Motion has weight: wind-up, strike, a short stop on impact, recoil. Nothing just fades when it can be cut, torn, stamped or poured.

## Picture rules

- Everything is drawn as ink on paper: brush line, dry strokes, splatter. Particles come from one painted sheet, no soft circles or sparkles from another style.
- One accent color per creature, applied through a mask on the accent parts only (`art.json`, `tone`). `gpt/tint.py` finds true red paint and changes its hue; skin, wood, paper and shadow stay as painted.
- Fighters have feet on the arena floor; `art.json` stores where the feet are.
- A dark frame (roofs, cloth, pillars, reeds) stands at the edges of every arena, `stage.front()`. It is drawn **behind** the fighters and far out, so it never hides a figure.
- Bars, plates, ribbons, scrolls and tooltips are painted parts, cut by `gpt/p3fx.py ui`. Text on them is bone white with an ink edge.
- No colored emoji. Signs inside study texts are printed in one color (`font/inkemoji.woff2`, made by `build/inkemoji.py`), icons in the interface are painted.
- Pictures are ordered in packs from ChatGPT. The prompts and the scripts that cut out, color and pack them are on the `source` branch.

## Motion

- **Drawn clips**: 109 of them, for the hero's twelve moves and for the attack, power move and defeat of all 29 enemies. A key pose from ChatGPT is the first and last picture, Higgsfield draws what happens in between on green, `anim/cel.py` cuts it out and picks the frames that carry the blow. `data/anim.json` says which frame is the hit.
- **Living paintings**: ten quiet films (title, campfire, peddler, chest, the three spirits, victory, defeat). They never loop. Each one plays once, two to three times slower than it was filmed, fades back into the still, rests 12 to 21 seconds and then stirs again (`stage.roll()`, `stage.again()`). `anim/mkscenes.py` writes the orders, `anim/live.py` gives them the game's colors, `anim/slow.py` makes the slow version with new in-between pictures from the movement itself. A slow phone simply shows the still.
- **Event and story paintings** move by themselves: cloth, leaves and sky in the wind, lamps, water, haze (`stage.pic()`, shader `evF`). The wind comes in slow breaths with calm between.
- The video service darkens shadows and leaves a green shine on greys. `cel.py` and `live.py` compare the first frame with the picture that was sent and with the still in the game, and undo it frame by frame.
- **One place gives way to the next** in `js/wipe.js`. The old view is covered, the next place is built behind the cover, then it opens. Every place has its own ways and the same one never comes twice in a row: ink that closes in on the picked spot of the map, eight black cuts, one stroke of the blade, paper that tears or burns, brush strokes, mist, a wave, a flight of magpies, patchwork curtains for the peddler, talismans for elites, the great gate for bosses, closing eyes for sleep, ink that runs down after a defeat, daylight after a win. Between two acts he climbs past the roofs of the tower. The map is a scroll that unrolls over the room, and the view dives into the picked spot. Each way has a sound of its own (`w_*` in `sfx/mix.py`). Entrances of the new place wait for `MT.opened`.
- Cards that vanish burn, gold and relics fly to their place, numbers count up.
- “Light” graphics in the settings switches the videos and most particles off.

## Sound rules

- Every effect is a recording or layered from recordings (`sfx/mix.py`: 137 sounds, 422 takes, so nothing repeats exactly). Paper, wood, metal type, ink, drum, bell and breath are the materials. Each of the 29 creatures has a voice of its own (`v_*`, `VOICE` in `battle.js`).
- Right answers climb a five-tone scale while the streak lasts. That is the only sound that is allowed to be a tune.
- Eight backgrounds (rain, market, palace, fire, forest, water…) lie under the music (`sfx/amb.py`).
- Music: 30 songs in 13 pools, 가야금, 거문고, 피리, 장구, 징 over dark slow electronics. A song plays to its last note and then blends into the next one of its pool; after an elite or a shop the song before goes on where it stopped.
- Voices always win: music ducks while Korean is spoken.
- All Korean is spoken by Supertonic 3, the voices of the Hanja app, at one calm pace whoever speaks: about 3.8 syllables a second for short words, 4.4 for longer ones, 5.1 to 5.4 in sentences (`build/voice.py`). Yes/no questions are recorded until the voice rises at the end. The settings have a slider for the speed.
- The story is spoken. `build/story.js` collects every line from the game code and gives it a speaker; `MT.tell` in `ui.js` plays it and lights up the line. **After changing a story line, run `build/voices.sh`**, or the new line stays silent.

## Comfort

What Slay the Spire players expect and what is here: damage preview on the health bar with a cross when it is enough, the sum of what will hit you, marks when a status is applied, ticks down or wears off, tips on everything, the three card piles with explanations, turn counter, “show carved” in every card list, drawing on the map, fast modes, saved sign, last 24 climbs with their decks, keyboard keys. Nothing happens on a slip of the finger: a card has to leave the hand first.

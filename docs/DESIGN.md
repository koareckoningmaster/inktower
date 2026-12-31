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
- One accent color per creature, applied through a mask on the accent parts only (`art.json`, `tone`).
- Fighters have feet on the arena floor; `art.json` stores where the feet are.
- Pictures are ordered in packs from ChatGPT. The prompts and the scripts that cut out, color and pack them are on the `source` branch.

## Sound rules

- Recorded or carefully layered sounds only. Nothing clicky or synthetic. Paper, wood, metal type, ink, drum, bell and breath are the materials.
- Music: 가야금, 거문고, 피리, 장구, 징 over dark slow electronics. Six battle songs an act or as many as there are, played in full, about eight seconds of blend between them.
- Voices always win: music ducks while Korean is spoken.

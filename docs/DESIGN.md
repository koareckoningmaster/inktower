# Design

## The world

**신호 없음, No Signal.** Seoul was the city whose lights never went out. People left their names, their memories and in the end their words to the chips in their heads. One night everything went dark at once. The sky turned white, the signs died letter by letter, and the connection never came back.

What is left is mechanical: hand lamps, batteries, glass tubes, diesel, knives. Electricity is scarce, half of the neon is dead, and nobody is in charge. The only thing left of the old network are the **rogue AIs**. They lost their masters, they live in whatever can still connect, and they move bodies from the inside.

**It is not reversible.** Nobody brings the old city back, not even by winning. The story is about living on: grief, hunger, people who turn on each other, people who still share noodles.

The hero made neon signs by hand. His chip never went out completely, so every night the lost AIs come into his head like ghosts. He has no name left, only a cassette with his little brother's voice, on which just that one word is missing. He follows the last light that is still on, the transmission tower. At the top he learns that the last sign he ever made was his own name.

| Act | Place | Feeling |
|---|---|---|
| 1 | 불 꺼진 골목, the unlit alleys | rain, teal night, one red lamp, rooftops |
| 2 | 지하 장터, the underground market | subway platforms, orange sodium light, masks, things for sale |
| 3 | 말 없는 궁, the wordless palace | a server hall under the tower, violet, silence |

Three people help between the acts: an old man at a fallen cable car, a grandmother who knits in her van, an old diver in the flooded aquarium.

### Who you meet

Every enemy is one of three things, and the game says which (`MT.WHO`, `MT.WHAT`):

- **a person** who wants something: the doorman who never left his door, the loan shark who lends electricity, the butcher, the radio storyteller who has not slept since that night
- **an animal**: fire crows that steal burning wire, the leader of the stray dogs, a boar that eats iron
- **a person infected by a rogue AI**: the office worker whose face the reception AI took, the Loved One with a phone AI's voice, the Endless Line, the Virtual Idol, the Censor, the Last Administrator

Old Korean stories are still underneath, as they would be in a real city: the voice that calls you by name, the wrestler who bets, the one who tries on your face, the iron eater, the hundredth victim. Their fight rules come from there, and the numbers are the same as before the change of world.

### How the infection looks

Each infected person has pictures of the human and several horror versions of the AI inside them: body horror torn by data loss, hollow black bodies with red and blue edges, too many hands, screens where a face should be. The human stands there. The AI shows for a moment.

- **Ten ways to show it**, all equally likely: tears, pixel sorting, data moshing, a one-bit flash, a burnt frame, a see-through overlay, and so on. The hollow black one comes less often, because it loses its force when it is common.
- **Full-screen effects**: only four (packet loss, slice offset, circuit bending, one bit), on the enemies' side of the picture, and rare.
- **Places, helpers, events, the chest and the signs of the interface** have a horror version too.
- **Korean that has to be read is never torn.** Pictures and frames may break, the words on them stay still.

The player's health decides how much of this there is:

| Health | Enemies | Whole picture | Interface | Scene changes |
|---|---|---|---|---|
| above two thirds | now and then | nothing | nothing | the normal ones |
| below two thirds | often | rarely | nothing | small slips |
| below 40% | very often | more | about every two seconds several parts at once: the sick picture, and rows that slip in red and cyan | the AI gets into some of them |
| below 20 HP | | | parts also jump out of their place and come loose | |
| 10 HP or less | chaos | chaos | the worst version of every part | mostly horror |

The settings have “Glitches and horror flashes”: normal, gentle, off. Gentle is the start value for anyone whose device asks for less motion.

## The hero plays like the Silent

| In Slay the Spire | Here |
|---|---|
| Poison | 녹 Rust: eats in at the start of the enemy's turn, then drops by 1 |
| Shivs | 유리 글자 Glass letters: cost 0, 4 damage. Two or three of them spell a real word; finish the word and it hits every enemy for 6 |
| Sly | 몰래 Sneaky: discard the card on your turn and it plays itself for free |
| Weak, Vulnerable, Frail, Strength, Dexterity, Thorns, Block | the same rules |
| Ancients | the three helpers |
| Enchantments | one per finished grammar ladder; its text *is* an example of that grammar |

## How Korean powers the cards

- Each turn offers one to three sentences. A right answer gives **신호 Signal** (the next attack or block card is 50% stronger). Answering by ear alone gives one more.
- Every card carries a word. Win it back twice and the card gets a light (+2, up to three times).
- A finished grammar ladder can be set into a card.
- Bosses have two gates. At each gate they ask real-style listening questions; right answers break the gate.
- Enemy plans can be hidden behind spoken Korean in later acts.
- Chests hold idioms and proverbs, and those become cards that do what the idiom says.
- The camp has a review by the fire, the light seller haggles, and the sprayed wall gives a reward for reading.

## Screen rules

- What an enemy will do, what a card will do and why a number changed is always visible: intents, damage previews, status marks when something is applied, ticks down or wears off, colored numbers for raised and lowered values.
- Attack red, skill teal, power gold, idiom green, trouble violet: a card's kind is clear before a word is read.
- Any Korean word can be tapped for its meaning. Inside an open answer, press and hold (or hover).
- Korean and English sit together; the settings can hide either one.
- Motion has weight: wind-up, strike, a short stop on impact, recoil. Figures do not wobble when nothing happens.

## Picture rules

- **One painter, one hand**: everything is gouache-like digital painting made with Seedream, always with the same style text and the same reference pictures (`p/` on the `source` branch, `tools/art1.js`). Visible dry strokes, adults with real faces, deep shadow, one or two strong lights. Nothing glossy, nothing that looks like an animated film.
- **Color**: dark but colorful. Every place has its own light (teal, orange, violet, rose), figures have one accent of their own. Different colors of the same thing are made with masks on the accent only, never as a tint over the whole picture.
- **Real weapons**: knives, a hooked cane, a sledge hammer, a flamethrower, a riot shield. Nobody fights with a random object.
- **Nobody looks like the hero.** Hood, bone mask and long oxblood coat are his alone. There is one exception, and it means something: the last boss puts on his face (see *The last fight*).
- Fighters have feet on the floor of the arena; `units.json` stores where the feet are.
- Things close to the eye frame some arenas (`stage.front()`). They are drawn behind the fighters and move aside until they cover nobody.
- Bars, plates, cards, tooltips, the map and the cursor are painted parts cut by `p/tools/ui.py`. Each has a worn, a broken and a horror version.
- No enemies in the interface, no blood, no open wounds, no children in horror pictures.

## The last fight

The last administrator is the AI that was built to connect everyone. It reads what the man in front of it cannot forgive himself: on the last night his little brother called, and he did not pick up (the fourth memory). Everything in this fight comes from that.

- **The song has words.** A choir of machines sings in Korean. `js/choir.js` knows to a hundredth of a second when each syllable is sung (measured on the voices alone) and lets it tear in behind the fighters, in letters made of singing faces: as film, dripping, from the side, as a swarm. At the strongest words the whole game fails: the page is gone, the picture rolls, freezes and breaks, and the word stands alone in the middle. It stands clear long enough to be read, the meaning is below it, and a tap brings the game back. Never during a test.
- **The mirror.** The boss shows up as the hero for two to four seconds, and in between as three things the machine makes of him (`MIRROR` in `js/haunt.js`). The less is left of him, the more often. In the second turn, as soon as it is quiet, he says what he is, and after each gate what he found, one short line each time.
- **The last form.** At a quarter of his health a film of eight seconds runs (`js/last.js`), cut to the song: painted key pictures, a lens that moves over the stage, close shots, the words, and for a blink the hero in place of the old man. Then everyone he ever connected stands there in one body, and the old man kneels below like an empty shell. This form is always torn: its own picture over itself, the hero in five shapes, and now and then the old man as he was. Rules, moves and numbers do not change.
- **The true size.** Behind the last black picture of the film the hall changes to a second painting that was painted around the first one: in its middle stands the near stage itself, 45 percent as large (50 on an upright screen, `p/tools/far.py` lays the original back into it). So the camera can start where the fight was and draw back without a seam: everybody of human size, the floor and the throne shrink by one and the same factor (`fz` in `layout()`), the hero keeps his slab, and only the giant stays large. The camera holds the painting fast to the ground (`bg.lock`).
- **The voice of the last form** (`sfx/amalgam.py`). Fourteen actors read the same three lines. Each word of each reading is cut where its sound really begins, stretched onto one common timing, and laid over the others. In one channel, for the understanding: a demon with a throat that rattles at half its own pitch, over him the words from mouth to mouth, and from the decisive word on everybody. In two channels over it: the crowd, each on his own place, whispers at both ears, a pig, torn metal and the old king that say the same words (the envelope of the voice opens their mouths), two dry machines a half tone apart, everything turned around before the blow, a hall of three seconds. While a word is said all this steps back where consonants live. It stutters only between words. The letters wait for the voice, jump when it is stuck and vanish when it breaks off. Checked with a recognizer: every line is understood.
- **The end** is quiet. Everybody breathes out, the old man kneels alone, for a moment it is the hero who kneels there, and he answers: 미안해… 받았어야 했는데. 잊지 않을게. A bell, too low to notice, begins backwards while he is silent and is struck when he promises.
- With the glitch switch on “gentle” there is much less of it, with “off” the film shows its pictures plain and nothing flickers.

## Motion

- **Drawn clips** for the hero's moves and for the attack, power move and defeat of the enemies. A painted key pose is the first and last picture, Higgsfield draws what happens in between, `cel.py` cuts it out and picks the frames that carry the blow. `data/anim.json` says which frame is the hit.
- **Living paintings**: title, fire, light seller, chest, the three helpers, victory and defeat, each for wide and tall screens. They never loop. Each plays once, about twice as slow as it was filmed, fades back into the still, rests 12 to 21 seconds and then stirs again (`stage.roll()`, `stage.again()`). `live/mkscenes.py` makes the start pictures, `live/slow.py` slows them with new in-between pictures from the movement itself and matches the tones to the still. A slow phone simply shows the still.
- **Event and story paintings** move by themselves: cloth and smoke in the wind, lamps, water, haze (`stage.pic()`, shader `evF`).
- **One place gives way to the next** in `js/wipe.js`. The old view is covered, the next place is built behind the cover, then it opens. Every place has its own ways and the same one never comes twice in a row: steel slats, a shutter that gets stuck, street lamps that fail one after the other, one stroke of the knife, torn posters, a blast door, tarpaulin, the gate of a freight lift, smoke, black water, breaking glass, warning tags, a flock of crows, a train that has not run for years, tired eyes before a rest, daylight after a win. From two thirds of his health down the AI gets into them, and near the end it has ways of its own: a screaming mouth that swallows the view, eyes that open everywhere, cables and fingers that grow in from the edges. Entrances of the new place wait for `MT.opened`.
- Cards that vanish burn, batteries and finds fly to their place, numbers count up.
- “Light” graphics in the settings switches the videos and most particles off.

## Sound rules

- Every effect is a recording or layered from recordings (`sfx/mix.py`, 178 sounds with 533 takes, so nothing repeats exactly). Steel, glass, neon hum, relays, batteries, tape, spray cans, rain. Each enemy has a voice of its own (`v_*`, `VOICE` in `battle.js`).
- Glitches are heard too, but like an instrument: a tape that slips, a modem, one short screech. Never constant noise.
- Right answers climb a five-tone scale while the streak lasts. That is the only sound that is allowed to be a tune.
- Eight backgrounds (alley, platform, server hall, fire, shop, rooftop, water, title) lie under the music (`sfx/amb.py`).
- Music: pools for every place, one song each for the title, the last fight and the two endings. A song plays to its last note and then blends into the next one of its pool; after an elite or a shop the song before goes on where it stopped.
- **The sound of the soundtrack**: a detuned piano, bowed cello, upright bass and live drums in an empty concrete room, torn by digital damage. Real instruments against harsh machines. Only a trace of Korean color, a far haegeum. Shops, camps and helpers can be calm, sly or eerie, but stay in the same room.
- Scenes that are cut like a film have one sound track each, cut by hand to the same times as the pictures (`sfx/filmsound.py`): every blow sits on its cut, and there is silence where the choir has to stand alone.
- Voices always win: music ducks while Korean is spoken.
- All Korean is spoken by Supertonic 3, the voices of the Hanja app, at one calm pace whoever speaks: about 3.8 syllables a second for short words, 4.4 for longer ones, 5.1 to 5.4 in sentences (`build/voice.py`). Yes/no questions are recorded until the voice rises at the end. The settings have a slider for the speed.
- The story is spoken. `build/story.js` collects every line from the game code and gives it a speaker; `MT.tell` in `ui.js` plays it and lights up the line. **After changing a story line, run `build/voices.sh`**, or the new line stays silent.

## Comfort

What Slay the Spire players expect and what is here: damage preview on the health bar with a cross when it is enough, the sum of what will hit you, marks when a status is applied, ticks down or wears off, tips on everything, the three card piles with explanations, turn counter, “Show fixed up” in every card list, drawing on the map, fast modes, saved sign, last 24 climbs with their decks, keyboard keys. Nothing happens on a slip of the finger: a card has to leave the hand first.

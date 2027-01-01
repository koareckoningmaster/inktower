# Balance

## The idea

Slay the Spire 2 is the measuring stick. The hero's cards are priced like the Silent's, statuses follow the same rules, rewards and prices are the same size. On top of that, Korean makes the hero stronger, so enemies have to be stronger too: a player who answers well should feel like a very good Silent player, and a player who guesses should feel the city push back.

**Target for the normal climb at 75% right answers**

| Player | Wins | Health lost in a normal fight / elite / boss |
|---|---|---|
| plans every turn | 85–90% | about half of what the same player loses in Slay the Spire 2 |
| plays with some care | 60–65% | 3–8 / 10–15 / 20–25 |
| plays by feel | 20–25% | 5–12 / 20 / 30 |

Fights should last 4–5 turns (normal), about 6 (elite), 8–10 (boss). A climb is about 125 turns, 270 right and 90 wrong answers.

## How it is measured

`build/bot.js` is a robot that plays whole climbs with the real rules. It copies the fight, tries many orders of its cards, lets the enemy act in the copy, and keeps the line that should cost the least health. It never looks at the draw order. `skill=1` plans, `skill=0` plays by feel, values between mix the two. The first number after the count is the share of right answers.

```
node build/bot.js 80 .75 skill=.5 v=1          every fight in a table
node build/bot.js 80 .75 stage=5               a higher difficulty level (−1 is the gentle climb)
node build/bot.js 80 .75 beg=1                 someone who has just finished level 1A
node build/lab.js decks                        reference decks from the middle of robot climbs
node build/lab.js card 2 260 chain,build       health saved per fight in act 2 by three copies of a card
node build/lab.js relic 2 200 all              the same for one relic
node build/bot.js 60 .75 tweak=build/sts2.js   enemies with the published Slay the Spire 2 numbers, no study bonuses
```

80 climbs give a win rate that is right to about ±10 points; the lab numbers are right to about ±1 health.

## Slay the Spire 2 numbers used as a reference

From slaythespire.wiki.gg (December 2026). Damage per turn of the cycle.

| Enemy | HP | Cycle |
|---|---|---|
| Nibbit (act 1) | 42–46 | 12 / 6 + 5 Block / +2 Strength |
| Vine Shambler | 61 | 6×2 / 8 + Tangled / 16 |
| Mawler | 72 | 14 / 4×2 / 3 Vulnerable |
| Byrdonis (elite) | 81–84 | 17 / 3×3 |
| Bygone Effigy (elite) | 127 | sleeps, +10 Strength, then 13+10 each turn |
| Vantom (boss) | 173 | 7 / 6×2 / 27 + 3 Wounds / +2 Strength, Slippery 9 |
| Ceremonial Beast (boss) | 252 | 18 with +2 Strength each turn, stunned at 150 HP |
| Hunter Killer (act 2) | 121 | 17 / 7×3 |
| Spiny Toad | 116–119 | +5 Thorns / 23 / 17 |
| Infested Prism (elite) | 161 | 15 / 15 / 5×3 / 8 + Vulnerable |
| Insatiable (boss) | 321 | 8×2 / 28 / +2 Strength / 8×2 |
| Frog Knight (act 3) | 191 | 13 / 21 / +5 Strength / 35, Plating 15 |
| Owl Magistrate | 234 | 16 / 4×6 / Soar / 33 + 4 Vulnerable |
| Slimed Berserker | 266 | 10 Slimed / 4×4 / 3 Weak + 3 Strength / 30 |
| Mecha Knight (elite) | 300 | 25 / 8 + 4 Burn / 15 Block + 5 Strength / 35 |
| Test Subject (boss) | 100 + 200 + 300 | 20, 14 / 10×3 and one hit more each time / 10×3, 45, 3 Burn + 2 Strength |

Rewards: 10–20 gold from a normal fight, 35–45 and a relic from an elite, 100 and three rare cards from a boss, a relic and 42–53 gold in a chest. Resting heals 30%. The spirits heal fully between acts. The shop has 5 cards, 3 relics, 3 items (48–58 common, 60–72 uncommon, 82–96 rare) and one removal (75 gold, 25 more each time). Card rewards: 3% rare with a growing chance, 37% uncommon; elites 10% and 40%.

## What was found

1. **The enemies were as hard as the real ones, the hero was twice as strong.** With the study bonuses switched off, the robot won 3% against these enemies and 2–3% against the published Slay the Spire 2 numbers. With them it won 81–98%.
2. **What the bonuses are worth** (win rate of the careful player with all of them 89%): without the lights from won words 49%, without grammar on cards 47%, without Signals from sentences 56%, without the finished words of the glass letters 81%.
3. **Right answers matter as intended**: 35% right → 23% wins, 50% → 55%, 60% → 73%, 75% → 89%, 90% → 95%.
4. **Two enemies could stall a fight** for up to 60 turns (endless thorns, block that never goes away). Both have a new cycle.
5. **Vulnerable on the hero wore off before the enemies hit.** It now follows the original rule: it lasts through the enemy's turn.
6. **Glass letters were too good.** Finishing a word gave 6 damage to everyone *and* a card, so each word paid for itself. In act 1 three copies of 연속 saved 8.6 health per fight, twice as much as the next card. The word now deals the damage only.

## Where it stands now (December 31, 2026)

The change of world did not touch a single number. Measured again after every text, picture and sound was replaced, 80 climbs each, 75% right answers:

| Player | Wins | Before the new world | Target |
|---|---|---|---|
| plans every turn | 85% | 80–84% | 85–90% |
| some care | 70% | 74% | 60–65% |
| by feel | 21% | 18% | 20–25% |
| just finished level 1A, some care | 64% | 67% | |
| gentle climb, some care | 98% | | |

January 1, 2027: six new “?” rooms and a few more “?” on the map (weight 30 instead of 25, normal fights 40 instead of 44). 80 climbs each: plans 86%, some care 66%, by feel 24%, just finished level 1A with some care 70%. A climb meets 2.5 stories and 3 walls with writing.

After 24 new relics and 16 new items, 200 climbs each: plans 83%, some care 65%, by feel 13%, just finished level 1A with some care 62%. What was too weak or too strong was changed until the win rate stood where it was: the bicycle gives energy every 6 attacks (not 10), the ticket rides 5 times, knitting needles make cards that are already fixed up. The robot cannot use the ticket or run away, so both are worth more in real hands.

With other shares of right answers (some care, measured before): 50% right → 37% wins, 60% → 57%, 90% → 78%. Just finished level 1A with 60% right: 42%, on the gentle climb 85%. Level 3: 48%. Level 6, planning every turn: 52%. Level 10: 10%.

Health lost per fight at 75% right (plans / some care / by feel):

| | normal | elite | boss |
|---|---|---|---|
| act 1 | 1 / 2 / 4 | 6 / 12 / 22 | 18 / 21 / 32 |
| act 2 | 4 / 5 / 9 | 6 / 6 / 19 | 13 / 13 / 27 |
| act 3 | 3 / 4 / 9 | 7 / 6 / 23 | 13 / 16 / 35 |

Normal fights last 4 to 5 turns, elites 6, bosses 8 to 11. A climb is about 120 turns with 250 to 270 right and 85 to 90 wrong answers.

About three climbs in eighty of the planning robot end in a fight it refuses to finish. That is the robot, not the game.

## Difficulty levels

Each win opens the next level; every level keeps the rules of the ones before it.

| Level | Rule |
|---|---|
| gentle | enemies hit 25% softer; does not open levels |
| 1 | more elites on the map |
| 2 | enemies have 10% more HP |
| 3 | enemies hit 10% harder |
| 4 | 25% less gold |
| 5 | a Worry in the starting deck |
| 6 | elites get another 10% HP and damage |
| 7 | resting heals 22% instead of 30% |
| 8 | between acts only 80% of lost HP comes back |
| 9 | bosses get another 10% HP and damage |
| 10 | every enemy starts with 1 Strength |

## Card prices

One energy buys about 6 damage or 5 Block in a basic card, 8–9 in a common one, 10–12 with a condition in an uncommon one. Drawing a card is worth about 4 damage, one Weak or Vulnerable turn about 3, a Signal about 3–4, one Rust on an enemy that lives three more turns about 2.5. Cards that heal vanish, and heal little: health is what a climb is paid with.

After changing a card, run `node build/truth.js cards` and the lab. In act 2 three copies of a common card should land between −3 and +2 health saved, an uncommon one between −3 and +3, a rare one up to +5 (a card also costs you a draw, which is why ordinary cards sit slightly below zero in a finished deck).

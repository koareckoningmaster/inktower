# Known problems, and things that only look wrong

## Known problems

- **"너도 들어와" is hard to understand by ear** in the voice of the last form. The letters on the screen carry it. A speech recognizer without any hint misses it more often than the other two lines.
- **No sound was ever judged by a human ear on this side.** Loudness, words and mood were only measured. The owner's ear decides; he has approved the voice of the last form and his chosen songs.
- **Example sentences are missing for the last 1,350 words** of the list. Nobody meets them in the first hundred days.
- **No native speaker has read the texts** that were written for this game.
- **Two devices at the same time on a slow line** were never tried with two real phones.
- **A new version waits until the title screen.** Somebody who never goes back there keeps playing the old one. Closing and opening the game helps.
- **Very old phones** show fewer effects and stills instead of moving paintings.
- **Three song titles on the screen still use old-world words** (see WORLD.md, section 13). Waiting for the owner.
- **The CHANGELOG of older days uses the words of its time.** It is history, do not rewrite it.

## It looks wrong, but it is meant to be so

| What you see | Why |
|---|---|
| Ids and file names from the old world: `en_egg`, `boss_mukwang`, `sp_dragonking`, `ink`, `well` | Saves, pictures and sounds are tied to them. Only what a player sees was renamed |
| The address and repository are called `inktower`, the gist with the save "묵탑 Ink Tower save" | A new name would cut every device off from its save |
| The interface tears, slips sideways and comes loose | The hero's health is low. From two fifths down, worse below 20 points, chaos at 10 |
| Enemies turn into something else for a blink, and so do helpers, the chest and the icons | That is the AI. Pictures may break, Korean that has to be read never does |
| The whole game seems to crash in the last fight | The choir sings its strongest words. A tap brings the game back |
| The song gets stuck, sinks or stops | Glitches of the song. It runs on afterwards. It never stumbles while somebody speaks |
| The last boss looks like the hero | The mirror. The only one who may |
| The hero is suddenly tiny | The last form is gigantic. Floor, throne and hero shrink by the same measure |
| The boss's hits are quieter than other blows | Wanted by the owner: song, choir and voices stand in front |
| Paintings of helpers and the light seller move once and then stand still for a while | Wanted by the owner. They must not loop |
| The same song title twice, once with "Alt. Ver." | Two takes that take turns, so long sessions stay fresh |
| A song goes on after the fight is over | Songs play to their end and then blend |
| 회로 부적, 말 없는 궁 | Allowed words, see WORLD.md |
| Proverbs and folk tales in the study texts | TOPIK content is never changed for the story |
| The hero's name is 한이름 | It means "one name" and stands there until the player types his own |
| The voice of the last form falls apart between its words | Words and glitches come one after the other, on purpose: a glitch under a word hides both |

## Lessons that cost time

- **The voice of the last form:** one single take has to say the words. Two takes at once already blur the consonants. Never put a stutter between two syllables of the voice that carries the word. Glitches under the words have to be so quiet that they no longer scare; between the words they can be as loud as they like.
- **Machine listeners are bad judges of taste.** One language model always praised the fourth clip, whatever it was. The sound comparison in `sfx/critic.py` repeats its numbers but stops telling things apart once a voice is cut very fast. Speech recognition (without a hint) is useful to check whether words are heard.
- **Suno:** what works for glitches is a mashup or cover with the song No Signal. Prompts alone lose the theme. Covers with lyrics get a pop singer. For a robot choir: first an unaccompanied choir, then a mashup with it. Key of the last fight: C minor.
- **Films** (`t/fullfilm.py`, `t/voicefilm.py`) run in exact game time and take about ten times as long as the scene.
- **Recordings from ElevenLabs** must not go into either branch by themselves, only the finished mixes.

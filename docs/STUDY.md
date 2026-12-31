# Study

## What is taught, in order

1. **Foundation** (written for this game): 46 steps from the last pages of level 1A up to level 2B, 14 listening scenes, 28 short exam items for the boss gates.
2. **The 50 grammar stories** of the TOPIK app, in the app's order (two series of 25). Each is a ladder from one tiny sentence to a question of real test difficulty.
3. **The 42 question types** of the TOPIK app, in the app's order: listening, reading and writing types with short ladders. 66 exam-style listening items for the boss gates, 40 idioms, proverbs and culture words, 50 product advertisements.
4. **3,100 words**: 157 words of level 1A are only checked, not taught; the rest arrive when the lessons need them, then the TOPIK list. Every word has a voice, a meaning and its Chinese root where it has one. The first 1,500 words in the order of the game, more than a hundred days of play, also have an example sentence with a voice; after that about half of them do.

New material is measured per day (settings), reviews use growing gaps, and a word or ladder that was missed comes back the next day. The order for a word is: meaning → by ear → the other way round → spelling → in a sentence.

## Where it comes from

The grammar stories, question types, exam items, idioms, advertisements and the word list come from the TOPIK II Picture Book app and keep its order. The foundation, scenes, beginner exams, beginner examples and all game text were written for this game. No past exam question is used anywhere.

## The check of December 31, 2026

Every line was read again: 46 + 14 + 50 + 42 ladders, all exam items, 40 phrases, 50 advertisements, 3,100 words with meanings and roots, all examples, about 5,500 tap meanings, every card, relic, item, status, event, enemy, engraving and menu text. `build/truth.js` played every card, item and engraving once and the printed numbers were compared with what happened.

Corrected (script `build/fix/fix1.js`, `fix2.js`):

- 7 grammar stories had no meaning in the title; the spoken endings had none either.
- 18 notes pointed at numbers like “#19” that do not exist in the game; five exam notes spoke of ①②③ although the choices are shuffled.
- “Where does this sentence go?” hid the sentence during reviews.
- Space food: the example said it is made saltier and contradicted its own answer. It now says the taste is made stronger.
- 수라상: “usually twelve side dishes” is disputed by historians. The Korean now only says it was the king's table of the Joseon era.
- 가장, 전하다, 구두, 팔, 무리, 과정, 사과하다 carried the Chinese root of a different word that sounds the same; 일정하다 had 日 instead of 一.
- Ten examples used another word with the same sound (팔 in 팔리다, 무리 in 아무리, 관리 the official instead of 관리 the care).
- Two glosses said “she” for a man, two translations were comments instead of translations, one line had a doubled honorific.
- Every answer choice now shows its meaning after you answer. Before, the meanings were missing on the test-level steps, or shown early and gave the answer away.
- 122 basic words that had no example sentence got one with a voice, and about 940 words inside example sentences got a tap meaning.

- Later the same day 199 more sentences for the words after the beginner list (`fix/ex3.txt`, `fix3.js`), with 286 tap meanings.

- A speech recognizer (Whisper) listened to all 1,395 sentences that were recorded for this game and wrote down what it heard. Apart from numbers written as digits it understood all but a handful word for word. Three unclear lines were recorded again (`asr/redo.py`). Real sound-alikes such as 색의 and 세계 stay as they are.

**Not done:** no native speaker has read the text written for this game. The voices are synthetic. If a sentence sounds odd to a teacher, the teacher is right.

## What the game can and cannot do for TOPIK II

At 130 questions a day the course reaches the end of all grammar and question types before day 100, with about 700 to 950 words met. Level 4 needs roughly 3,000 or more words, so the game should be played next to the TOPIK app and a word deck, not instead of them.

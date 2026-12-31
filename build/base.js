/* The foundation: everything between "just finished 1A" and the first TOPIK II grammar.
   Written for this game. Each ladder starts from a sentence he can already read and adds one small thing at a time.
   rung: [korean, english, highlight, note, question, [options, first one is right], why] */
const F=[],B=[],Y=[];
const f=(g,m,kid,rule,trap,r)=>F.push({id:'f'+String(F.length+1).padStart(2,'0'),n:F.length+1,g,m,kid,rule,trap,r});
/* ---------- 1B ---------- */
f('-(으)ㄹ 거예요','will, going to','This is how you talk about the future. It has not happened yet, but you plan it or expect it.','Vowel: 보다 → 볼 거예요. Consonant: 먹다 → 먹을 거예요.','',[
['저는 매일 커피를 마셔요.','I drink coffee every day.','마셔요','Start with a form you know: <b>-아/어요</b>.','How often?',['every day','only tomorrow']],
['내일 커피를 마실 거예요.','I’m going to drink coffee tomorrow.','마실 거예요','<b>-(으)ㄹ 거예요</b> = will, going to. 마시다 → 마실 거예요.','Has it happened yet?',['not yet','yes, already']],
['주말에 책을 읽을 거예요.','I’m going to read a book this weekend.','읽을 거예요','읽다 ends in a consonant, so add <b>을</b>: 읽을 거예요.','What is the plan?',['to read a book','to buy a book']],
['어제는 집에서 쉬었어요. 오늘은 친구를 만날 거예요.','Yesterday I rested at home. Today I’m going to meet a friend.','만날 거예요','어제 = yesterday, 오늘 = today.','What is still to come?',['meeting a friend','resting at home']],
['내일 비가 (  ).','It will rain tomorrow.','','내일 = tomorrow, so it has not happened yet.','Pick the right form.',['올 거예요','왔어요','오고 있었어요'],'Tomorrow is the future: 올 거예요. 왔어요 is the past.']]);
f('-(으)ㄹ까요?','shall we…? shall I…?','You ask the other person: “How about doing this together?” Or you offer: “Shall I do it?”','보다 → 볼까요? 먹다 → 먹을까요?','',[
['저는 배가 고파요.','I’m hungry.','고파요','배 = stomach. 배가 고파요 = I’m hungry.','How does this person feel?',['hungry','tired']],
['같이 점심을 먹을까요?','Shall we have lunch together?','먹을까요','<b>-(으)ㄹ까요?</b> = shall we…? You are inviting someone.','What is this person doing?',['inviting you to lunch','saying goodbye']],
['무슨 영화를 볼까요?','What movie shall we watch?','볼까요','무슨 = what kind of.','What are they choosing?',['a movie','a restaurant']],
['더워요? 창문을 열까요?','Are you hot? Shall I open the window?','열까요','It can also be an offer: <b>shall I…?</b>','What is the offer?',['to open the window','to close the door']],
[[['여','내일 같이 산에 갈까요?'],['남','네, 좋아요. 몇 시에 만날까요?']],['Shall we go to the mountain together tomorrow?','Yes, sounds good. What time shall we meet?'],['갈까요','만날까요'],'Two people making a plan.','What will they decide next?',['the time to meet','the price of lunch']]]);
f('-고','and','It glues two sentences together: “A and B”.','Drop 다, add 고: 먹다 → 먹고, 싸다 → 싸고. Nouns: 학생이고.','',[
['저는 아침에 빵을 먹어요.','I eat bread in the morning.','먹어요','Start.','What do I eat?',['bread','rice']],
['아침에 빵을 먹고 커피를 마셔요.','In the morning I eat bread and drink coffee.','먹고','<b>-고</b> = and. 먹다 → 먹고.','How many things do I do?',['two','one']],
['이 식당은 싸고 맛있어요.','This restaurant is cheap and tasty.','싸고','Describing words work too: 싸다 → 싸고.','Is it a good restaurant?',['yes, cheap and tasty','no, it’s expensive']],
['저는 학생이고 언니는 의사예요.','I’m a student and my older sister is a doctor.','학생이고','Nouns: <b>N(이)고</b>. 언니 = a girl’s older sister.','Who is the doctor?',['the older sister','me']],
['저녁에 숙제를 (  ) 텔레비전을 봐요.','In the evening I do my homework and watch TV.','','You need a form that can join two actions.','Pick the right form.',['하고','해요','할까요'],'Only 하고 can connect to the next part. 해요 ends the sentence.']]);
f('-지만','but','The second half goes the other way: “A, but B”.','Drop 다, add 지만: 어렵다 → 어렵지만. Past: 추웠지만.','',[
['한국어는 어려워요.','Korean is difficult.','어려워요','Start.','Korean is…',['difficult','easy']],
['한국어는 어렵지만 재미있어요.','Korean is difficult, but it’s fun.','어렵지만','<b>-지만</b> = but. 어렵다 → 어렵지만.','What does this person think?',['hard, but fun','hard and boring']],
['이 가방은 예쁘지만 너무 비싸요.','This bag is pretty, but it’s too expensive.','예쁘지만','너무 = too much.','What is the problem?',['the price','the color']],
['어제는 추웠지만 오늘은 따뜻해요.','It was cold yesterday, but today it’s warm.','추웠지만','Past: <b>-았/었지만</b>.','How is today?',['warm','cold']],
['이 식당은 음식이 (  ) 조금 비싸요.','The food at this restaurant is tasty, but it’s a little expensive.','','Tasty = good. Expensive = bad. You need “but”.','Pick the right form.',['맛있지만','맛있어요','맛있을까요'],'Good, then bad: 맛있지만.']]);
f('-아/어서','because, so','The first half is the reason. The second half is what happened because of it.','ㅏ/ㅗ → 아서: 가다 → 가서. Others → 어서: 늦다 → 늦어서. 하다 → 해서.','No past tense in front: 피곤했어서 ✗ → 피곤해서 ○. No orders after it either.',[
['저는 배가 아파요.','My stomach hurts.','아파요','아프다 = hurt.','What hurts?',['the stomach','the head']],
['배가 아파서 병원에 갔어요.','My stomach hurt, so I went to the hospital.','아파서','<b>-아/어서</b> = because, so. 아프다 → 아파서.','Why did I go?',['my stomach hurt','to meet a friend']],
['비가 와서 집에 있었어요.','It was raining, so I stayed home.','와서','오다 → 와서. The reason comes first.','Why did I stay home?',['because of the rain','because I was tired']],
['늦어서 미안해요.','I’m sorry I’m late.','늦어서','You will hear this all the time: 늦어서 미안해요.','What is this person sorry for?',['being late','being loud']],
['피곤해서 일찍 (  ).','I was tired, so I went to bed early.','','After -아/어서 you cannot give an order or a suggestion.','Pick the right form.',['잤어요','주무세요','잘까요'],'-아/어서 tells what happened: 잤어요.']]);
f('못','can’t','안 = I don’t (my choice). 못 = I can’t (something stops me).','못 + verb: 못 가요. Longer form: 가지 못해요.','For a skill you never learned, 못하다 is one word: 수영을 못해요.',[
['저는 매일 학교에 가요.','I go to school every day.','가요','Start.','Where do I go?',['to school','to work']],
['오늘은 학교에 못 가요.','I can’t go to school today.','못','<b>못</b> goes right before the verb: 못 가요.','This person…',['can’t go','doesn’t want to go']],
['어제 바빠서 전화를 못 받았어요.','I was busy yesterday, so I couldn’t answer the phone.','못','전화를 받다 = answer the phone.','Why was there no answer?',['busy','asleep']],
['저는 매운 음식을 먹지 못해요.','I can’t eat spicy food.','먹지 못해요','Longer form: <b>-지 못하다</b>. Same meaning.','This person…',['can’t eat spicy food','loves spicy food']],
['저는 수영을 못해요.','I can’t swim.','못해요','For a skill, 못하다 is one word: I never learned how.','Can this person swim?',['no','yes, very well']]]);
f('-(으)ㄹ 수 있다 / 없다','can / can’t','수 있다 = there is a way, so you can. 수 없다 = there is no way, so you can’t.','읽다 → 읽을 수 있어요. 가다 → 갈 수 있어요.','',[
['저는 한국어를 배워요.','I’m learning Korean.','배워요','Start.','What am I learning?',['Korean','English']],
['저는 한국어를 읽을 수 있어요.','I can read Korean.','읽을 수 있어요','<b>-(으)ㄹ 수 있다</b> = can.','This person…',['can read Korean','can’t read Korean']],
['내일은 만날 수 없어요.','I can’t meet tomorrow.','만날 수 없어요','없다 makes it can’t: <b>-(으)ㄹ 수 없다</b>.','Can they meet tomorrow?',['no','yes']],
['여기에서 사진을 찍을 수 있어요?','Can I take pictures here?','찍을 수 있어요','사진을 찍다 = take a picture.','What is the question about?',['taking pictures','buying tickets']],
[[['여','토요일에 같이 영화를 볼 수 있어요?'],['남','미안해요. 토요일에는 일해요.']],['Can you watch a movie with me on Saturday?','Sorry. I work on Saturday.'],'볼 수 있어요','He does not say no. He gives a reason.','Will they watch a movie on Saturday?',['No, he has to work','Yes, together']]]);
f('-아/어야 하다','have to, must','There is no other choice. You have to do it.','가다 → 가야 해요. 먹다 → 먹어야 해요. 하다 → 해야 해요. (-아/어야 돼요 means the same.)','',[
['내일 시험이 있어요.','I have a test tomorrow.','시험','시험 = test.','What is tomorrow?',['a test','a party']],
['오늘 공부해야 해요.','I have to study today.','공부해야 해요','<b>-아/어야 해요</b> = have to.','Today this person…',['must study','wants to rest']],
['약을 하루에 세 번 먹어야 돼요.','You have to take the medicine three times a day.','먹어야 돼요','약을 먹다 = take medicine. 돼요 = 해요 here.','How many times a day?',['three','two']],
['일곱 시까지 공항에 가야 해요.','I have to get to the airport by seven.','가야 해요','시까지 = by … o’clock.','Where does this person have to go?',['to the airport','to school']],
['늦었어요. 빨리 (  ).','I’m late. I have to go quickly.','','빨리 = quickly.','Pick the right form.',['가야 해요','갔어요','가고'],'It has to happen now: 가야 해요.']]);
f('-(으)러 가다','go (somewhere) to do','Why are you going there? -(으)러 gives the reason for the trip.','빌리다 → 빌리러. 먹다 → 먹으러. Only with moving words: 가다, 오다, 다니다.','',[
['저는 도서관에 가요.','I go to the library.','도서관','Start.','Where?',['the library','the bank']],
['책을 빌리러 도서관에 가요.','I go to the library to borrow a book.','빌리러','<b>-(으)러 가다</b> = go in order to do it.','Why the library?',['to borrow a book','to meet a friend']],
['점심을 먹으러 식당에 갔어요.','I went to a restaurant to have lunch.','먹으러','먹다 → 먹으러.','Why did I go?',['to eat lunch','to work there']],
['우리 집에 놀러 오세요.','Come over to our place.','놀러','It works with 오다 (come) too. 놀다 = hang out.','What is this person doing?',['inviting you home','asking you to leave']],
['커피를 (  ) 카페에 가요.','I go to a café to drink coffee.','','Why the café? You need the reason for going.','Pick the right form.',['마시러','마셨어요','마시지만'],'A reason for going: 마시러 가요.']]);
f('-아/어 주세요','please do it for me','-(으)세요 tells someone to do it. -아/어 주세요 asks kindly: “please do this for me”.','닫다 → 닫아 주세요. 쓰다 → 써 주세요. 하다 → 해 주세요.','',[
['문을 닫으세요.','Please close the door.','닫으세요','A form you know: <b>-(으)세요</b>.','What should you do?',['close the door','open the door']],
['문을 닫아 주세요.','Please close the door for me.','닫아 주세요','<b>-아/어 주세요</b> is softer: do it for me, please.','This person is…',['asking for a favor','saying thank you']],
['천천히 말해 주세요.','Please speak slowly.','말해 주세요','천천히 = slowly. A sentence you will really need!','What does this person want?',['slower speech','louder speech']],
['사진 좀 찍어 주세요.','Could you take a picture for me, please?','찍어 주세요','좀 makes it even softer.','What does this person want?',['a photo','a phone number']],
[[['여','여기에 이름을 써 주세요.'],['남','네, 알겠습니다.']],['Please write your name here.','Yes, okay.'],'써 주세요','쓰다 = write → 써 주세요.','What will he do?',['write his name','say his phone number']]]);
f('-지 마세요','please don’t','The opposite of -(으)세요. You ask someone not to do it.','Drop 다, add 지 마세요: 앉다 → 앉지 마세요.','',[
['여기에 앉으세요.','Please sit here.','앉으세요','앉다 = sit.','May you sit here?',['yes','no']],
['여기에 앉지 마세요.','Please don’t sit here.','앉지 마세요','<b>-지 마세요</b> = please don’t.','May you sit here?',['no','yes']],
['수업 시간에 전화하지 마세요.','Please don’t make phone calls during class.','전화하지 마세요','수업 시간 = class time.','What is not okay?',['phone calls in class','questions in class']],
['걱정하지 마세요. 시간이 많아요.','Don’t worry. There’s plenty of time.','걱정하지 마세요','걱정하다 = worry.','What does this person mean?',['Relax, there is time','Hurry up']],
['여기는 박물관이에요. 사진을 (  ).','This is a museum. Please don’t take pictures.','','Please don’t…','Pick the right form.',['찍지 마세요','찍으세요','찍고'],'Don’t = -지 마세요.']]);
f('-고 있다','be doing (right now)','The action is going on at this very moment.','읽다 → 읽고 있어요. Past: 읽고 있었어요.','',[
['동생은 책을 읽어요.','My younger brother reads books.','읽어요','동생 = younger brother or sister.','Who reads?',['the younger brother','the older sister']],
['동생은 지금 책을 읽고 있어요.','My younger brother is reading a book right now.','읽고 있어요','<b>-고 있다</b> = be …ing. 지금 = now.','When?',['right now','every weekend']],
['지금 밥을 먹고 있어요. 나중에 전화해 주세요.','I’m eating right now. Please call me later.','먹고 있어요','나중에 = later.','Why not talk now?',['eating','sleeping']],
['어제 저녁에 뭐 하고 있었어요?','What were you doing yesterday evening?','하고 있었어요','Past: <b>-고 있었어요</b> = was doing.','Which time is it about?',['yesterday evening','right now']],
[[['여','여보세요? 지금 어디예요?'],['남','버스를 기다리고 있어요.']],['Hello? Where are you now?','I’m waiting for the bus.'],'기다리고 있어요','기다리다 = wait.','What is he doing?',['waiting for a bus','driving a car']]]);
f('-(으)면','if, when','If the first half is true, then the second half.','가다 → 가면. 있다 → 있으면.','',[
['내일 비가 와요.','It’s going to rain tomorrow.','비','비가 오다 = rain.','What is coming?',['rain','snow']],
['비가 오면 산에 안 갈 거예요.','If it rains, I won’t go to the mountain.','오면','<b>-(으)면</b> = if. 오다 → 오면.','If it rains…',['no mountain trip','we go up the mountain']],
['시간이 있으면 전화해 주세요.','If you have time, please call me.','있으면','있다 → 있으면.','When should you call?',['if you have time','at midnight']],
['피곤하면 조금 쉬세요.','If you’re tired, rest a little.','피곤하면','쉬다 = rest.','What is the advice?',['take a rest','work harder']],
['배가 (  ) 이 빵을 드세요.','If you’re hungry, have this bread.','','드세요 = please eat (polite).','Pick the right form.',['고프면','고프지만','고파요'],'If = -(으)면.']]);
f('(으)로','by, with; toward','It shows the tool you use, or the direction you go.','버스로, 손으로. After ㄹ just 로: 지하철로.','',[
['저는 회사에 다녀요.','I work at a company.','다녀요','회사에 다니다 = work at a company.','This person…',['has a job','is a student']],
['저는 버스로 회사에 가요.','I go to work by bus.','버스로','<b>(으)로</b> = by, with.','How?',['by bus','on foot']],
['한국 사람은 숟가락과 젓가락으로 밥을 먹어요.','Koreans eat with a spoon and chopsticks.','젓가락으로','After a consonant: 으로. 숟가락 = spoon, 젓가락 = chopsticks.','What do they use?',['a spoon and chopsticks','a fork and knife']],
['오른쪽으로 가세요.','Go to the right.','오른쪽으로','It also shows direction: toward.','Which way?',['right','left']],
[[['여','여기에서 공항까지 어떻게 가요?'],['남','지하철로 가세요. 빨라요.']],['How do I get to the airport from here?','Go by subway. It’s fast.'],'지하철로','지하철 ends in ㄹ, so just 로.','What does he suggest?',['the subway','a taxi']]]);
f('한테 / 에게','to (a person)','Who gets it? Put 한테 or 에게 after that person.','한테 for talking, 에게 for writing, 께 for people you look up to.','에 is for places and things, 한테 / 에게 is for people: 학교에, 친구한테.',[
['저는 꽃을 샀어요.','I bought flowers.','꽃','꽃 = flower.','What did I buy?',['flowers','bread']],
['친구한테 꽃을 줬어요.','I gave flowers to a friend.','친구한테','<b>한테 / 에게</b> = to (a person).','Who got the flowers?',['a friend','me']],
['어머니께 전화를 드렸어요.','I called my mother.','어머니께','For people you look up to: <b>께</b>, and 드리다 instead of 주다.','Who did I call?',['my mother','a classmate']],
['친구한테서 선물을 받았어요.','I got a present from a friend.','친구한테서','From a person: <b>한테서 / 에게서</b>.','Who gave the present?',['the friend','me']],
['동생(  ) 생일 선물을 줄 거예요.','I’m going to give my little sister a birthday present.','','Who gets it? A person.','Pick the right word.',['한테','에서','까지'],'To a person: 한테.']]);
f('부터 … 까지','from … to','부터 is where it starts. 까지 is where it ends.','Time: 아홉 시부터 열두 시까지. Places: 집에서 학교까지.','',[
['수업은 아홉 시에 시작해요.','Class starts at nine.','시작해요','시작하다 = start.','When does it start?',['at nine','at ten']],
['수업은 아홉 시부터 열두 시까지예요.','Class is from nine to twelve.',['부터','까지'],'<b>부터</b> = from, <b>까지</b> = to, until.','When does it end?',['at twelve','at nine']],
['월요일부터 금요일까지 일해요.','I work from Monday to Friday.',['부터','까지'],'월요일 = Monday, 금요일 = Friday.','Does this person work on Sunday?',['no','yes']],
['집에서 회사까지 한 시간 걸려요.','It takes an hour from home to work.',['에서','까지'],'For places: <b>에서 … 까지</b>. 걸리다 = take time.','How long?',['an hour','ten minutes']],
['은행은 몇 시(  ) 해요?','Until what time is the bank open?','','Until…','Pick the right word.',['까지','한테','하고'],'Until = 까지.']]);
/* ---------- 2A ---------- */
f('-(으)ㄴ + noun','a … thing (describing)','To put a describing word in front of a noun, change its ending: pretty flowers = 예쁜 꽃.','예쁘다 → 예쁜. 작다 → 작은. 맵다 → 매운. 있다/없다 words take 는: 재미있는.','',[
['꽃이 예뻐요.','The flowers are pretty.','예뻐요','Start.','How are the flowers?',['pretty','small']],
['예쁜 꽃을 샀어요.','I bought pretty flowers.','예쁜','예쁘다 → <b>예쁜</b> + noun.','What kind of flowers?',['pretty ones','cheap ones']],
['작은 가방이 필요해요.','I need a small bag.','작은','작다 → <b>작은</b>. 필요하다 = need.','What size?',['small','big']],
['재미있는 영화를 보고 싶어요.','I want to see a fun movie.','재미있는','있다/없다 words take <b>는</b>: 재미있는, 맛있는, 맛없는.','What kind of movie?',['a fun one','a sad one']],
['(  ) 물 좀 주세요.','Some cold water, please.','','차갑다 = be cold (to touch). It stands in front of 물.','Pick the right form.',['차가운','차가워요','차갑고'],'In front of a noun: 차가운 물.']]);
f('-는 + noun','the … that does it (now)','In English the extra information comes after: “a friend who lives in Seoul”. In Korean it comes BEFORE: 서울에 사는 친구.','Drop 다, add 는: 가다 → 가는, 먹다 → 먹는. ㄹ drops out: 살다 → 사는.','',[
['친구가 서울에 살아요.','My friend lives in Seoul.','살아요','살다 = live.','Where does my friend live?',['in Seoul','in Busan']],
['서울에 사는 친구가 있어요.','I have a friend who lives in Seoul.','사는','<b>-는</b> + noun = who, that. Read it from the back: friend ← lives in Seoul.','Who lives in Seoul?',['the friend','me']],
['여기는 제가 자주 가는 카페예요.','This is a café I often go to.','가는','자주 = often. café ← I often go to.','This café is…',['a place I often go','a place I never go']],
['지금 듣는 노래가 뭐예요?','What’s the song you’re listening to now?','듣는','song ← you are listening to now.','What is the question about?',['a song','a movie']],
['한국어를 (  ) 사람이 많아요.','There are many people who are learning Korean.','','people ← who are learning.','Pick the right form.',['배우는','배워요','배우고'],'In front of a noun: 배우는 사람.']]);
f('-(으)ㄴ + noun (past)','the … that did it','The same trick as -는, but it is already finished.','보다 → 본. 먹다 → 먹은. 하다 → 한.','Watch the time: 사는 (buying now) · 산 (bought) · 살 (will buy).',[
['어제 영화를 봤어요.','I watched a movie yesterday.','봤어요','Start.','When?',['yesterday','tomorrow']],
['어제 본 영화가 재미있었어요.','The movie I watched yesterday was fun.','본','보다 → <b>본</b> = already watched.','When did I watch it?',['yesterday','I haven’t yet']],
['이건 친구가 준 선물이에요.','This is a present a friend gave me.','준','주다 → <b>준</b>. 이건 = 이것은.','Who gave it?',['a friend','me']],
['아까 먹은 빵이 맛있었어요.','The bread I ate a while ago was tasty.','먹은','아까 = a little while ago.','Is the bread still there?',['no, I ate it','yes, on the table']],
['이건 지난주에 (  ) 신발이에요.','These are the shoes I bought last week.','','지난주 = last week, so it is finished.','Pick the right form.',['산','사는','살'],'Finished: 산. 사는 = buying now, 살 = will buy.']]);
f('-(으)ㄹ + noun','a … to do (not yet)','The same trick again, but it has not happened yet.','하다 → 할. 읽다 → 읽을. 마시다 → 마실.','',[
['내일 친구를 만나요.','I’m meeting a friend tomorrow.','만나요','Start.','When?',['tomorrow','yesterday']],
['내일 만날 사람이 있어요.','There’s someone I’m going to meet tomorrow.','만날','만나다 → <b>만날</b> = not yet.','Have they met yet?',['not yet','yes']],
['오늘은 할 일이 많아요.','I have a lot to do today.','할 일','할 일 = things to do. You will hear it every day.','Today this person is…',['busy','free']],
['마실 물이 있어요?','Is there any water to drink?','마실','마시다 → 마실.','What does this person want?',['water','food']],
['주말에 (  ) 책을 샀어요.','I bought a book to read on the weekend.','','The weekend has not come yet.','Pick the right form.',['읽을','읽은','읽는'],'Not yet: 읽을.']]);
f('-는 것','doing (as a thing)','것 means “thing”. -는 것 turns an action into a thing you can like, hate or talk about.','듣다 → 듣는 것 = listening. In speech: 것이 → 게, 것을 → 걸, 것은 → 건.','',[
['저는 음악을 들어요.','I listen to music.','들어요','듣다 → 들어요.','What do I listen to?',['music','the news']],
['저는 음악 듣는 것을 좋아해요.','I like listening to music.','듣는 것을','<b>-는 것</b> = …ing.','What does this person like?',['listening to music','playing the piano']],
['매일 걷는 것이 건강에 좋아요.','Walking every day is good for your health.','걷는 것이','건강 = health.','What is good for you?',['walking every day','eating a lot']],
['아침에 일찍 일어나는 게 힘들어요.','Getting up early in the morning is hard.','일어나는 게','In speech 것이 becomes <b>게</b>.','What is hard?',['getting up early','going to bed']],
['제 취미는 사진을 (  ) 것이에요.','My hobby is taking pictures.','','취미 = hobby.','Pick the right form.',['찍는','찍어서','찍고'],'-는 것 = doing: 찍는 것.']]);
f('-기 전에','before','The second half happens FIRST.','자다 → 자기 전에. Nouns: 시험 전에.','',[
['저는 열한 시에 자요.','I go to bed at eleven.','자요','Start.','When?',['at eleven','at ten']],
['자기 전에 책을 읽어요.','I read a book before I go to bed.','자기 전에','<b>-기 전에</b> = before.','What comes first?',['reading','sleeping']],
['밥을 먹기 전에 손을 씻으세요.','Wash your hands before you eat.','먹기 전에','씻다 = wash.','What comes first?',['washing hands','eating']],
['집에 가기 전에 마트에 갔어요.','Before going home, I went to the supermarket.','가기 전에','마트 = supermarket.','Where did I go first?',['the supermarket','home']],
['시험 전에 많이 공부했어요.','I studied a lot before the test.','전에','With nouns: <b>N 전에</b>.','When did I study?',['before the test','after the test']]]);
f('-(으)ㄴ 후에','after','The first half happens first, just as you read it.','하다 → 한 후에. 먹다 → 먹은 후에. Same meaning: -(으)ㄴ 다음에, -(으)ㄴ 뒤에.','',[
['저는 저녁에 운동을 해요.','I exercise in the evening.','운동을 해요','Start.','What do I do?',['exercise','cook']],
['운동을 한 후에 샤워를 해요.','I take a shower after I exercise.','한 후에','<b>-(으)ㄴ 후에</b> = after.','What comes first?',['exercise','the shower']],
['밥을 먹은 후에 약을 드세요.','Take the medicine after you eat.','먹은 후에','약을 드세요 = please take the medicine.','When?',['after eating','before eating']],
['수업이 끝난 다음에 만나요.','Let’s meet after class ends.','끝난 다음에','<b>-(으)ㄴ 다음에</b> means the same.','When will they meet?',['after class','before class']],
['저는 졸업한 후에 한국에서 (  ).','After I graduate, I’m going to work in Korea.','','졸업하다 = graduate. The plan is in the future.','Pick the right form.',['일할 거예요','일했어요','일하고'],'A plan: 일할 거예요.']]);
f('-(으)ㄹ 때','when','It names a moment: “at the time when…”.','슬프다 → 슬플 때. 먹다 → 먹을 때. Past: 어렸을 때. Nouns: 방학 때.','',[
['저는 가끔 슬퍼요.','I’m sometimes sad.','슬퍼요','가끔 = sometimes.','How often?',['sometimes','always']],
['저는 슬플 때 음악을 들어요.','When I’m sad, I listen to music.','슬플 때','<b>-(으)ㄹ 때</b> = when.','When does this person listen to music?',['when sad','when busy']],
['시간이 있을 때 연락해 주세요.','Please contact me when you have time.','있을 때','연락하다 = contact.','When?',['when you have time','right now']],
['어렸을 때 시골에 살았어요.','When I was little, I lived in the countryside.','어렸을 때','Past: <b>-았/었을 때</b>. 어리다 = be young.','When was this?',['in childhood','last week']],
['방학 때 뭐 할 거예요?','What are you going to do during the vacation?','방학 때','Nouns: <b>N 때</b>.','Which time is it about?',['the school vacation','this evening']]]);
f('-아/어 보다','try doing','보다 means “see”. Do it, and see how it is.','먹다 → 먹어 보다. 입다 → 입어 보다. Past = I have done it before.','',[
['이 김치는 정말 맛있어요.','This kimchi is really tasty.','맛있어요','김치 = kimchi.','How is it?',['tasty','salty']],
['이 김치를 먹어 보세요.','Try this kimchi.','먹어 보세요','<b>-아/어 보다</b> = try it and see.','What should you do?',['taste the kimchi','make the kimchi']],
['이 옷을 입어 보고 싶어요.','I’d like to try on these clothes.','입어 보고','입다 = wear.','Where is this person, probably?',['in a clothing store','in a library']],
['저는 제주도에 가 봤어요.','I’ve been to Jeju Island.','가 봤어요','Past: <b>-아/어 봤어요</b> = I have done it before.','Has this person been to Jeju?',['yes','no, not yet']],
[[['여','한국 음식을 만들어 봤어요?'],['남','아니요, 아직 안 만들어 봤어요.']],['Have you ever made Korean food?','No, I haven’t made it yet.'],'만들어 봤어요','아직 = not yet.','Has he ever made Korean food?',['not yet','many times']]]);
f('보다 (더)','more than','보다 sits on the thing you compare TO, not on the winner.','A가 B보다 (더) 커요 = A is bigger than B.','',[
['오늘은 추워요.','It’s cold today.','추워요','Start.','How is today?',['cold','hot']],
['오늘은 어제보다 더 추워요.','Today is colder than yesterday.','어제보다','<b>N보다 (더)</b> = more than N.','Which day is colder?',['today','yesterday']],
['지하철이 버스보다 빨라요.','The subway is faster than the bus.','버스보다','빠르다 = fast.','Which is faster?',['the subway','the bus']],
['저는 커피보다 차를 더 좋아해요.','I like tea more than coffee.','커피보다','차 = tea here.','What does this person like more?',['tea','coffee']],
['형은 저(  ) 키가 커요.','My older brother is taller than me.','','형 = a boy’s older brother. 키가 크다 = tall.','Pick the right word.',['보다','부터','한테'],'Than me = 저보다.']]);
f('만 / 밖에','only','만 = only. 밖에 also means only, but it always needs a “no” word after it.','하나만 있어요 = 하나밖에 없어요.','밖에 + 없다 / 안 / 못. 하나밖에 있어요 ✗.',[
['교실에 학생이 있어요.','There are students in the classroom.','학생','Start.','Who is there?',['students','teachers']],
['교실에 학생이 한 명만 있어요.','There’s only one student in the classroom.','한 명만','<b>만</b> = only. 명 counts people.','How many students?',['one','ten']],
['교실에 학생이 한 명밖에 없어요.','There’s only one student in the classroom.','한 명밖에 없어요','<b>밖에 없다</b> = nothing but… The meaning is still ONE!','How many students?',['one','zero']],
['저는 돈이 조금밖에 없어요.','I only have a little money.','조금밖에','조금 = a little.','Does this person have a lot of money?',['no, just a little','yes, a lot']],
['시간이 십 분(  ) 없어요.','We only have ten minutes.','','없어요 is a “no” word.','Pick the right word.',['밖에','만','부터'],'With 없어요 you need 밖에.']]);
f('-아/어도 되다','may, it’s okay to','“Even if you do it, it’s okay.” You ask for or give permission.','앉다 → 앉아도 돼요. 먹다 → 먹어도 돼요. 하다 → 해도 돼요.','',[
['저는 여기에 앉고 싶어요.','I want to sit here.','앉고 싶어요','Start.','What does this person want?',['to sit','to leave']],
['여기에 앉아도 돼요?','May I sit here?','앉아도 돼요','<b>-아/어도 되다</b> = it’s okay to.','This person is…',['asking permission','giving an order']],
['이제 집에 가도 돼요.','You may go home now.','가도 돼요','이제 = now.','What does it mean?',['you’re free to go','you must stay']],
['이 옷을 입어 봐도 돼요?','May I try these clothes on?','입어 봐도 돼요','입어 보다 (try on) + 아/어도 되다.','What does this person want to do?',['try the clothes on','give the clothes back']],
[[['여','여기에서 음식을 먹어도 돼요?'],['남','아니요, 밖에서 드세요.']],['Is it okay to eat here?','No, please eat outside.'],'먹어도 돼요','밖 = outside.','Can you eat here?',['no','yes']]]);
f('-(으)면 안 되다','must not','“If you do it, it’s not okay.” A rule.','전화하다 → 전화하면 안 돼요. 먹다 → 먹으면 안 돼요.','',[
['도서관은 조용해요.','The library is quiet.','조용해요','조용하다 = quiet.','The library is…',['quiet','noisy']],
['도서관에서 전화하면 안 돼요.','You must not make phone calls in the library.','전화하면 안 돼요','<b>-(으)면 안 되다</b> = not allowed.','Is it allowed?',['no','yes']],
['여기에 차를 세우면 안 됩니다.','You must not stop your car here.','세우면 안 됩니다','Signs use 안 됩니다. 차를 세우다 = stop a car.','What is not allowed?',['stopping a car','walking']],
['내일은 늦으면 안 돼요. 일찍 오세요.','You mustn’t be late tomorrow. Come early.','늦으면 안 돼요','일찍 = early.','What should you do?',['come early','come late']],
['술을 마시고 (  ) 안 돼요.','You must not drive after drinking.','','운전하다 = drive.','Pick the right form.',['운전하면','운전하고','운전해서'],'-(으)면 안 돼요 = must not.']]);
f('-(으)ㄹ게요','I’ll do it (promise)','You promise the listener that YOU will do it.','하다 → 할게요. 먹다 → 먹을게요.','Only for “I” or “we”. For other people use -(으)ㄹ 거예요.',[
['저는 지금 나가요.','I’m going out now.','나가요','나가다 = go out.','What am I doing?',['going out','coming home']],
['제가 전화할게요.','I’ll call you.','전화할게요','<b>-(으)ㄹ게요</b> = I’ll do it, I promise.','Who will call?',['I will','you will']],
['내일은 일찍 올게요.','I’ll come early tomorrow.','올게요','오다 → 올게요.','What is the promise?',['to come early','to bring food']],
[[['여','누가 커피를 살 거예요?'],['남','제가 살게요.']],['Who’s going to buy the coffee?','I’ll buy it.'],'살게요','사다 = buy.','Who pays?',['he does','she does']],
['저는 먼저 (  ). 내일 봐요.','I’ll get going first. See you tomorrow.','','먼저 = first. A very common goodbye.','Pick the right form.',['갈게요','가세요','갈까요'],'I’ll go: 갈게요.']]);
f('-네요 / -지요?','oh! / right?','-네요: you just noticed something. -지요? (-죠?): you think you both know it, and you want a yes.','좋다 → 좋네요! · 좋지요? (좋죠?)','',[
['오늘 날씨가 좋아요.','The weather is nice today.','좋아요','날씨 = weather.','How is the weather?',['nice','bad']],
['와, 날씨가 정말 좋네요!','Wow, the weather is really nice!','좋네요','<b>-네요</b> = oh! You just noticed.','This person sounds…',['pleasantly surprised','angry']],
['오늘 날씨가 좋지요?','The weather’s nice today, right?','좋지요','<b>-지요?</b> = right? In speech: 좋죠?','What answer does this person expect?',['yes','no']],
['한국어를 정말 잘하시네요!','Wow, you speak Korean really well!','잘하시네요','You will hear this one a lot soon.','This is…',['a compliment','a complaint']],
[[['여','이 영화 재미있죠?'],['남','네, 정말 재미있네요.']],['This movie is fun, isn’t it?','Yes, it really is.'],['재미있죠','재미있네요'],'죠 = 지요.','Does he like the movie?',['yes','no']]]);
/* ---------- 2B ---------- */
f('-(으)시-','polite about someone','You lift up the person you are talking ABOUT: a teacher, a parent, a customer.','가다 → 가시다 → 가세요. 읽다 → 읽으시다 → 읽으세요.','Never use it about yourself: 저는 가세요 ✗.',[
['친구가 와요.','My friend is coming.','와요','Start.','Who is coming?',['a friend','a teacher']],
['선생님이 오세요.','The teacher is coming.','오세요','오<b>시</b>다 + 어요 → 오세요. Here it is not an order!','What does it mean?',['The teacher is coming','Teacher, come here!']],
['할머니는 방에 계세요.','Grandmother is in her room.','계세요','Some words change completely: 있다 → <b>계시다</b>.','Where is she?',['in her room','at the market']],
['아버지는 벌써 주무세요.','Father is already asleep.','주무세요','자다 → <b>주무시다</b>. 먹다 → <b>드시다</b>. 벌써 = already.','What is Father doing?',['sleeping','eating']],
[[['여','어서 오세요. 무엇을 찾으세요?'],['남','어머니 선물을 찾고 있어요.']],['Welcome. What are you looking for?','I’m looking for a present for my mother.'],'찾으세요','A shop worker always lifts up the customer.','Where are they?',['in a store','in a hospital']]]);
f('-(으)ㄹ 것 같다','I think, it seems','You are not 100% sure. It is also a soft way to say what you think.','Not yet: 올 것 같다. Now: 오는 것 같다. Already: 온 것 같다. Describing: 작은 것 같다.','',[
['하늘이 흐려요.','The sky is cloudy.','흐려요','흐리다 = cloudy.','How is the sky?',['cloudy','clear']],
['비가 올 것 같아요.','It looks like it’s going to rain.','올 것 같아요','<b>-(으)ㄹ 것 같다</b> = I think it will.','Is it raining now?',['not yet, but maybe soon','yes, a lot']],
['지금 밖에 비가 오는 것 같아요.','It seems to be raining outside now.','오는 것 같아요','Now: <b>-는 것 같다</b>.','When?',['now','tomorrow']],
['어제 비가 온 것 같아요.','It seems it rained yesterday.','온 것 같아요','Already: <b>-(으)ㄴ 것 같다</b>.','When?',['yesterday','now']],
['이 옷은 저한테 좀 작은 것 같아요.','I think these clothes are a bit small for me.','작은 것 같아요','A soft way to say what you think.','What is the problem?',['the size','the price']]]);
f('때문에 / -기 때문에','because (of)','A clear reason. You will meet it all the time in reading.','Nouns: 비 때문에. Verbs: 오기 때문에. Past: 왔기 때문에.','학생 때문에 = because of a student. 학생이기 때문에 = because I am a student.',[
['저는 감기에 걸렸어요.','I caught a cold.','감기','감기에 걸리다 = catch a cold.','What’s wrong?',['a cold','a sore leg']],
['감기 때문에 회사에 못 갔어요.','I couldn’t go to work because of a cold.','때문에','<b>N 때문에</b> = because of N.','Why not?',['a cold','the rain']],
['내일 시험이 있기 때문에 오늘은 놀 수 없습니다.','Because I have a test tomorrow, I can’t hang out today.','있기 때문에','<b>-기 때문에</b> = because. A little formal.','Why can’t this person play?',['a test tomorrow','no money']],
['어제 늦게 잤기 때문에 아주 피곤합니다.','I’m very tired because I went to bed late yesterday.','잤기 때문에','The past is fine here: <b>-았/었기 때문에</b>.','Why tired?',['went to bed late','worked all day']],
['비 (  ) 축구를 못 했어요.','We couldn’t play soccer because of the rain.','','축구 = soccer.','Pick the right word.',['때문에','전에','동안'],'Because of the rain: 비 때문에.']]);
f('-는 동안','while','Two things at the same time.','기다리다 → 기다리는 동안. Nouns: 방학 동안.','',[
['엄마가 요리해요.','Mom is cooking.','요리해요','요리하다 = cook.','Who is cooking?',['Mom','me']],
['엄마가 요리하는 동안 저는 청소했어요.','While Mom was cooking, I cleaned.','요리하는 동안','<b>-는 동안</b> = while.','At the same time?',['yes','no, one after the other']],
['버스를 기다리는 동안 책을 읽었어요.','I read a book while waiting for the bus.','기다리는 동안','','What did I do while waiting?',['read a book','made a call']],
['방학 동안 아르바이트를 했어요.','I did a part-time job during the vacation.','방학 동안','Nouns: <b>N 동안</b>. 아르바이트 = part-time job.','When?',['during the vacation','after graduation']],
['제가 없는 동안 누가 왔어요?','Who came while I was away?','없는 동안','없다 → 없는 동안 = while I was not there.','The speaker was…',['away','at home']]]);
f('-아/어지다','become, get','A describing word turns into a CHANGE: cold → get cold.','춥다 → 추워지다. 좋다 → 좋아지다. 깨끗하다 → 깨끗해지다.','',[
['오늘은 추워요.','It’s cold today.','추워요','Start.','How is it?',['cold','warm']],
['날씨가 추워졌어요.','The weather has gotten cold.','추워졌어요','<b>-아/어지다</b> = become. It was not cold before.','What does it say?',['it changed: now it’s cold','it was always cold']],
['한국 음식이 점점 좋아져요.','I like Korean food more and more.','좋아져요','점점 = little by little.','What is happening?',['liking it more and more','liking it less']],
['와, 방이 깨끗해졌네요!','Wow, the room has gotten clean!','깨끗해졌네요','깨끗하다 = clean.','How was the room before?',['not clean','clean']],
['매일 운동해서 (  ).','I exercise every day, so I’ve become healthy.','','건강하다 = healthy. You need the change.','Pick the right form.',['건강해졌어요','건강하세요','건강할까요'],'Became healthy: 건강해졌어요.']]);
f('-(으)ㄴ 지','it’s been … since','How long is it since you started, or since it happened?','배우다 → 배운 지. Then a time + 됐어요.','',[
['저는 서울에 살아요.','I live in Seoul.','살아요','Start.','Where?',['Seoul','Busan']],
['서울에 산 지 일 년 됐어요.','It’s been a year since I came to live in Seoul.','산 지','<b>-(으)ㄴ 지</b> + time + <b>됐어요</b> = it’s been … since.','How long?',['a year','a month']],
['한국어를 배운 지 여섯 달 됐어요.','It’s been six months since I started learning Korean.','배운 지','달 = month.','How long?',['six months','six years']],
['그 친구를 만난 지 오래됐어요.','It’s been a long time since I met that friend.','만난 지','오래되다 = be a long time.','When did they last meet?',['long ago','this morning']],
['한국에 온 지 얼마나 됐어요?','How long has it been since you came to Korea?','온 지','얼마나 = how long, how much.','What is the question about?',['how long','how much money']]]);
f('처럼 / 같이','like, as','You say two things look or act the same.','N처럼 = N같이.','같이 alone means “together”: 같이 가요. After a noun it means “like”: 가수같이.',[
['동생은 노래를 잘해요.','My younger sister sings well.','잘해요','노래 = song, singing.','What is she good at?',['singing','cooking']],
['동생은 가수처럼 노래를 잘해요.','My younger sister sings well, like a singer.','가수처럼','<b>N처럼</b> = like N. 가수 = singer.','Is she a singer?',['no, she just sings like one','yes, on TV']],
['오늘은 여름처럼 더워요.','It’s hot today, like summer.','여름처럼','여름 = summer.','How is today?',['hot','cool']],
['저도 선생님같이 한국어를 잘하고 싶어요.','I want to be good at Korean too, like my teacher.','선생님같이','After a noun, <b>같이</b> = like.','Who is good at Korean?',['the teacher','nobody']],
['손이 얼음(  ) 차가워요.','Your hands are cold, like ice.','','얼음 = ice.','Pick the right word.',['처럼','까지','부터'],'Like ice: 얼음처럼.']]);
f('(이)나','or; that many!','Between two nouns: or. After a number: “that many!”, you are surprised.','커피나 차, 산이나 바다. 세 잔이나!','',[
['주말에 산에 가요.','I go to the mountains on weekends.','산','Start.','Where?',['the mountains','the sea']],
['주말에 산이나 바다에 가요.','On weekends I go to the mountains or the sea.','산이나','<b>N(이)나 N</b> = N or N.','Where?',['one of the two','always both']],
['커피나 차 드릴까요?','Would you like coffee or tea?','커피나','드릴까요? = shall I give you? (polite)','What can you choose?',['coffee or tea','only coffee']],
['오늘 커피를 세 잔이나 마셨어요!','I drank three whole cups of coffee today!','세 잔이나','After a number: <b>that many!</b> 잔 = cup.','For this speaker, three cups is…',['a lot','a little']],
['버스(  ) 지하철을 타세요.','Take the bus or the subway.','','One or the other.','Pick the right word.',['나','보다','처럼'],'Or: 버스나 지하철.']]);
f('마다','every','Every single one, or each time.','아침마다, 일요일마다, 사람마다.','',[
['저는 아침에 운동해요.','I exercise in the morning.','아침에','Start.','When?',['in the morning','at night']],
['저는 아침마다 운동해요.','I exercise every morning.','아침마다','<b>N마다</b> = every N.','How often?',['every morning','once a year']],
['일요일마다 할머니 댁에 가요.','I go to my grandmother’s house every Sunday.','일요일마다','댁 = house (polite).','How often?',['every Sunday','every day']],
['나라마다 문화가 달라요.','Every country has a different culture.','나라마다','나라 = country, 문화 = culture.','What does it mean?',['cultures are different','cultures are the same']],
['버스는 십 분(  ) 와요.','The bus comes every ten minutes.','','Again and again, each ten minutes.','Pick the right word.',['마다','밖에','보다'],'Every ten minutes: 십 분마다.']]);
f('-는지 알다 / 모르다','know what / where / if…','A question tucked inside another sentence.','Verb: 사는지. Describing word: 큰지. Noun: 어디인지.','',[
['화장실이 어디예요?','Where is the restroom?','어디예요','화장실 = restroom.','What is this person looking for?',['the restroom','the exit']],
['화장실이 어디인지 알아요?','Do you know where the restroom is?','어디인지','어디예요? → <b>어디인지</b> 알아요?','What does this person want to know?',['where the restroom is','who you are']],
['그 사람이 어디에 사는지 몰라요.','I don’t know where that person lives.','사는지','살다 → 사는지. 모르다 → 몰라요.','What don’t I know?',['the person’s home','the person’s name']],
['영화가 몇 시에 시작하는지 아세요?','Do you know what time the movie starts?','시작하는지','아세요? = do you know? (polite)','What is the question about?',['the time','the price']],
['이 말이 무슨 (  ) 모르겠어요.','I don’t know what this word means.','','뜻 = meaning.','Pick the right form.',['뜻인지','뜻이고','뜻처럼'],'A question inside: 무슨 뜻인지.']]);
f('반말','casual speech','How close friends talk. Mostly you just take off 요.','먹어요 → 먹어. 가요 → 가. 학생이에요 → 학생이야. Let’s: 가자. Question: 가니? 가?','Only with close friends, or people younger than you who say it’s fine.',[
['지금 뭐 해요?','What are you doing now?','해요','Polite.','What is the question?',['What are you doing?','Where are you?']],
['지금 뭐 해?','What are you doing now?','해','<b>Take off 요</b> and it is casual.','Who is this person talking to?',['a close friend','a boss']],
['나는 집에 있어. 너는?','I’m home. How about you?',['나는','너는'],'저 → <b>나</b>. 너 = you (friends only).','Where is the speaker?',['at home','at school']],
['우리 같이 가자.','Let’s go together.','가자','Let’s: <b>-자</b>.','This is…',['a suggestion','a question']],
[[['여','숙제 다 했니?'],['남','응, 벌써 다 했어.']],['Did you finish your homework?','Yeah, I’ve already finished it.'],['했니','했어'],'<b>-니?</b> = casual question. 응 = yeah. 다 = all.','Is the homework done?',['yes','no']]]);
f('-(ㄴ/는)다','plain writing style','Books, news and diaries are written like this. TOPIK reading too. The meaning is the same as -아/어요.','Verbs: 가다 → 간다, 읽다 → 읽는다. Describing words stay: 좋다. Past: 봤다.','',[
['저는 매일 책을 읽어요.','I read a book every day.','읽어요','The polite way to say it.','How often?',['every day','sometimes']],
['나는 매일 책을 읽는다.','I read a book every day.','읽는다','<b>-ㄴ/는다</b> = the writing style.','Where would you see this?',['in a book or a diary','in a polite talk with a teacher']],
['오늘은 날씨가 아주 좋다.','The weather is very nice today.','좋다','Describing words just keep 다.','How is the weather?',['very nice','bad']],
['어제 친구와 영화를 봤다.','Yesterday I watched a movie with a friend.','봤다','Past: <b>-았/었다</b>. 와 = with, and.','When?',['yesterday','tomorrow']],
['나는 내년에 한국에 갈 것이다.','I’m going to go to Korea next year.','갈 것이다','갈 거예요 → <b>갈 것이다</b>. 내년 = next year.','When?',['next year','last year']]]);
f('-다고 하다','says that…','You pass on what someone said.','Describing: 바쁘다고. Verb: 간다고, 먹는다고. Past: 갔다고. Noun: 의사라고.','',[
['친구가 바빠요.','My friend is busy.','바빠요','Start.','Who is busy?',['my friend','me']],
['친구가 바쁘다고 했어요.','My friend said she’s busy.','바쁘다고','<b>-다고 하다</b> = says that. 바쁘다 + 고 했어요.','Who said it?',['my friend','me']],
['내일 비가 온다고 해요.','They say it’s going to rain tomorrow.','온다고','Verbs: 오다 → <b>온다고</b>.','What do people say?',['rain tomorrow','snow tomorrow']],
['동생이 벌써 밥을 먹었다고 했어요.','My little brother said he had already eaten.','먹었다고','Past: <b>-았/었다고</b>.','Is he hungry?',['no, he ate','yes, very']],
['그 사람은 의사라고 해요.','They say that person is a doctor.','의사라고','Nouns: <b>N(이)라고</b>.','What is that person’s job?',['doctor','teacher']]]);
f('-(으)라고 / 자고 / 냐고 하다','tells to / suggests / asks','What kind of sentence was it? An order → 라고. Let’s → 자고. A question → 냐고.','읽으세요 → 읽으라고. 가요 (let’s) → 가자고. 가요? → 가냐고.','',[
['선생님이 말씀하셨어요.','The teacher spoke.','말씀하셨어요','말씀하시다 = 말하다 (polite).','Who spoke?',['the teacher','a friend']],
['선생님이 책을 읽으라고 하셨어요.','The teacher told us to read a book.','읽으라고','An order: <b>-(으)라고 하다</b>.','What did the teacher say?',['Read a book!','I read a book.']],
['의사가 술을 마시지 말라고 했어요.','The doctor told me not to drink alcohol.','마시지 말라고','Don’t: <b>-지 말라고 하다</b>.','What did the doctor say?',['Don’t drink','Drink water']],
['친구가 같이 여행을 가자고 했어요.','My friend suggested going on a trip together.','가자고','Let’s: <b>-자고 하다</b>.','What did the friend say?',['Let’s go on a trip','I went on a trip']],
['동생이 어디에 가냐고 물었어요.','My little sister asked where I was going.','가냐고','A question: <b>-냐고 하다 / 묻다</b>.','What did she say?',['Where are you going?','I’m going out.']]]);
f('-대요 / -래요 / -재요','short forms of “says…”','People say it fast. 온다고 해요 → 온대요. TOPIK listening is full of these.','-다고 해요 → -대요. -(으)라고 해요 → -(으)래요. -자고 해요 → -재요. -냐고 해요 → -냬요.','',[
['내일 눈이 온다고 해요.','They say it’s going to snow tomorrow.','온다고 해요','눈 = snow here.','What is coming?',['snow','rain']],
['내일 눈이 온대요.','They say it’s going to snow tomorrow.','온대요','온다고 해요 → <b>온대요</b>. Same meaning, faster.','Did the speaker hear it from someone?',['yes','no, she saw it']],
['민수가 같이 밥을 먹재요.','Minsu says let’s eat together.','먹재요','먹자고 해요 → <b>먹재요</b>.','What did Minsu say?',['Let’s eat together','I already ate']],
['엄마가 빨리 오래요.','Mom says to come quickly.','오래요','오라고 해요 → <b>오래요</b>. An order from Mom.','What did Mom say?',['Come quickly!','I came quickly.']],
[[['여','민수는 왜 안 와요?'],['남','감기에 걸렸대요.']],['Why isn’t Minsu coming?','He says he caught a cold.'],'걸렸대요','걸렸다고 해요 → 걸렸대요.','Why isn’t Minsu coming?',['he has a cold','he is busy']]]);

/* ---------- listening scenes: the last step is by ear first ---------- */
const b=(ko,en,tip,r)=>B.push({id:'h'+String(B.length+1).padStart(2,'0'),sec:'L',lv:1,q:'듣기',ko,en,eli5:tip,r});
b('카페에서','At the café','Listen for two things: <b>what</b> and <b>how many</b>.',[
['뭐 드릴까요?','What can I get you?','드릴까요','A worker says this. 드리다 = give (polite).','Who says this?',['the worker','the customer']],
['커피 두 잔 주세요.','Two coffees, please.','두 잔','잔 = cup. 한 잔, 두 잔, 세 잔.','How many?',['two','three']],
['여기에서 드실 거예요?','Will you have it here?','드실 거예요','드시다 = eat, drink (polite).','What is the question about?',['here or to go','hot or cold']],
[[['여','뭐 드릴까요?'],['남','커피 한 잔하고 케이크 하나 주세요.'],['여','여기에서 드실 거예요?'],['남','아니요, 가지고 갈 거예요.']],['What can I get you?','One coffee and one cake, please.','Will you have it here?','No, I’ll take it with me.'],['커피 한 잔','케이크 하나'],'하고 = and.','What did he order?',['a coffee and a cake','two coffees','a tea and a cake']]]);
b('시장에서','At the market','Numbers! 천 = 1,000. 만 = 10,000.',[
['이거 얼마예요?','How much is this?','얼마예요','이거 = 이것.','What is the question about?',['the price','the size']],
['만 이천 원이에요.','It’s 12,000 won.','만 이천','만 (10,000) + 이천 (2,000).','How much?',['12,000 won','10,200 won','20,000 won']],
['좀 비싸네요. 조금 깎아 주세요.','It’s a bit expensive. Please give me a small discount.','깎아 주세요','깎다 = cut the price.','What does this person want?',['a lower price','a bigger size']],
[[['남','이 사과 얼마예요?'],['여','세 개에 오천 원이에요.'],['남','그럼 여섯 개 주세요.']],['How much are these apples?','Three for 5,000 won.','Then six, please.'],['세 개에 오천 원','여섯 개'],'개 = piece. 세 개에 = for three.','How much will he pay?',['10,000 won','5,000 won','6,000 won']]]);
b('길 묻기','Asking the way','Listen for the place name and for <b>left / right</b>: 왼쪽 / 오른쪽.',[
['실례합니다. 지하철역이 어디예요?','Excuse me. Where is the subway station?','지하철역','실례합니다 = excuse me.','What is this person looking for?',['the subway station','a restroom']],
['이 길로 똑바로 가세요.','Go straight along this road.','똑바로','똑바로 = straight.','Which way?',['straight','back']],
['은행 앞에서 왼쪽으로 가세요.','Go left in front of the bank.','왼쪽으로','앞 = in front. 왼쪽 = left.','Where do you turn left?',['at the bank','at the school']],
[[['여','실례합니다. 우체국이 어디에 있어요?'],['남','똑바로 가세요. 그리고 병원 앞에서 오른쪽으로 가세요.'],['여','여기에서 멀어요?'],['남','아니요, 걸어서 오 분 걸려요.']],['Excuse me. Where is the post office?','Go straight. Then go right in front of the hospital.','Is it far from here?','No, it takes five minutes on foot.'],['오른쪽으로','오 분'],'걸어서 = on foot.','How far is the post office?',['five minutes on foot','five minutes by bus','fifteen minutes on foot']]]);
b('식당에서','At the restaurant','Listen for the food, and for what is <b>spicy</b>: 맵다 → 매워요.',[
['몇 분이세요?','How many people?','몇 분','분 = person (polite).','What is the question about?',['how many people','how many minutes']],
['모두 네 명이에요.','There are four of us.','네 명','모두 = in all.','How many?',['four','three']],
['이 음식은 안 매워요?','Isn’t this dish spicy?','매워요','맵다 = spicy.','What is this person worried about?',['spicy food','the price']],
[[['남','여기요. 김치찌개 하나하고 된장찌개 하나 주세요.'],['여','김치찌개는 조금 매워요. 괜찮으세요?'],['남','네, 괜찮아요.']],['Excuse me. One kimchi stew and one soybean paste stew, please.','The kimchi stew is a little spicy. Is that okay?','Yes, that’s fine.'],['조금 매워요','괜찮아요'],'여기요 = how you call a waiter.','What does the woman tell him?',['The kimchi stew is a little spicy','There is no kimchi stew','The food will take a long time']]]);
b('약속하기','Making plans','Listen for the <b>day</b>, the <b>time</b> and the <b>place</b>. The first idea often changes!',[
['내일 시간 있어요?','Do you have time tomorrow?','시간','시간이 있다 = be free.','What does this person want to know?',['if you’re free tomorrow','what time it is']],
['세 시에 학교 앞에서 만나요.','Let’s meet in front of the school at three.',['세 시','학교 앞'],'','Where?',['in front of the school','inside the café']],
['미안해요. 조금 늦을 것 같아요.','Sorry. I think I’ll be a little late.','늦을 것 같아요','늦다 = be late.','What’s the problem?',['will be late','can’t find the bag']],
[[['여','토요일에 같이 영화를 볼까요?'],['남','토요일은 바빠요. 일요일은 어때요?'],['여','좋아요. 그럼 두 시에 영화관 앞에서 만나요.']],['Shall we watch a movie together on Saturday?','I’m busy on Saturday. How about Sunday?','Good. Then let’s meet in front of the theater at two.'],['일요일','두 시'],'어때요? = how about…?','When will they meet?',['Sunday at two','Saturday at two','Sunday at three']]]);
b('전화하기','On the phone','Listen for <b>why</b> the person can’t talk, and <b>when</b> to call again.',[
['여보세요? 김민수 씨 계세요?','Hello? Is Kim Minsu there?','계세요','계시다 = 있다 (polite).','Who is this person calling?',['Kim Minsu','a doctor']],
['지금 안 계세요.','He’s not here right now.','안 계세요','','Is he there?',['no','yes']],
['그럼 다시 전화할게요.','Then I’ll call again.','다시','다시 = again. 그럼 = then.','What will this person do?',['call again','come over']],
[[['여','여보세요? 이 선생님 계세요?'],['남','지금 수업 중이세요. 두 시에 끝나요.'],['여','네, 그럼 두 시에 다시 전화할게요.']],['Hello? Is Teacher Lee there?','He’s in class right now. It ends at two.','Okay, then I’ll call again at two.'],['수업 중','두 시'],'수업 중 = in the middle of class.','Why can’t she talk to the teacher?',['He is in class','He went home','He is having lunch']]]);
b('병원과 약국','Hospital and pharmacy','Listen for the <b>body part</b>, then for <b>how many times</b>: 하루에 세 번.',[
['어디가 아프세요?','Where does it hurt?','아프세요','','Who says this?',['a doctor','a waiter']],
['어제부터 머리가 아파요.','My head has been hurting since yesterday.','머리','머리 = head.','What hurts?',['the head','the stomach']],
['밥을 먹은 후에 이 약을 드세요.','Take this medicine after you eat.','먹은 후에','','When?',['after eating','before eating']],
[[['남','어디가 아프세요?'],['여','목이 아프고 열이 나요.'],['남','감기네요. 이 약을 하루에 세 번 드세요.']],['Where does it hurt?','My throat hurts and I have a fever.','It’s a cold. Take this medicine three times a day.'],['목이 아프고','하루에 세 번'],'목 = throat. 열이 나다 = have a fever.','How often should she take the medicine?',['three times a day','once a day','every three days']]]);
b('날씨','The weather','Weather reports use <b>-겠습니다</b> = will. Listen for the time of day.',[
['내일은 눈이 오겠습니다.','It will snow tomorrow.','눈','<b>-겠습니다</b> = will (formal, on the news).','What is coming?',['snow','rain']],
['낮에는 따뜻하지만 밤에는 춥겠습니다.','It will be warm during the day, but cold at night.',['낮','밤'],'낮 = daytime, 밤 = night.','How will the night be?',['cold','warm']],
['우산을 가지고 가세요.','Take an umbrella with you.','우산','가지고 가다 = take with you.','What should you take?',['an umbrella','a coat']],
[[['여','오늘의 날씨입니다. 오전에는 맑겠습니다. 오후부터 비가 오겠습니다. 우산을 준비하세요.']],['Here is today’s weather. It will be clear in the morning. It will rain from the afternoon. Please have an umbrella ready.'],['오후부터'],'오전 = morning, 오후 = afternoon.','When will it rain?',['from the afternoon','in the morning','all day']]]);
b('버스와 지하철','Bus and subway','Listen for the <b>place</b>, and for <b>get on / get off</b>: 타다 / 내리다.',[
['이 버스 시청에 가요?','Does this bus go to City Hall?','시청','시청 = city hall.','Where does this person want to go?',['City Hall','the airport']],
['다음 역에서 내리세요.','Get off at the next station.','내리세요','내리다 = get off. 역 = station.','What should you do?',['get off at the next stop','stay on']],
['여기에서 이 호선으로 갈아타세요.','Change to Line 2 here.','갈아타세요','갈아타다 = change trains.','Which line?',['Line 2','Line 3']],
[[['남','이 버스 공항에 가요?'],['여','아니요, 안 가요. 길 건너편에서 타세요.'],['남','아, 네. 감사합니다.']],['Does this bus go to the airport?','No, it doesn’t. Take it on the other side of the street.','Oh, okay. Thank you.'],'건너편','건너편 = the other side.','What will he do?',['cross the street','stay on this bus','take a taxi']]]);
b('학교와 도서관','School and library','Listen for the <b>last day</b>: 까지 = by, until.',[
['오늘 숙제가 뭐예요?','What’s today’s homework?','숙제','','What is the question about?',['homework','lunch']],
['책은 일주일 동안 빌릴 수 있어요.','You can borrow books for a week.','일주일 동안','일주일 = a week.','How long?',['a week','a month']],
['내일은 수업이 없습니다.','There’s no class tomorrow.','없습니다','','Is there class tomorrow?',['no','yes']],
[[['여','이 책을 빌리고 싶어요.'],['남','학생증을 보여 주세요.'],['여','여기 있어요. 언제까지 빌릴 수 있어요?'],['남','다음 주 금요일까지 가져오세요.']],['I’d like to borrow this book.','Please show me your student ID.','Here you are. How long can I borrow it?','Please bring it back by next Friday.'],['다음 주 금요일까지'],'학생증 = student ID. 다음 주 = next week.','When must she bring the book back?',['next Friday','this Friday','next Monday']]]);
b('사람 소개','Talking about people','Listen for <b>who</b> it is and <b>what they do</b>.',[
['이분은 우리 선생님이세요.','This is our teacher.','이분','이분 = this person (polite).','Who is this?',['our teacher','my friend']],
['제 친구는 키가 크고 안경을 썼어요.','My friend is tall and wears glasses.',['키가 크고','안경'],'안경을 쓰다 = wear glasses.','What does my friend look like?',['tall, with glasses','short, with a hat']],
['저는 형이 한 명 있어요.','I have one older brother.','형','','How many brothers?',['one','two']],
[[['남','이 사람은 누구예요?'],['여','제 언니예요. 지금 부산에 살아요.'],['남','언니는 학생이에요?'],['여','아니요, 은행에서 일해요.']],['Who is this?','She’s my older sister. She lives in Busan now.','Is she a student?','No, she works at a bank.'],'은행에서 일해요','부산 = Busan, Korea’s second city.','What does her sister do?',['works at a bank','goes to school','works at a hospital']]]);
b('주말 이야기','Talking about the weekend','The past! Listen for <b>-았/었어요</b>.',[
['주말에 뭐 했어요?','What did you do on the weekend?','했어요','','Which time is it about?',['last weekend','next weekend']],
['친구하고 바다에 갔어요.','I went to the sea with a friend.','바다','하고 = with.','Where?',['the sea','the mountains']],
['날씨가 나빠서 집에서 쉬었어요.','The weather was bad, so I rested at home.','나빠서','','Why home?',['bad weather','too much work']],
[[['여','주말 잘 보냈어요?'],['남','네, 가족하고 제주도에 갔어요.'],['여','와! 뭐가 제일 좋았어요?'],['남','바다가 정말 예뻤어요.']],['Did you have a good weekend?','Yes, I went to Jeju Island with my family.','Wow! What did you like best?','The sea was really beautiful.'],['바다'],'제일 = the most.','What did he like best?',['the sea','the food','the mountain']]]);
b('회사에서','At work','Listen for what someone <b>asks for</b>: -아/어 주세요.',[
['회의가 몇 시예요?','What time is the meeting?','회의','회의 = meeting.','What is the question about?',['the meeting time','the lunch menu']],
['이것 좀 복사해 주세요.','Please copy this for me.','복사해 주세요','복사하다 = copy.','What does this person need?',['a copy','a pen']],
['오늘은 일이 많아서 늦게 끝날 거예요.','I have a lot of work today, so I’ll finish late.','늦게','늦게 = late.','Why late?',['a lot of work','a party']],
[[['남','지수 씨, 회의 준비 다 했어요?'],['여','아니요, 아직 자료를 만들고 있어요.'],['남','그럼 제가 도와줄게요.']],['Jisu, have you finished preparing for the meeting?','No, I’m still making the materials.','Then I’ll help you.'],['아직','도와줄게요'],'자료 = materials. 돕다 = help.','What will the man do now?',['help make the materials','start the meeting','go home']]]);
b('안내 방송','Announcements','Formal endings: -ㅂ니다, -(으)십시오. Listen for the <b>time</b>.',[
['잠시 후에 영화가 시작됩니다.','The movie will start in a moment.','시작됩니다','잠시 후에 = in a moment.','What will happen soon?',['the movie starts','the movie ends']],
['휴대폰을 꺼 주세요.','Please turn off your phone.','꺼 주세요','끄다 = turn off → 꺼.','What should you do?',['turn off your phone','call someone']],
['계단에서 뛰지 마십시오.','Please do not run on the stairs.','뛰지 마십시오','<b>-지 마십시오</b> = -지 마세요 (formal).','What is not okay?',['running','sitting']],
[[['여','안내 말씀 드립니다. 오늘 도서관은 여섯 시에 문을 닫습니다. 책을 빌리실 분은 다섯 시 반까지 일 층으로 오십시오.']],['Here is an announcement. Today the library closes at six. If you want to borrow a book, please come to the first floor by half past five.'],['여섯 시에 문을 닫습니다'],'반 = half. 층 = floor.','What time does the library close today?',['six o’clock','half past five','seven o’clock']]]);

/* ---------- small exams for the boss gates. need: how many foundation steps they use ---------- */
const y=(need,ln,le,q,qe,o,oe,why)=>Y.push({id:'e'+String(Y.length+1).padStart(2,'0'),lv:1,need,ln,le,q,qe,o,oe,a:0,why});
y(0,[['남','어디에 가요?'],['여','도서관에 가요. 책을 빌리고 싶어요.']],['Where are you going?','I’m going to the library. I want to borrow a book.'],'여자는 어디에 가요?','Where is the woman going?',['도서관','식당','은행','병원'],['library','restaurant','bank','hospital'],'She says 도서관에 가요.');
y(0,[['여','이 사과 얼마예요?'],['남','한 개에 이천 원이에요.']],['How much is this apple?','It’s 2,000 won each.'],'여자는 지금 뭐 해요?','What is the woman doing?',['과일을 사요','밥을 먹어요','요리를 해요','책을 읽어요'],['buying fruit','eating','cooking','reading a book'],'얼마예요? = how much? She is shopping. 사과 is a fruit (과일).');
y(0,[['남','생일이 언제예요?'],['여','사월 십일이에요.']],['When is your birthday?','It’s April 10.'],'여자의 생일은 언제예요?','When is the woman’s birthday?',['4월 10일','4월 11일','10월 4일','10월 14일'],[],'사월 = April, 십일 = the 10th.');
y(0,[['여','지금 날씨가 어때요?'],['남','비가 와요. 우산이 필요해요.']],['How’s the weather now?','It’s raining. You need an umbrella.'],'지금 날씨가 어때요?','How is the weather now?',['비가 와요','눈이 와요','맑아요','더워요'],['It’s raining','It’s snowing','It’s clear','It’s hot'],'비가 와요 = it’s raining.');
y(2,[['여','주말에 뭐 할 거예요?'],['남','산에 갈 거예요. 같이 갈까요?'],['여','네, 좋아요.']],['What are you going to do this weekend?','I’m going to the mountains. Shall we go together?','Yes, sounds good.'],'두 사람은 주말에 뭐 할 거예요?','What will the two do this weekend?',['산에 갈 거예요','집에서 쉴 거예요','영화를 볼 거예요','일할 거예요'],['go to the mountains','rest at home','watch a movie','work'],'같이 갈까요? 네, 좋아요. They go together.');
y(5,[['남','어제 왜 학교에 안 왔어요?'],['여','머리가 아파서 집에서 쉬었어요.']],['Why didn’t you come to school yesterday?','My head hurt, so I rested at home.'],'여자는 왜 학교에 안 갔어요?','Why didn’t the woman go to school?',['아팠어요','바빴어요','늦었어요','여행을 갔어요'],['She was sick','She was busy','She was late','She went on a trip'],'머리가 아파서 = because her head hurt.');
y(5,[['여','이 가방 어때요?'],['남','예쁘지만 너무 비싸요. 다른 가방을 볼까요?']],['How about this bag?','It’s pretty, but too expensive. Shall we look at another one?'],'남자는 이 가방을 어떻게 생각해요?','What does the man think of this bag?',['비싸요','작아요','무거워요','안 예뻐요'],['It’s expensive','It’s small','It’s heavy','It’s not pretty'],'After 지만 comes the real point: 너무 비싸요.');
y(8,[['남','오늘 저녁에 같이 영화를 볼 수 있어요?'],['여','미안해요. 내일 시험이 있어서 공부해야 해요.']],['Can you watch a movie with me this evening?','Sorry. I have a test tomorrow, so I have to study.'],'여자는 오늘 저녁에 뭐 할 거예요?','What will the woman do this evening?',['공부할 거예요','영화를 볼 거예요','친구를 만날 거예요','일찍 잘 거예요'],['study','watch a movie','meet a friend','go to bed early'],'공부해야 해요 = I have to study.');
y(10,[['여','어디에 가세요?'],['남','돈을 찾으러 은행에 가요.']],['Where are you going?','I’m going to the bank to take out money.'],'남자는 왜 은행에 가요?','Why is the man going to the bank?',['돈을 찾으러 가요','친구를 만나러 가요','일하러 가요','길을 물으러 가요'],['to take out money','to meet a friend','to work','to ask the way'],'돈을 찾다 = take out money. -(으)러 = in order to.');
y(10,[['남','저, 사진 좀 찍어 주세요.'],['여','네, 좋아요. 하나, 둘, 셋!']],['Excuse me, could you take a picture for me?','Sure. One, two, three!'],'여자는 지금 뭐 해요?','What is the woman doing?',['사진을 찍어요','사진을 사요','길을 물어요','노래를 불러요'],['taking a picture','buying a picture','asking the way','singing'],'찍어 주세요 = please take one for me. 네, 좋아요 = she does it.');
y(13,[['여','지금 뭐 하고 있어요?'],['남','버스를 기다리고 있어요. 버스가 안 와요.']],['What are you doing now?','I’m waiting for the bus. It isn’t coming.'],'남자는 지금 뭐 하고 있어요?','What is the man doing now?',['버스를 기다리고 있어요','버스를 타고 있어요','운전을 하고 있어요','집에서 쉬고 있어요'],['waiting for the bus','riding the bus','driving','resting at home'],'기다리고 있어요 = is waiting. The bus is not here yet.');
y(13,[['남','내일 비가 오면 뭐 할까요?'],['여','비가 오면 박물관에 가요.']],['What shall we do if it rains tomorrow?','If it rains, let’s go to the museum.'],'비가 오면 어디에 갈 거예요?','Where will they go if it rains?',['박물관','공원','산','바다'],['museum','park','mountain','sea'],'비가 오면 = if it rains → 박물관.');
y(16,[['여','여기에서 공항까지 어떻게 가요?'],['남','지하철로 가세요. 한 시간 걸려요.']],['How do I get to the airport from here?','Go by subway. It takes an hour.'],'공항까지 얼마나 걸려요?','How long does it take to the airport?',['한 시간','두 시간','삼십 분','하루'],['one hour','two hours','thirty minutes','a day'],'한 시간 걸려요 = it takes an hour.');
y(16,[['남','이 은행은 언제 해요?'],['여','월요일부터 금요일까지 해요. 주말에는 쉬어요.']],['When is this bank open?','It’s open from Monday to Friday. It’s closed on weekends.'],'은행은 언제 쉬어요?','When is the bank closed?',['주말','월요일','금요일','매일'],['on weekends','on Monday','on Friday','every day'],'주말에는 쉬어요 = closed on weekends.');
y(19,[['여','어떤 가방을 찾으세요?'],['남','작고 가벼운 가방을 찾고 있어요.']],['What kind of bag are you looking for?','I’m looking for a small, light bag.'],'남자는 어떤 가방을 사고 싶어요?','What kind of bag does the man want?',['작고 가벼운 가방','크고 싼 가방','예쁜 가방','비싼 가방'],['a small, light bag','a big, cheap bag','a pretty bag','an expensive bag'],'작고 가벼운 = small and light.');
y(19,[['남','저기 안경을 쓴 사람은 누구예요?'],['여','제 동생이에요. 지금 대학교에 다녀요.']],['Who is the person over there with glasses?','That’s my younger brother. He goes to university now.'],'안경을 쓴 사람은 누구예요?','Who is the person with glasses?',['여자의 동생','남자의 친구','선생님','여자의 언니'],['the woman’s younger brother','the man’s friend','a teacher','the woman’s older sister'],'제 동생이에요. The woman is speaking, so it is HER brother.');
y(24,[['여','수업이 끝난 후에 뭐 할 거예요?'],['남','집에 가기 전에 서점에 갈 거예요.']],['What are you going to do after class?','I’m going to a bookstore before I go home.'],'남자는 수업 후에 먼저 어디에 가요?','Where does the man go first after class?',['서점','집','학교','도서관'],['bookstore','home','school','library'],'집에 가기 전에 = before home. So the bookstore comes first.');
y(24,[['남','시간이 있을 때 뭐 해요?'],['여','저는 그림 그리는 것을 좋아해요.']],['What do you do when you have time?','I like drawing pictures.'],'여자는 무엇을 좋아해요?','What does the woman like?',['그림 그리는 것','음악 듣는 것','운동하는 것','요리하는 것'],['drawing pictures','listening to music','exercising','cooking'],'그림을 그리다 = draw a picture.');
y(29,[['여','어느 것이 더 싸요?'],['남','이 셔츠가 더 싸요. 하지만 하나밖에 없어요.']],['Which one is cheaper?','This shirt is cheaper. But there’s only one.'],'이 셔츠는 몇 개 있어요?','How many of these shirts are there?',['한 개','두 개','열 개','없어요'],['one','two','ten','none'],'하나밖에 없어요 = there is only one.');
y(29,[['남','여기에서 사진을 찍어도 돼요?'],['여','아니요, 여기에서는 찍으면 안 돼요. 밖에서 찍으세요.']],['May I take pictures here?','No, you mustn’t take them here. Take them outside.'],'사진을 어디에서 찍을 수 있어요?','Where can he take pictures?',['밖에서','여기에서','방 안에서','버스에서'],['outside','here','inside the room','on the bus'],'여기 = not okay. 밖 = okay.');
y(33,[['여','하늘이 흐리네요. 비가 올 것 같아요.'],['남','그럼 제가 우산을 가져올게요.']],['The sky is cloudy. It looks like rain.','Then I’ll bring an umbrella.'],'남자는 뭐 할 거예요?','What will the man do?',['우산을 가져올 거예요','창문을 열 거예요','집에서 쉴 거예요','옷을 살 거예요'],['bring an umbrella','open the window','rest at home','buy clothes'],'가져올게요 = I’ll bring it (promise).');
y(33,[['남','할머니는 지금 뭐 하세요?'],['여','방에서 주무세요. 조용히 해 주세요.']],['What is Grandmother doing now?','She’s sleeping in her room. Please be quiet.'],'할머니는 지금 뭐 하세요?','What is Grandmother doing now?',['주무세요','식사하세요','전화하세요','텔레비전을 보세요'],['sleeping','having a meal','talking on the phone','watching TV'],'주무시다 = 자다 (polite).');
y(37,[['여','한국에 온 지 얼마나 됐어요?'],['남','일 년 됐어요. 처음에는 한국 음식이 매웠지만 지금은 좋아졌어요.']],['How long has it been since you came to Korea?','It’s been a year. At first Korean food was spicy for me, but now I like it.'],'남자에 대해 맞는 것은 뭐예요?','Which is true about the man?',['지금은 한국 음식을 좋아해요','한국에 어제 왔어요','한국 음식을 안 먹어요','한국에 안 살아요'],['He likes Korean food now','He came to Korea yesterday','He doesn’t eat Korean food','He doesn’t live in Korea'],'좋아졌어요 = he has come to like it.');
y(37,[['여','어제 집에 있는 동안 뭐 했어요?'],['남','감기 때문에 약을 먹고 계속 잤어요.']],['What did you do while you were home yesterday?','I had a cold, so I took medicine and kept sleeping.'],'남자는 어제 뭐 했어요?','What did the man do yesterday?',['약을 먹고 잤어요','회사에 갔어요','청소를 했어요','친구를 만났어요'],['took medicine and slept','went to work','cleaned','met a friend'],'계속 = the whole time, on and on.');
y(41,[['여','영화가 몇 시에 시작하는지 알아요?'],['남','세 시요. 한 시간밖에 안 남았어요.']],['Do you know what time the movie starts?','At three. There’s only an hour left.'],'지금 몇 시예요?','What time is it now?',['두 시','세 시','네 시','한 시'],['two o’clock','three o’clock','four o’clock','one o’clock'],'The movie is at 3. One hour is left, so it is 2 now.');
y(41,[['남','저는 아침마다 공원에서 뛰어요.'],['여','와, 정말 건강하겠어요.']],['I run in the park every morning.','Wow, you must be really healthy.'],'남자는 아침마다 뭐 해요?','What does the man do every morning?',['공원에서 뛰어요','산에 가요','수영을 해요','늦게 일어나요'],['runs in the park','goes to the mountain','swims','gets up late'],'아침마다 = every morning. 뛰다 = run.');
y(46,[['여','민수가 내일 못 온대요.'],['남','왜요?'],['여','갑자기 일이 생겼다고 해요.']],['Minsu says he can’t come tomorrow.','Why?','He says something suddenly came up.'],'민수는 왜 못 와요?','Why can’t Minsu come?',['일이 생겨서','아파서','늦게 일어나서','여행을 가서'],['something came up','he is sick','he got up late','he is going on a trip'],'일이 생기다 = something comes up.');
y(46,[['남','선생님이 뭐라고 하셨어요?'],['여','내일까지 숙제를 내라고 하셨어요.']],['What did the teacher say?','He told us to hand in the homework by tomorrow.'],'선생님이 뭐라고 하셨어요?','What did the teacher say?',['내일까지 숙제를 내세요','내일 오지 마세요','책을 읽으세요','같이 밥을 먹어요'],['Hand in the homework by tomorrow','Don’t come tomorrow','Read a book','Let’s eat together'],'숙제를 내다 = hand in homework. 내라고 = told us to.');
module.exports={F,B,Y};

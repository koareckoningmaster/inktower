# meanings for the word forms in the beginner sentences that the app's list does not have yet
import json,re,subprocess
D=json.load(open('/home/claude/g/app/data/study.json'))
N={w['l']:re.sub('<[^>]+>','',w['en']).split(' (')[0].split(';')[0].strip() for w in D['w']}
N.update({'커피':'coffee','카페':'café','언니':'older sister (of a girl)','형':'older brother (of a boy)','공항':'airport','회사':'company, work','은행':'bank','꽃':'flower','어머니':'mother','어제':'yesterday','토요일':'Saturday','일요일':'Sunday','월요일':'Monday','금요일':'Friday','숟가락':'spoon','젓가락':'chopsticks','오른쪽':'right (side)','왼쪽':'left (side)','지하철':'subway','버스':'bus','노래':'song','음악':'music','취미':'hobby','샤워':'shower','시골':'countryside','김치':'kimchi','교실':'classroom','도서관':'library','할머니':'grandmother','아버지':'father','방':'room','축구':'soccer','가수':'singer','여름':'summer','선생님':'teacher','얼음':'ice','산':'mountain','바다':'sea','나라':'country','화장실':'restroom','뜻':'meaning','의사':'doctor','민수':'Minsu (a name)','지하철역':'subway station','우체국':'post office','김치찌개':'kimchi stew','된장찌개':'soybean paste stew','숙제':'homework','안경':'glasses','학생증':'student ID','친구':'friend','가족':'family','은':'','계단':'stairs','층':'floor','생일':'birthday','박물관':'museum','셔츠':'shirt','남자':'man','서울':'Seoul','대학교':'university','토요일':'Saturday','낮':'daytime','오전':'morning (a.m.)','오후':'afternoon (p.m.)','역':'station','건너편':'the other side','댁':'house (polite)','영화':'movie','신발':'shoes','빵':'bread','선물':'present','공원':'park','하나':'one','잔':'cup, glass','감기':'a cold','학교':'school','그림':'picture, drawing'})
P=[('이에요','이에요 (is, polite)','is'),('예요','예요 (is, polite)','is'),('이세요','이세요 (is, honorific)','is (polite)'),('인지','인지 (what / where it is)','(know) what/where'),('에서는','에서 (at) + 는 (topic)','at'),('에게서','에게서 (from a person)','from'),('한테서','한테서 (from a person)','from'),('에는','에 + 는 (topic)','on, at'),('에서','에서 (at, from)','at'),('에게','에게 (to a person)','to'),('한테','한테 (to a person)','to'),('까지','까지 (to, until)','to, until'),('부터','부터 (from)','from'),('마다','마다 (every)','every'),('처럼','처럼 (like)','like'),('같이','같이 (like)','like'),('보다','보다 (than)','than'),('으로','으로 (toward, with)','to, with'),('로','로 (by, with, toward)','by'),('이나','(이)나 (or; that many!)','or'),('나','(이)나 (or)','or'),('하고','하고 (and, with)','and, with'),('과','과 (and)','and'),('와','와 (and, with)','and, with'),('께','께 (to, polite)','to'),('밖에','밖에 (only, with a “no” word)','only'),('네요','(이)네요 (oh, it is)','oh, it’s'),('에','에 (at, to, on)','at, to, on'),('은','은 (topic marker)',''),('는','는 (topic marker)',''),('이','이 (subject marker)',''),('가','가 (subject marker)',''),('을','을 (object marker)',''),('를','를 (object marker)',''),('의','의 (’s)','’s'),('도','도 (also)','also'),('만','만 (only)','only')]
def auto(t):
    if t in N and N[t]:return N[t]
    for p,s,e in P:
        if t.endswith(p) and len(t)>len(p):
            b=t[:-len(p)]
            if b in N and N[b]:
                m=N[b]
                g={'is':f'it’s (a) {m}','is (polite)':f'is (a) {m} (polite)','at':f'at the {m}','from':f'from {m}','to':f'to {m}','to, until':f'to / until {m}','every':f'every {m}','like':f'like {m}','than':f'than {m}','to, with':f'to / with {m}','by':f'by {m}','or':f'{m} or','and, with':f'{m} and / with {m}','and':f'{m} and','only':f'only {m}','oh, it’s':f'oh, it’s {m}','at, to, on':f'at / to {m}' if '요일' not in b and b not in('낮',) else f'on {m}','on, at':f'on / at {m}','(know) what/where':f'what {m} it is','’s':f'{m}’s','also':f'{m} too'}.get(e,m)
                return f'{g} · {b} + {s}'
    return None
H='''읽을=read (describes the next noun; 읽을 거예요 = will read) · 읽다 + -을
쉬었어요=rested · 쉬다 + -었어요 (past, polite)
먹을까요=shall we eat? · 먹다 + -을까요 (shall we?)
더워요=is hot (weather) · 덥다 + -어요 (polite)
열까요=shall I open? · 열다 + -ㄹ까요 (shall I?)
싸고=cheap and · 싸다 + -고 (and)
맛있어요=is tasty · 맛있다 + -어요 (polite)
학생이고=is a student, and · 학생 + 이고 (is … and)
어렵지만=is difficult, but · 어렵다 + -지만 (but)
예쁘지만=is pretty, but · 예쁘다 + -지만 (but)
추웠지만=was cold, but · 춥다 + -었지만 (but, past)
맛있지만=is tasty, but · 맛있다 + -지만 (but)
맛있을까요=will it be tasty? · 맛있다 + -을까요
아파서=because it hurts · 아프다 + -아서 (because)
잘까요=shall we sleep? · 자다 + -ㄹ까요
받았어요=received, answered (the phone) · 받다 + -았어요 (past, polite)
못해요=can’t do · 못하다 + -여요 (polite)
여기에서=here, from here · 여기 + 에서 (at, from)
일해요=work · 일하다 + -여요 (polite)
공부해야=have to study (with 해요) · 공부하다 + -여야 (must)
일곱=seven
빌리러=to borrow · 빌리다 + -러 (in order to)
먹으러=to eat · 먹다 + -으러 (in order to)
놀러=to hang out · 놀다 + -러 (in order to)
마시러=to drink · 마시다 + -러 (in order to)
마셨어요=drank · 마시다 + -었어요 (past, polite)
마시지만=drink, but · 마시다 + -지만 (but)
닫으세요=please close · 닫다 + -으세요 (polite request)
닫아=close (닫아 주세요 = please close) · 닫다 + -아
찍어=take (a photo) · 찍다 + -어
알겠습니다=okay, I understand (formal) · 알다 + -겠습니다
앉지=(don’t) sit · 앉다 + -지 (마세요 = don’t)
전화하지=(don’t) call · 전화하다 + -지 (마세요 = don’t)
여기는=here, this place · 여기 + 는 (topic marker)
찍지=(don’t) take a photo · 찍다 + -지 (마세요 = don’t)
전화해=call (전화해 주세요 = please call) · 전화하다 + -여
어디예요=where is it? · 어디 + 예요 (is, polite)
기다리고=waiting · 기다리다 + -고 (있다 = is …ing)
피곤하면=if tired · 피곤하다 + -면 (if)
쉬세요=please rest · 쉬다 + -세요 (polite request)
고프면=if hungry · 고프다 + -면 (if)
고프지만=hungry, but · 고프다 + -지만 (but)
다녀요=go (to work or school regularly) · 다니다 + -어요 (polite)
가세요=please go / goes (polite) · 가다 + -세요
드렸어요=gave (humble) · 드리다 + -었어요 (past, polite)
한테=to (a person)
에서=at, from
까지=to, until
부터=from
처럼=like
마다=every
아홉=nine
시작해요=starts · 시작하다 + -여요 (polite)
시까지예요=it’s until … o’clock · 시 + 까지 (until) + 예요 (is)
예뻐요=is pretty · 예쁘다 + -어요 (polite)
예쁜=pretty (in front of a noun) · 예쁘다 + -ㄴ
필요해요=need · 필요하다 + -여요 (polite)
재미있는=fun (in front of a noun) · 재미있다 + -는
물=water
차가운=cold to touch (in front of a noun) · 차갑다 + -ㄴ
차가워요=is cold to touch · 차갑다 + -어요 (polite)
차갑고=cold to touch, and · 차갑다 + -고 (and)
살아요=live · 살다 + -아요 (polite)
듣는=listening to (in front of a noun) · 듣다 + -는
뭐예요=what is it? · 뭐 + 예요 (is, polite)
재미있었어요=was fun · 재미있다 + -었어요 (past, polite)
맛있었어요=was tasty · 맛있다 + -었어요 (past, polite)
읽은=read already (in front of a noun) · 읽다 + -은 (past)
것이에요=it’s the thing; (doing) is it · 것 + 이에요 (is, polite)
찍어서=take a photo and / because · 찍다 + -어서
열한=eleven (before a counter)
다음에=after / next time · 다음 + 에
졸업한=graduated (졸업한 후에 = after graduating) · 졸업하다 + -ㄴ
일할=will work (일할 거예요) · 일하다 + -ㄹ
일했어요=worked · 일하다 + -였어요 (past, polite)
일하고=work and · 일하다 + -고 (and)
슬퍼요=is sad · 슬프다 + -어요 (polite)
슬플=sad (슬플 때 = when sad) · 슬프다 + -ㄹ
방학=school vacation
입어=wear, put on (입어 보다 = try on) · 입다 + -어
추워요=is cold (weather) · 춥다 + -어요 (polite)
명만=only … people · 명 (counter for people) + 만 (only)
명밖에=only … people (with 없다) · 명 + 밖에
조금밖에=only a little (with 없다) · 조금 + 밖에
앉고=sit (앉고 싶다 = want to sit) · 앉다 + -고
가도=go (가도 되다 = may go) · 가다 + -아도
봐도=try (봐도 되다 = may try) · 보다 + -아도
밖에서=outside · 밖 + 에서 (at)
전화하면=if you call · 전화하다 + -면 (if)
세우면=if you stop (a car) · 세우다 + -면 (if)
늦으면=if you are late · 늦다 + -으면 (if)
마시고=drink and · 마시다 + -고 (and)
운전하면=if you drive · 운전하다 + -면 (if)
운전하고=drive and · 운전하다 + -고 (and)
운전해서=drive and / because · 운전하다 + -여서
나가요=go out · 나가다 + -아요 (polite)
전화할게요=I’ll call (promise) · 전화하다 + -ㄹ게요
누가=who (does it) · 누구 + 가 (subject marker)
살게요=I’ll buy it (promise) · 사다 + -ㄹ게요
좋네요=oh, it’s nice! · 좋다 + -네요 (oh!)
좋지요=it’s nice, right? · 좋다 + -지요 (right?)
잘하시네요=oh, you’re good at it! · 잘하다 + -시- (polite) + -네요 (oh!)
재미있죠=it’s fun, right? · 재미있다 + -죠 (right?)
재미있네요=oh, it’s fun! · 재미있다 + -네요 (oh!)
찾고=looking for · 찾다 + -고 (있다 = is …ing)
흐려요=is cloudy · 흐리다 + -어요 (polite)
걸렸어요=caught (a cold); took (time) · 걸리다 + -었어요 (past, polite)
있기=there is (있기 때문에 = because there is) · 있다 + -기
놀=hang out, play (놀 수 없다 = can’t) · 놀다 + -ㄹ
잤기=slept (잤기 때문에 = because I slept) · 자다 + -았기
피곤합니다=is tired (formal) · 피곤하다 + -ㅂ니다
요리해요=cooks · 요리하다 + -여요 (polite)
요리하는=cooking (요리하는 동안 = while cooking) · 요리하다 + -는
청소했어요=cleaned · 청소하다 + -였어요 (past, polite)
기다리는=waiting (기다리는 동안 = while waiting) · 기다리다 + -는
추워졌어요=has gotten cold · 춥다 + -어지다 (become) + -었어요
깨끗해졌네요=oh, it has gotten clean! · 깨끗하다 + -여지다 (become) + -었네요
운동해서=because I exercise · 운동하다 + -여서 (because)
건강해졌어요=has become healthy · 건강하다 + -여지다 (become) + -었어요
건강하세요=stay healthy · 건강하다 + -세요
건강할까요=will (you) be healthy? · 건강하다 + -ㄹ까요
여섯=six
만난=met (만난 지 = since meeting) · 만나다 + -ㄴ (past)
오래됐어요=it has been a long time · 오래되다 + -었어요 (past, polite)
잘해요=is good at · 잘하다 + -여요 (polite)
잘하고=be good at (잘하고 싶다 = want to be good at) · 잘하다 + -고
얼음=ice
잔이나=cups, that many! · 잔 (cup) + 이나 (that many!)
타세요=please take, ride · 타다 + -세요 (polite request)
댁에=to the house (polite) · 댁 + 에 (to)
달라요=is different · 다르다 + -아요 (polite)
어디인지=where it is · 어디 + 인지 (question inside)
사는지=where / if (someone) lives · 살다 + -는지 (question inside)
시작하는지=when / if it starts · 시작하다 + -는지 (question inside)
아세요=do you know? (polite) · 알다 + -세요
뜻인지=what it means · 뜻 (meaning) + 인지 (question inside)
뜻이고=is the meaning, and · 뜻 + 이고
있어=be, have (casual) · 있다 + -어
가자=let’s go (casual) · 가다 + -자 (let’s)
숙제=homework
했니=did you do it? (casual) · 하다 + -였니
응=yeah (casual)
했어=did it (casual) · 하다 + -였어
내년에=next year · 내년 + 에
바쁘다고=(says) is busy · 바쁘다 + -다고 (says that)
먹었다고=(says) ate · 먹다 + -었다고 (says that, past)
의사라고=(says) is a doctor · 의사 + 라고 (says that)
말씀하셨어요=spoke (polite) · 말씀하시다 + -었어요 (past)
읽으라고=(tells) to read · 읽다 + -으라고 (tells to)
하셨어요=did, said (polite) · 하시다 + -었어요 (past)
말라고=(tells) not to · 말다 + -라고 (tells to)
가자고=(suggests) going · 가다 + -자고 (let’s)
가냐고=(asks) if / where I go · 가다 + -냐고 (asks)
물었어요=asked · 묻다 + -었어요 (past, polite)
온대요=they say it’s coming · 오다 + -ㄴ대요 (= -ㄴ다고 해요)
먹재요=says let’s eat · 먹다 + -재요 (= -자고 해요)
오래요=says to come · 오다 + -래요 (= -라고 해요)
걸렸대요=says (he) caught it · 걸리다 + -었대요 (= -었다고 해요)
잔=cup, glass (counter)
드실=eat, drink (polite) (드실 거예요 = will you have?) · 드시다 + -ㄹ
잔하고=cup(s) and · 잔 + 하고 (and)
하나=one
이거=this (thing) (= 이것)
얼마예요=how much is it? · 얼마 + 예요 (is, polite)
이천=two thousand
원이에요=it’s … won · 원 + 이에요 (is, polite)
비싸네요=oh, it’s expensive · 비싸다 + -네요 (oh!)
깎아=lower the price (깎아 주세요) · 깎다 + -아
개에=for … pieces · 개 (counter) + 에
실례합니다=excuse me · 실례하다 + -ㅂ니다 (formal)
길로=along the road · 길 + 로
똑바로=straight
멀어요=is it far? / is far · 멀다 + -어요 (polite)
오=five
분이세요=people (polite) · 분 + 이세요 (is, honorific)
명이에요=it’s … people · 명 (counter) + 이에요 (is, polite)
매워요=is spicy · 맵다 + -어요 (polite)
하나하고=one and · 하나 + 하고 (and)
괜찮으세요=is it okay? (polite) · 괜찮다 + -으세요
학교=school
늦을=be late (늦을 것 같다 = will probably be late) · 늦다 + -을
영화관=movie theater
김민수=Kim Minsu (a name)
중이세요=is in the middle of (polite) · 중 + 이세요
끝나요=ends · 끝나다 + -아요 (polite)
아프고=hurts and · 아프다 + -고 (and)
오겠습니다=will come (formal; 비가 오겠습니다 = it will rain) · 오다 + -겠습니다
낮에는=in the daytime · 낮 + 에 + 는 (topic)
따뜻하지만=is warm, but · 따뜻하다 + -지만 (but)
춥겠습니다=will be cold (formal) · 춥다 + -겠습니다
맑겠습니다=will be clear (formal) · 맑다 + -겠습니다
오늘의=today’s · 오늘 + 의 (’s)
날씨입니다=it’s the weather (formal) · 날씨 + 입니다 (is)
오전에는=in the morning · 오전 + 에 + 는 (topic)
준비하세요=please prepare · 준비하다 + -세요 (polite request)
내리세요=please get off · 내리다 + -세요 (polite request)
호선으로=to Line … · 호선 (subway line) + 으로 (to)
갈아타세요=please change (trains) · 갈아타다 + -세요 (polite request)
길=road, way
언제까지=until when · 언제 + 까지 (until)
가져오세요=please bring · 가져오다 + -세요 (polite request)
이분은=this person (polite) · 이분 + 은 (topic marker)
선생님이세요=is a teacher (polite) · 선생님 + 이세요 (is, honorific)
크고=big and (키가 크고 = tall and) · 크다 + -고 (and)
누구예요=who is it? · 누구 + 예요 (is, polite)
나빠서=because it’s bad · 나쁘다 + -아서 (because)
주말=weekend
보냈어요=spent (time); sent · 보내다 + -었어요 (past, polite)
예뻤어요=was pretty · 예쁘다 + -었어요 (past, polite)
끝날=end (끝날 거예요 = will end) · 끝나다 + -ㄹ
지수=Jisu (a name)
준비=preparation
도와줄게요=I’ll help you (promise) · 도와주다 + -ㄹ게요
시작됩니다=starts (formal) · 시작되다 + -ㅂ니다
꺼=turn off (꺼 주세요) · 끄다 + -어
뛰지=(don’t) run · 뛰다 + -지 (마십시오 = don’t)
닫습니다=closes (formal) · 닫다 + -습니다
빌리실=borrow (polite, in front of a noun) · 빌리시다 + -ㄹ
분은=person (polite) · 분 + 은 (topic marker)
반까지=until half past · 반 (half) + 까지 (until)
층으로=to the … floor · 층 (floor) + 으로 (to)
오십시오=please come (formal) · 오다 + -십시오
언제예요=when is it? · 언제 + 예요 (is, polite)
사월=April
십일이에요=it’s the 10th · 십일 + 이에요 (is, polite)
맑아요=is clear, sunny · 맑다 + -아요 (polite)
쉴=rest (쉴 거예요 = will rest) · 쉬다 + -ㄹ
아팠어요=was sick · 아프다 + -았어요 (past, polite)
작아요=is small · 작다 + -아요 (polite)
무거워요=is heavy · 무겁다 + -어요 (polite)
공부할=study (공부할 거예요 = will study) · 공부하다 + -ㄹ
찾으러=to find, to take out (money) · 찾다 + -으러 (in order to)
만나러=to meet · 만나다 + -러 (in order to)
일하러=to work · 일하다 + -러 (in order to)
물으러=to ask · 묻다 + -으러 (in order to)
둘=two
셋=three
찍어요=takes (a photo) · 찍다 + -어요 (polite)
물어요=asks · 묻다 + -어요 (polite)
불러요=sings; calls · 부르다 + -어요 (polite)
쉬고=resting · 쉬다 + -고 (있다 = is …ing)
쉬어요=rests; is closed · 쉬다 + -어요 (polite)
월요일=Monday
작고=small and · 작다 + -고 (and)
저기=over there
어느=which
하나밖에=only one (with 없다) · 하나 + 밖에
찍어도=take a photo (찍어도 되다 = may take) · 찍다 + -어도
찍으면=if you take (a photo) · 찍다 + -으면 (if)
어디에서=where (at) · 어디 + 에서 (at)
방=room
흐리네요=oh, it’s cloudy · 흐리다 + -네요 (oh!)
가져올게요=I’ll bring it (promise) · 가져오다 + -ㄹ게요
가져올=bring (가져올 거예요 = will bring) · 가져오다 + -ㄹ
식사하세요=is having a meal (polite) · 식사하다 + -세요
전화하세요=is on the phone (polite) / please call · 전화하다 + -세요
매웠지만=was spicy, but · 맵다 + -었지만 (but, past)
좋아졌어요=has gotten better; came to like · 좋아지다 + -었어요 (past)
남자에=man (남자에 대해 = about the man) · 남자 + 에
시요=(three) o’clock · 시 + 요 (polite)
시간밖에=only … hour(s) (with a “no” word) · 시간 + 밖에
남았어요=is left · 남다 + -았어요 (past, polite)
뛰어요=runs · 뛰다 + -어요 (polite)
건강하겠어요=must be healthy · 건강하다 + -겠어요 (I guess)
일어나요=gets up · 일어나다 + -아요 (polite)
생겼다고=(says) came up · 생기다 + -었다고 (says that, past)
생겨서=because it came up · 생기다 + -어서 (because)
뭐라고=what (did they say)? · 뭐 + 라고 (says)
내라고=(tells) to hand in · 내다 + -라고 (tells to)
오지=(don’t) come · 오다 + -지 (마세요 = don’t)
읽으세요=please read · 읽다 + -으세요 (polite request)
4월=April
10월=October
10일=the 10th
11일=the 11th
4일=the 4th
14일=the 14th
감기네요=oh, it’s a cold · 감기 + 네요 (oh!)
언니예요=is my older sister · 언니 + 예요 (is, polite)
학생이에요=is a student · 학생 + 이에요 (is, polite)
동생이에요=is my younger sibling · 동생 + 이에요 (is, polite)
의사예요=is a doctor · 의사 + 예요 (is, polite)
박물관이에요=it’s a museum · 박물관 + 이에요 (is, polite)
카페예요=it’s a café · 카페 + 예요 (is, polite)
선물이에요=it’s a present · 선물 + 이에요 (is, polite)
신발이에요=they’re shoes · 신발 + 이에요 (is, polite)
어제는=yesterday (as for) · 어제 + 는 (topic marker)
토요일은=Saturday (as for) · 토요일 + 은 (topic marker)
토요일에는=on Saturday · 토요일 + 에 + 는 (topic marker)
여기에서는=here (as for) · 여기 + 에서 + 는 (topic marker)
어머니=mother
언니=older sister (of a girl)
음악=music
그림=picture, drawing
바다=sea
박물관=museum
지하철로=by subway · 지하철 + 로 (by)
버스로=by bus · 버스 + 로 (by)
젓가락으로=with chopsticks · 젓가락 + 으로 (with)
숟가락과=a spoon and · 숟가락 + 과 (and)
오른쪽으로=to the right · 오른쪽 + 으로 (toward)
왼쪽으로=to the left · 왼쪽 + 으로 (toward)
건너편에서=on the other side · 건너편 + 에서 (at)
역에서=at the station · 역 + 에서 (at)
계단에서=on the stairs · 계단 + 에서 (at)
일요일마다=every Sunday · 일요일 + 마다 (every)
나라마다=every country · 나라 + 마다 (every)
회사까지=to work · 회사 + 까지 (to)
어제부터=since yesterday · 어제 + 부터 (from)
오후부터=from the afternoon · 오후 + 부터 (from)
어제보다=than yesterday · 어제 + 보다 (than)
버스보다=than the bus · 버스 + 보다 (than)
커피보다=than coffee · 커피 + 보다 (than)
친구하고=with a friend · 친구 + 하고 (with)
가족하고=with my family · 가족 + 하고 (with)
산이나=the mountains or · 산 + 이나 (or)
감기에=a cold (감기에 걸리다 = catch a cold) · 감기 + 에
뜻처럼=like the meaning · 뜻 + 처럼 (like)
선생님같이=like the teacher · 선생님 + 같이 (like)
어머니께=to my mother (polite) · 어머니 + 께 (to)
어떤=what kind of'''
G={}
for l in H.split('\n'):
    k,v=l.split('=',1);G[k]=v
if __name__=='__main__':
    import sys
    miss=open('/tmp/miss.txt').read().split();out={};left=[]
    for t in miss:
        g=G.get(t) or auto(t)
        if g:out[t]=g
        else:left.append(t)
    json.dump(out,open('/tmp/glnew.json','w'),ensure_ascii=False,indent=0)
    print(len(out),'made; left:',left)
    for t in miss:
        if t not in G and t in out:print(t,'=',out[t])

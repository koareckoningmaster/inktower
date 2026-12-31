// adds the beginner part (foundation grammar, listening scenes, small exams, their word meanings and the beginner word order) to study.json
const fs=require('fs'),cp=require('child_process');const {F,B,Y}=require('./base.js');const D=JSON.parse(fs.readFileSync('./study.json','utf8'));
const OV={ // meanings that only fit inside one lesson
f02:{볼까요:'shall we watch? · 보다 + -ㄹ까요 (shall we?)'},f25:{가:'go (가 봤어요 = have been there) · 가다 + -아',봤어요:'have tried it, have done it · 보다 + -았어요 (past)',만들어:'make · 만들다 + -어'},f30:{봐요:'see you · 보다 + -아요'},
f32:{어서:'(어서 오세요 = welcome!) quickly',주무세요:'is sleeping (polite) · 주무시다 + -어요',오세요:'is coming (polite) · 오시다 + -어요',계세요:'is (somewhere), polite · 계시다 + -어요',찾으세요:'are you looking for? (polite) · 찾다 + -으세요'},
f31:{와:'wow!'},f36:{와:'wow!'},h12:{와:'wow!'},e26:{와:'wow!'},f37:{됐어요:'it has been (a time) · 되다 + -었어요',산:'living (산 지 = since I started living) · 살다 + -ㄴ',온:'came (온 지 = since coming) · 오다 + -ㄴ',일:'one',지:'since'},e23:{됐어요:'it has been (a time) · 되다 + -었어요',일:'one',온:'came (온 지 = since coming) · 오다 + -ㄴ',지:'since'},
h07:{나요:'have (열이 나다 = have a fever) · 나다 + -아요'},h11:{썼어요:'wears (안경을 쓰다 = wear glasses) · 쓰다 + -었어요'},h04:{네:'yes / four (네 명 = four people)'},e25:{네:'four (before a counter)'},h09:{이:'this / two (이 호선 = Line 2)'},h06:{이:'Lee (a family name)'},h02:{만:'ten thousand'},e28:{내세요:'please hand in · 내다 + -세요'},f05:{주무세요:'please sleep (polite) · 주무시다 + -어요'},f45:{의사가:'the doctor · 의사 + 가 (subject marker)'},e09:{찾으러:'to take out (money) · 찾다 + -으러 (in order to)'},f44:{먹었다고:'(says) already ate · 먹다 + -었다고 (says that, past)'},f12:{하고:'doing · 하다 + -고 (있다 = is …ing)'},f39:{하고:'and, with'}};
const rung=r=>{const [k,e,hl,nw,q,o,why]=r;const x={en:Array.isArray(e)?e.join(' '):e,nw,hl,q,o,a:0,why:why||''};if(Array.isArray(k)){x.ln=k;x.le=e}else x.ko=k;return x};
D.b=F.map(x=>({id:x.id,n:x.n,lv:1,g:x.g,m:x.m,kid:x.kid,rule:x.rule,trap:x.trap,hook:'',gl:OV[x.id],r:x.r.map(rung)}));
D.h=B.map(x=>({id:x.id,lv:1,sec:'L',q:x.q,ko:x.ko,en:x.en,eli5:x.eli5,gl:OV[x.id],r:x.r.map(rung)}));
D.e=Y.map(y=>({id:y.id,set:'e',lv:1,need:y.need,ln:y.ln,le:y.le,q:y.q,qe:y.qe,o:y.o,oe:y.oe,a:0,why:y.why,trap:[],gl:OV[y.id]}));
// word meanings
fs.writeFileSync('/tmp/miss.txt',(()=>{const bare=t=>t.replace(/^[^가-힣A-Za-z0-9]+|[^가-힣A-Za-z0-9]+$/g,'');const S=[];for(const x of [...F,...B])for(const r of x.r){if(Array.isArray(r[0]))r[0].forEach(l=>S.push(l[1]));else S.push(r[0]);r[5].forEach(o=>/[가-힣]/.test(o)&&S.push(o))}for(const q of Y){q.ln.forEach(l=>S.push(l[1]));S.push(q.q);q.o.forEach(o=>S.push(o))}const T=new Set();for(const s of S)for(const t of s.replace(/\(\s+\)/g,' ').split(/\s+/)){const b=bare(t);if(b&&/[가-힣]/.test(b)&&!D.gl[b])T.add(b)}return [...T].join(' ')})());
cp.execSync('python3 gl_base.py',{stdio:'inherit'});Object.assign(D.gl,JSON.parse(fs.readFileSync('/tmp/glnew.json','utf8')));
// which beginner words he already met in 1A, and in what order to teach the rest
const A1='집 가다 친구 만나다 공부하다 어디 무엇 책 버스 가방 오다 식당 병원 은행 밥 먹다 숙제 어제 영화 보다 저녁 고맙다 미안하다 정말 내일 같이 좋다 있다 하다 비싸다 없다 비 학생 돈 시간 선생님 지금 도서관 사다 매일 한국어 배우다 한국 이것 우유 우리 음식 타다 여기 운동 너무 많이 아니다 바쁘다 시장 물건 조금 택시 남자 여자 아니요 사람 토요일 산 맛있다 읽다 커피 차 마시다 주말 쉬다 좋아하다 자다 오늘 오후 오전 물 재미있다 작다 크다 하나 아침 날씨 공원 사진 일요일 모르다 빵 일어나다 그리고 노래 듣다 텔레비전 영어 여행 신문 살다 싸다 사과 바나나 과일 거기 신발 전화하다 교실 회사 가족 엄마 아이 부모님 생일 선물 일하다 학교 아주 점심 의자 언제 월요일 수요일 금요일 목요일 책상 여덟 다섯 일곱 여섯 아홉 이십 누구 얼마 아버지 어머니 카페 화장실 할머니 안녕하세요 전화 지하철 시계 대학교 음악 의사 바다 축구 모자 바지 옷 덥다 춥다 고양이 그것 대학생 나라 주다 배고프다 예쁘다'.split(' ');
const ix={};D.w.forEach((w,i)=>{if(ix[w.l]==null)ix[w.l]=i});D.a1=A1.map(l=>ix[l]).filter(i=>i!=null);const a1=new Set(D.a1);
const lem=t=>{const g=D.gl[t];if(!g)return [t];const s=(g.split(' · ')[1]||'').split(' + ')[0].trim();return [s,t].filter(Boolean)};const bare=t=>t.replace(/^[^가-힣A-Za-z0-9]+|[^가-힣A-Za-z0-9]+$/g,'');
const at={},sent={};const see=(s,n,en,key)=>{for(const t of s.replace(/\(\s+\)/g,' ').split(/\s+/)){const b=bare(t);if(!b)continue;for(const l of lem(b)){const i=ix[l];if(i==null)continue;if(at[i]==null)at[i]=n;if(key&&en&&!/\(\s/.test(s)){const L=s.length;if(!sent[i]||L<sent[i][4])sent[i]=[s,en,key,b,L]}break}}};
D.b.forEach((x,k)=>x.r.forEach((r,j)=>{if(r.ln)r.ln.forEach((l,q)=>see(l[1],k+1,r.le[q],`${x.id}_L${j}_${q}`));else see(r.ko,k+1,r.en,`${x.id}_L${j}`)}));
D.h.forEach((x,k)=>x.r.forEach((r,j)=>{const n=Math.min(46,Math.round((k+1)*46/14));if(r.ln)r.ln.forEach((l,q)=>see(l[1],n,r.le[q],`${x.id}_L${j}_${q}`));else see(r.ko,n,r.en,`${x.id}_L${j}`)}));
D.bo=D.w.map((w,i)=>i).filter(i=>D.w[i].b&&!a1.has(i)).sort((a,b)=>(at[a]||99)-(at[b]||99)||a-b);D.bat={};D.bo.forEach(i=>{if(at[i])D.bat[i]=at[i]});
let nx=0;for(const i in sent)if(D.w[i].b){D.w[i].ex=sent[i].slice(0,4);nx++}
fs.writeFileSync('./study.json',JSON.stringify(D));fs.writeFileSync('/home/claude/g/app/data/study.json',JSON.stringify(D));
console.log('1A words',D.a1.length,'| beginner words to teach',D.bo.length,'of which in the new sentences',Object.keys(D.bat).length,'| simple example sentences',nx);
console.log('first 60:',D.bo.slice(0,60).map(i=>D.w[i].l).join(' '));
// voices
const T=[];const V={'여':['F1','F3'],'남':['M1','M4']};const pz=s=>s.replace(/\s*\(\s+\)\s*\.?/g,', ').replace(/^, /,'').trim();const say=(k,t,v)=>T.push({k,t:pz(t),v});
[...D.b,...D.h].forEach((x,n)=>x.r.forEach((r,j)=>{const v=['F1','M1','F3','M4'][(n+j)%4];if(r.ln)r.ln.forEach((l,q)=>say(`${x.id}_L${j}_${q}`,l[1],V[l[0]][n%2]));else{say(`${x.id}_L${j}`,r.ko,v);if(/\(\s/.test(r.ko))say(`${x.id}_L${j}a`,r.ko.replace(/\(\s+\)/,r.o[0]),v)}}));
D.e.forEach((y,n)=>y.ln.forEach((l,q)=>say(`${y.id}_${q}`,l[1],V[l[0]][n%2])));fs.writeFileSync('tts2.json',JSON.stringify(T));console.log(T.length,'voice lines');

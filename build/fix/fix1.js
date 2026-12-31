/* fix1.js: corrections found when every line was read again (December 31, 2026). Runs after mkbase.js; safe to run twice.
   node fix/fix1.js  →  build/study.json, and the list of lines that need a new voice in fix/voice.json */
const fs=require('fs'),P=__dirname+'/../study.json';const D=JSON.parse(fs.readFileSync(P,'utf8'));const say=[];let n=0;const by={};for(const k of ['b','h','g','u','vl','s','y','e','x'])for(const x of D[k])by[x.id]=x;
const W=l=>{const w=D.w.find(w=>w.l===l);if(!w)throw Error('no word '+l);return w};const set=(o,k,v)=>{const a=JSON.stringify(o[k]);if(a!==JSON.stringify(v)){o[k]=v;n++}};
/* ---------- words: roots that belong to a different word with the same sound, and examples that used that other word ---------- */
for(const l of ['가장','과정','전하다','구두','팔','무리','사과하다'])set(W(l),'f',null);
set(W('일정하다'),'f',[['일','一'],['정','定']]);
for(const l of ['과정','구두','팔','무리','관리','차다'])if(W(l).ex&&!/^sx_b/.test(W(l).ex[2]))set(W(l),'ex',null);
set(W('과정'),'en','process; course');set(W('입장'),'en','position, point of view; entry');set(W('가사'),'en','housework; lyrics');set(W('지원하다'),'en','to apply for; to support');set(W('지원'),'en','application; support');set(W('구조'),'en','structure; rescue');set(W('대리'),'en','assistant manager (job title); acting for someone');set(W('신분'),'en','identity; social status');
const line=(key,id,j,k)=>{const x=by[id],r=x.r?x.r[j]:null;const ko=r?(r.ln?r.ln[k][1]:r.ko):x.ln[j][1];const en=r?(r.ln?String(r.en).split(/(?=👩|👨)/).map(z=>z.replace(/👩|👨/g,'').trim()).filter(Boolean)[k]:r.en):x.le[j];return [ko,en,key]};
set(W('사고'),'ex',[...line('g3d5_1','g3d5',1),'사고로']);set(W('수도'),'ex',[...line('v3536_L6_3','v3536',6,3),'수도를']);
/* ---------- glosses ---------- */
set(D.gl,'달라고','asking (someone) to give or do it for me · 달라 + -고 (달라고 하다 = ask for)');set(D.gl,'2호선으로','to Line 2 · 2호선 (Line 2) + 으로 (to)');
/* ---------- grammar stories: seven had no meaning in the title; pointers like “#19” meant nothing in the game ---------- */
const M={b1g2:'A, but B; or: here is the situation (A), and then B',b1g7:'worried that A might happen, so B',b1g19:'A, and on top of that B',b1g20:'instead of A, B; or: A is bad, but B makes up for it',b2g0:'thanks to A (a good result)',b2g2:'I noticed A, so I did B',b2g4:'if you keep doing A, B comes naturally'};for(const k in M)set(by[k],'m',M[k]);
const S={sp1:'…, you know (we both know it)',sp2:'…, you see (you didn’t know it)',sp3:'I saw it myself, and it was…',sp4:'I noticed…, though (said softly)',sp5:'it will probably…, so…'};for(const k in S)set(by[k],'m',S[k]);
for(const k of ['g','u','s'])for(const x of D[k])for(const f of ['kid','rule','trap','hook','eli5'])if(/ ?\(#\d+\)/.test(x[f]||''))set(x,f,x[f].replace(/ ?\(#\d+\)/g,''));
/* ---------- question types ---------- */
const u=(id,j)=>by[id].r[j];
set(u('l13',4),'en',u('l13',3).en);set(u('v3132',5),'en',u('v3132',4).en);
set(u('v3334',3),'ko','우주에서는 맛을 잘 느끼지 못해서 음식의 맛을 더 강하게 만듭니다.');set(u('v3334',3),'en','In space you can’t taste well, so food is made with a stronger flavour.');set(u('v3334',3),'hl','더 강하게');say.push({k:'v3334_L3',t:u('v3334',3).ko,v:'F1'});
/* “where does the sentence go?” needs its box sentence on screen, in lessons and in reviews */
for(const [j,b,e] of [[3,'이 비누는 냄새가 심해서 쓰기 불편했다.','This soap smelled so strong it was unpleasant to use.'],[4,'이러한 주민들의 노력 덕분에 도서관에는 점점 활기가 돌았다.','Thanks to these residents’ efforts, the library slowly came alive.']]){set(u('x3941',j),'bx',[b,e])}
set(u('x3941',4),'q','〈보기〉의 문장이 들어가기에 가장 알맞은 곳을 고르십시오.');set(u('x3941',4),'qe','Choose the best place for the sentence in the box.');
set(u('x3941',3),'nw','Which soap is “this soap”? The FIRST soap (최초 = the very first; fat + ash).');set(u('x3941',4),'nw','이러한 = this kind of. Which sentence tells you what the residents did?');
/* ---------- beginner scenes ---------- */
set(by.h09.r[2],'ko','여기에서 2호선으로 갈아타세요.');
/* ---------- boss questions: the choices are shuffled, so notes may not say ①②③ ---------- */
const why={g3a3:[/④ contradicts 거의 다 했는데\./,'“자료를 아직 시작하지 않았군요” contradicts 거의 다 했는데.'],g3b4:[/③ is HER view\./,'“직접 봐야 알 수 있다” is HER view.'],g3d2:[/① is the man’s\./,'“깨끗하게 읽어야 한다” is the man’s view.'],g4b1:[/① is her suggestion\./,'Online training is HER suggestion.'],g5a1:[/③ is the woman’s side\./,'“스스로 결정해야 한다” is the woman’s side.']};
for(const k in why)if(why[k][0].test(by[k].why))set(by[k],'why',by[k].why.replace(why[k][0],why[k][1]));
set(by.g4a3.ln,0,[by.g4a3.ln[0][0],'선생님께서는 버려진 가구를 고쳐서 무료로 나눠 주는 일을 하고 계신데요, 어떻게 시작하게 되셨어요?']);say.push({k:'g4a3_0',t:by.g4a3.ln[0][1],v:'F1'});
/* ---------- phrases ---------- */
set(by.r37,'en','the king’s meal table in the Joseon dynasty. It is usually described as having twelve side dishes (12첩 반상)');set(by.r37,'ex','수라상은 조선 시대 임금의 밥상이다.');set(by.r37,'exen','The surasang is the king’s meal table of the Joseon era.');say.push({k:'rare_r37_x',t:by.r37.ex,v:'M1'});
Object.assign(D.gl,{'수라상은':'the king’s meal table · 수라상 + 은 (topic marker)','임금의':'the king’s · 임금 (king) + 의 (possessive ’s)','밥상이다':'is a meal table · 밥상 + 이다 (is)','임금':'king','밥상':'meal table'});
/* examples that quoted a changed line */
for(const w of D.w){if(!w.ex)continue;const k=w.ex[2];if(k==='v3334_L3')set(w,'ex',[u('v3334',3).ko,u('v3334',3).en,k,w.l==='느끼다'?'느끼지':w.ex[3]]);else if(k==='g4a3_0')set(w,'ex',[by.g4a3.ln[0][1],w.ex[1],k,w.ex[3]]);else if(k==='rare_r37_x')set(w,'ex',w.l==='수라상'?[by.r37.ex,by.r37.exen,k,'수라상은']:null);else if(k==='h09_L2')set(w,'ex',[by.h09.r[2].ko,w.ex[1],k,w.ex[3]])}
/* ---------- what every choice means, shown after the answer; hints before the answer only in teaching steps, and then on every choice ---------- */
const OX={};for(const f of ['ox1.txt','ox2.txt'])for(const l of fs.readFileSync(__dirname+'/'+f,'utf8').split('\n')){const i=l.lastIndexOf('=',l.indexOf('=')<0?0:l.length);const m=/^(.*?)=(.*)$/.exec(l);if(m)OX[m[1]]=m[2]}
const clean=s=>String(s||'').replace(/ \(-[^)]*\)\)?$/,'').replace(/ \((?:그런데|그러면|게다가)\)$/,'').trim();let miss=[];
for(const k of ['g','u','b','h','vl'])for(const x of D[k])x.r.forEach((r,j)=>{if(!r.o.some(o=>/[가-힣]/.test(o)))return;const blank=/\(\s+\)|㉠/.test(r.ko||''),test=!!r.t||blank||/right\?|correct\?/i.test(r.q||'');const full=r.o.map((o,i)=>{if(!/[가-힣]/.test(o)||/\([A-Za-z’“]/.test(o)||/[a-z]{3}/.test(o))return '';const v=OX[o]||clean((r.oe||r.ox||[])[i]);if(!v&&!/^[가나다라]-[가나다라]/.test(o))miss.push(x.id+'.'+j+' '+o);return v});
  if(full.some(Boolean)){if(test||!r.oe){set(r,'ox',full);if(r.oe){delete r.oe;n++}}else set(r,'oe',full)}});
if(miss.length)console.log('no English yet:',miss.length,miss.slice(0,20));
/* she / he */
u('v3536',4).ox&&u('v3536',4).ox.forEach((t,i)=>{if(/^She is recruiting/.test(t))u('v3536',4).ox[i]='He is recruiting volunteers.'});
fs.writeFileSync(P,JSON.stringify(D));fs.writeFileSync(__dirname+'/voice.json',JSON.stringify(say));console.log('changes',n,'new voices',say.length);

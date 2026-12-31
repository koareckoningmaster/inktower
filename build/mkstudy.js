const fs=require('fs');const load=require('./load.js');load(['check5152.js','new_5152.js']);const {W,lemOf,toks,LG}=require('./bank.js');load(['l3/units3.js','split.js']);W.SPLITALL();
const {BASIC,SKIP,ONE}=require('./levels.js');const lem=require('./lem.json');const aud=new Set(require('./audkeys.json'));
const OEN=W.A2.OEN,STEM=W.A2.STEM;const clean=s=>String(s||'').replace(/<(?!\/?b>)[^>]+>/g,'').trim();
const stemEn=p=>{const k=p.replace(/\(\s+\)/g,'( )');for(const s in STEM)if(s===p||s===k||s.replace(/\s|\./g,'')===p.replace(/\s|\./g,''))return STEM[s].en;return ''};
const rung=(id,r)=>{const o={en:clean(r.en),nw:clean(r.nw),hl:r.hl,q:clean(r.q.p),o:r.q.o,a:r.q.a,why:clean(r.q.why)};if(r.ko)o.ko=r.ko;else o.ln=r.lines;if(r.tag)o.t=r.tag;const oe=r.q.o.map(x=>OEN[x]||'');if(oe.some(x=>x))o.oe=oe;if(/[가-힣]{4}/.test(r.q.p)){const e=stemEn(r.q.p);if(e)o.qe=e}return o};
const g=[];[['b1g',W.G,W.GLAD.b1],['b2g',W.G2,W.GLAD.b2]].forEach(([p,G,L])=>G.forEach((x,i)=>{const s2=p==='b2g'?(W.S2||[])[i]:null,gm=W.A2.GM[x.g]||{};g.push({id:p+i,n:g.length+1,g:x.g,tag:x.tag,kid:clean(x.kid||(s2&&s2.eli5)||''),hook:clean((s2&&s2.hook)||''),m:gm.m||'',rule:clean(x.rule),trap:clean(x.trap),r:L[i].map(r=>rung(p+i,r))})}));
const meta={};[...W.L3U,...W.L4U,...W.L5U].forEach(u=>meta[u.id]=u);
const u=lem.UO.map(id=>{const L=W.LADDERS[id],m=meta[id]||{};const lv=/^[kq]/.test(id)?4:/^[vx]/.test(id)?5:3;return {id,lv,sec:/듣기/.test(m.q)?'L':/읽기/.test(m.q)?'R':'W',q:m.q,ko:m.ko,en:m.en,hook:clean(L.hook),eli5:clean(L.eli5.replace(/<\/p>|<\/li>/g,'\n')),r:L.rungs.map(r=>rung(id,r))}});
const y=[];W.GYM.filter(s=>s.lv<=5).forEach(s=>s.items.forEach(it=>y.push({id:it.id,set:s.id,lv:s.lv,ln:it.lines,le:it.lines.map((x,j)=>W.EN[it.id+'_'+j]||''),q:it.q,qe:stemEn(it.q),o:it.o,oe:it.o.map(o=>OEN[o]||''),a:it.a,why:clean(it.why),trap:(it.trap||[]).map(clean)})));
W.TOPICS.forEach(t=>t.items.forEach(it=>y.push({id:it.id,set:t.id,lv:4,ln:it.lines,le:it.lines.map((x,j)=>W.TOPICS_EN[it.id+'_'+j]||''),q:it.q,qe:stemEn(it.q),o:it.o,oe:it.o.map(o=>OEN[o]||''),a:it.a,why:clean(it.why),trap:(it.trap||[]).map(clean),sh:1})));
const s=W.SPOKEN.map(x=>({id:x.id,g:x.g,kid:clean(x.kid),tip:clean(x.tip),hook:clean(x.hook),r:x.rungs.map(r=>({...rung(x.id,{...r,q:r.q||{p:'',o:[],a:0}}),en:clean(r.en||(r.lines||[]).map((_,j)=>W.SPOKEN_EN[x.id+'_L'+x.rungs.indexOf(r)+'_'+j]).join(' ')||W.SPOKEN_EN[x.id+'_L'+x.rungs.indexOf(r)])}))}));
const x=W.RARE.map(r=>({id:r.id,t:r.t,ic:r.ic,ko:r.ko,en:r.en,lit:r.lit||'',ex:r.ex,exen:r.exen}));
const v=W.VR.flatMap(R=>R.p.map(p=>({n:p.n,w:p.w,en:p.en,k:p.k.map(k=>[k[0],k[2]]),ad:p.ad,room:R.id})));
const vl=(Array.isArray(W.VLAD)?W.VLAD.map((L,i)=>[W.VR[i].id,L]):Object.entries(W.VLAD)).map(([id,L])=>{const R=W.VR.find(x=>x.id===id)||{};return {id:'vr'+id,room:id,ko:R.ko||R.k||'',en:R.en||R.e||'',r:(L.rungs||L).map(r=>rung(id,r))}});
const inst=W.RAMPQ.map(r=>r);
// words
const sil=JSON.parse(fs.readFileSync('../sil/words.json')).words,roots={};JSON.parse(fs.readFileSync('../sil/roots.json')).forEach(r=>roots[r.h]=r);const S={};Object.values(sil).forEach(w=>{if(w.al&&(!S[w.w]||w.lv))S[w.w]=S[w.w]||w});
const fam=l=>{const b=S[l]||S[l.replace(/(하다|되다|시키다|받다|당하다)$/,'')];if(!b||!b.al)return null;const a=b.al.filter(z=>roots[z.han]).map(z=>[z.syl,z.han]);return a.length?a:null};
// examples: shortest clean sentence with a voice clip and English
const EX={};const addEx=(ko,en,k,li)=>{if(!ko||!en||!aud.has(k)||ko.length>46||/\(\s*\)|㉠|\(가\)/.test(ko))return;toks(ko).forEach(t=>{const L=lemOf(t);if(L&&!L.glue&&L.l)(EX[L.l]=EX[L.l]||[]).push([ko,en,k,li,t])})};
let li=0;[...g,...u].forEach(q=>q.r.forEach((r,j)=>{li++;if(r.ko)addEx(r.ko,r.en,q.id+'_L'+j,li);else{const e=String(r.en).split(/(?=👩|👨)/).map(z=>z.replace(/👩|👨/g,'').trim()).filter(Boolean);if(e.length===r.ln.length)r.ln.forEach((z,k)=>addEx(z[1],e[k],q.id+'_L'+j+'_'+k,li))}}));y.forEach(it=>it.ln.forEach((l,j)=>addEx(l[1],it.le[j],it.id+'_'+j,li++)));x.forEach(r=>addEx(r.ex,r.exen,'rare_'+r.id+'_x',li++));
const best=l=>{const a=(EX[l]||[]).filter(e=>e[0].length>=7);if(!a.length)return null;a.sort((p,q)=>Math.abs(p[0].length-16)-Math.abs(q[0].length-16)||p[3]-q[3]);return a[0]};
const ok=l=>!SKIP.has(l)&&(l.length>1||ONE.has(l))&&!/^(\d|.*[^가-힣])/.test(l);
const first={};lem.A.forEach(e=>first[e.l]=e);const lids=lem.seq;const list=[];const seen=new Set();
const push=(l,by)=>{if(seen.has(l)||!ok(l))return;const en=LG[l];if(!en)return;seen.add(l);const ix=W.WIDX[l]==null?-1:W.WIDX[l];const e=best(l);list.push({l,en,ix,b:(BASIC.has(l)||(ix>=0&&ix<330))?1:0,by,f:fam(l),ex:e?[e[0],e[1],e[2],e[4]]:null})};
lem.A.slice().sort((a,b)=>a.first-b.first).forEach(e=>push(e.l,e.by));const nL=list.length;
Object.keys(W.WIDX).sort((a,b)=>W.WIDX[a]-W.WIDX[b]).forEach(l=>push(l,''));
console.log('words',list.length,'from lessons',nL,'basic',list.filter(w=>w.b).length,'new (lessons)',list.slice(0,nL).filter(w=>!w.b).length,'with example',list.filter(w=>w.ex).length,'with family',list.filter(w=>w.f).length,'no audio',list.filter(w=>w.ix<0).length);
console.log(list.slice(0,nL).filter(w=>!w.b).slice(0,70).map(w=>w.l).join(' '));
console.log('no example sample',list.filter(w=>!w.ex&&!w.b).slice(0,30).map(w=>w.l).join(' '));
const need=new Set();[...g,...u,...s,...vl].forEach(q=>q.r.forEach(r=>{(r.ko?[r.ko]:r.ln.map(z=>z[1])).concat(r.o).forEach(t=>toks(t).forEach(z=>need.add(z)))}));y.forEach(it=>it.ln.map(z=>z[1]).concat(it.o,[it.q]).forEach(t=>toks(t).forEach(z=>need.add(z))));x.forEach(r=>toks(r.ex+' '+r.ko).forEach(z=>need.add(z)));v.forEach(p=>toks(p.ad[0]).forEach(z=>need.add(z)));list.forEach(w=>w.ex&&toks(w.ex[0]).forEach(z=>need.add(z)));
const gl={};let nog=0;need.forEach(t=>{if(W.GL[t])gl[t]=W.GL[t];else nog++});console.log('gloss',Object.keys(gl).length,'missing',nog);
const rt={};list.forEach(w=>(w.f||[]).forEach(z=>{rt[z[1]]=[z[0],roots[z[1]].cue]}));
// more examples from the Silmari lessons for words the ladders never use in a short line
let sx=0;list.forEach(w=>{if(w.ex)return;const b=S[w.l]||S[w.l.replace(/(하다|되다)$/,'')];const z=b&&b.w===w.l&&(b.use||[]).filter(z=>z.ko&&z.en&&z.ko.length<=44).sort((p,q)=>Math.abs(p.ko.length-16)-Math.abs(q.ko.length-16))[0];if(z){w.ex=[z.ko,z.en,'sx_'+sx++,''];}});
console.log('with example now',list.filter(w=>w.ex).length,'from silmari',sx);
const syn=JSON.parse(fs.readFileSync('../sil/words.json')).syn;
fs.writeFileSync('study.json',JSON.stringify({g,u,y,s,x,v,vl,inst,w:list,gl,rt,syn}));console.log('study.json',fs.statSync('study.json').size);
console.log('check',g.filter(z=>!z.kid).map(z=>z.g),u.map(z=>z.id+z.sec+z.lv).join(' '),'y',y.length,'qe missing',[...new Set(y.filter(z=>!z.qe).map(z=>z.q))]);

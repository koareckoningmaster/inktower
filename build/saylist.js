// saylist.js: every line the game can speak: key, text, voice -> say.json. The voices are Supertonic 3, the same ones as in the Hanja app
const fs=require('fs'),D=require('./study.json'),N=require('./need.json'),T={};
const clean=s=>String(s).replace(/<[^>]+>/g,'').replace(/[“”"]/g,'').replace(/\s+/g,' ').trim();
const F=['F1','F3','F2','F5','F4'],M=['M1','M3','M2','M4','M5'];const h=s=>{let x=7;for(const c of s)x=(x*31+c.charCodeAt(0))>>>0;return x};
const put=(k,t,v,o)=>{t=clean(t);if(t)T[k]={k,t,v,...o}};
/* who says it: in a dialogue every speaker keeps one voice. Written speakers: 남 여, and names for groups */
const cast=(id,ln)=>{const seen={};let f=h(id)%3,m=(h(id)>>>3)%3;return ln.map(([w])=>{if(!seen[w])seen[w]=/^남|^M|아버지|아들|할아버지|👨/.test(w)?M[m++%5]:F[f++%5];return seen[w]})};
for(const k of ['b','h','g','u','vl','s'])for(const x of D[k])x.r.forEach((r,j)=>{const id=`${x.id}_L${j}`;if(r.ln){const c=cast(id,r.ln);r.ln.forEach((l,i)=>put(`${id}_${i}`,l[1],c[i]))}else if(r.ko){const v=h(id)%2?M[(h(id)>>>2)%3]:F[(h(id)>>>2)%3];const t=r.ko;if(/\(\s*\)|\(\s/.test(t)){/* a gap: the line is heard without it, and once more with the answer in it */put(id,t.replace(/\(\s*[^)]*\)/g,' … '),v,{gap:1});put(id+'a',t.replace(/\(\s*[^)]*\)/,r.o&&r.a!=null?r.o[r.a]:''),v,{full:1})}else put(id,t,v)}});
for(const y of [...D.e,...D.y]){const c=cast(y.id,y.ln);y.ln.forEach((l,i)=>put(`${y.id}_${i}`,l[1],c[i]))}
D.x.forEach(x=>{const v=h(x.id)%2?'M1':'F1';put('rare_'+x.id+'_k',x.ko,v);put('rare_'+x.id+'_x',x.ex,v)});D.inst.forEach((x,i)=>put('rq_'+i,x[0],'F3'));
D.v.forEach(v=>{put('va'+v.n,v.ad[0],v.n%2?'F2':'M2');put('vk'+v.n,v.k.map(x=>x[0]).join(', '),v.n%2?'F2':'M2')});
D.w.forEach((w,i)=>{const v=h(w.l)%2?'M1':'F1';put(w.ix>=0?'w_'+w.ix:'wx_'+i,w.l,v);if(w.ex&&w.ex[2]&&/^sx_|^wx/.test(w.ex[2]))put(w.ex[2],w.ex[0],h(w.ex[2])%2?M[(h(w.ex[2])>>>2)%3]:F[(h(w.ex[2])>>>2)%3])});
for(const l of require('./story.json'))T[l.k]={k:l.k,t:clean(l.t),v:l.v,p:l.p,r:l.r,w:l.w,m:l.m,st:1};
const all=[...new Set(Object.values(N).flat())],miss=all.filter(k=>!T[k]);const L=all.filter(k=>T[k]).map(k=>T[k]);
/* lessons and listening first, then the words in the order in which they are met */
fs.writeFileSync('say.json',JSON.stringify(L));const vc={};L.forEach(x=>vc[x.v]=(vc[x.v]||0)+1);console.log(L.length,'lines, without text',miss.length,miss.slice(0,12).join(' '),vc);console.log(L.filter(x=>x.gap||x.full).slice(0,6));const sp=new Set();for(const k of ['b','h','g','u','vl','s'])for(const x of D[k])for(const r of x.r)if(r.ln)r.ln.forEach(l=>sp.add(l[0]));for(const y of [...D.e,...D.y])y.ln.forEach(l=>sp.add(l[0]));console.log([...sp].join(' | '));

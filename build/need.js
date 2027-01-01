// every voice clip the game can play, grouped into packs that load when needed
const D=require('./study.json');const P={};const add=(p,k)=>{(P[p]=P[p]||[]).push(k)};
for(const x of [...D.b,...D.h,...D.g,...D.u,...D.vl,...D.s])x.r.forEach((r,j)=>{if(x.lv===1&&r.ko&&/\(\s/.test(r.ko))add('l_'+x.id,`${x.id}_L${j}a`);if(r.ln)r.ln.forEach((_,i)=>add('l_'+x.id,`${x.id}_L${j}_${i}`));else add('l_'+x.id,`${x.id}_L${j}`)});
D.e.forEach(y=>y.ln.forEach((_,i)=>add('y_e',`${y.id}_${i}`)));
const sets={};D.y.forEach(y=>{sets[y.set]=1;y.ln.forEach((_,i)=>add('y_'+y.set,`${y.id}_${i}`))});
D.x.forEach(x=>{add('rare','rare_'+x.id+'_k');add('rare','rare_'+x.id+'_x')});D.inst.forEach((_,i)=>add('inst','rq_'+i));
const kv=new Set(require('./audkeys.json'));/* ads that have a voice line */D.v.forEach(v=>{for(const k of ['va'+v.n,'vk'+v.n])if(kv.has(k))add('ads',k)});
D.w.forEach((w,i)=>{add('w'+Math.floor(i/150),w.ix>=0?'w_'+w.ix:'wx_'+i)});
D.w.forEach((w,i)=>{if(w.ex&&w.ex[2]&&/^sx_|^wx/.test(w.ex[2]))add('w'+Math.floor(i/150),w.ex[2])});
require('./story.json').forEach(l=>add('story',l.k));
const said=new Set(require('fs').existsSync('say')?require('fs').readdirSync('say').map(f=>f.replace('.mp3','')):[]);
let miss=[];for(const p in P){P[p]=[...new Set(P[p])];for(const k of P[p])if(!said.has(k))miss.push(p+':'+k)}
require('fs').writeFileSync('need.json',JSON.stringify(P));console.log(Object.keys(P).length,'packs',Object.values(P).flat().length,'clips; missing',miss.length,miss.slice(0,20).join(' '));

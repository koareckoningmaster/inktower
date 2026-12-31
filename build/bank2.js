const fs=require('fs');const load=require('./load.js');
load(['check5152.js']);load(['new_5152.js']);
const {W,lemOf,toks,LG}=require('./bank.js');load(['l3/units3.js','l3/mockl.js']);
console.log('w51 meta',W.L3U.filter(u=>/w5|l3g|r10/.test(u.id)).map(u=>[u.id,u.q,u.ko,u.en].join('|')));
console.log('VL keys',Object.keys(W).filter(k=>/^V/.test(k)),Object.keys(W.LADDERS).length);
const vm=require('vm');const aud=new Set();for(const f of fs.readdirSync(load.R).filter(x=>/^aud_.*\.js$/.test(x)&&x!=='aud_gym.js')){const s=fs.readFileSync(load.R+f,'utf8');const re=/"([A-Za-z0-9_]+)":\s*"data:audio/g;let m;while(m=re.exec(s))aud.add(m[1])}
console.log('aud keys',aud.size);fs.writeFileSync('audkeys.json',JSON.stringify([...aud]));
console.log([...aud].filter(k=>/^(rare_r01|v[a-z]*1$|vk1_|rq_0|rg_|sp1_|spq1|tp_work1_|vrbath|c0_|bc0_)/.test(k)).join(' '));
let miss=[];const chk=(k)=>{if(!aud.has(k))miss.push(k)};
const R=[];[['b1g',W.GLAD.b1],['b2g',W.GLAD.b2]].forEach(([p,a])=>a.forEach((l,i)=>l.forEach((r,j)=>R.push([p+i+'_L'+j,r]))));
for(const k in W.LADDERS)W.LADDERS[k].rungs.forEach((r,j)=>R.push([k+'_L'+j,r]));
R.forEach(([k,r])=>r.lines?r.lines.forEach((x,j)=>chk(k+'_'+j)):chk(k));
W.GYM.forEach(g=>g.items.forEach(it=>it.lines.forEach((x,j)=>chk(it.id+'_'+j))));
console.log('missing audio',miss.length,miss.slice(0,20));
let en=0,noen=[];W.GYM.forEach(g=>g.items.forEach(it=>it.lines.forEach((x,j)=>{if(W.EN[it.id+'_'+j])en++;else noen.push(it.id+'_'+j)})));console.log('gym en',en,'missing',noen.length,noen.slice(0,5));
const koOpt=new Set();R.forEach(([k,r])=>r.q.o.forEach(o=>{if(/[가-힣]/.test(o)&&!/[a-z]{3}/i.test(o))koOpt.add(o)}));W.GYM.forEach(g=>g.items.forEach(it=>it.o.forEach(o=>koOpt.add(o))));
const noOE=[...koOpt].filter(o=>!W.A2.OEN[o]);console.log('korean options',koOpt.size,'without English',noOE.length,noOE.slice(0,25));
const qs=new Set();R.forEach(([k,r])=>{if(/[가-힣]{4}/.test(r.q.p))qs.add(r.q.p)});console.log('korean question lines',qs.size,[...qs].filter(q=>!W.A2.STEM[q]).slice(0,40));

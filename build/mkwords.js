const fs=require('fs');const load=require('./load.js');const {W,lemOf,toks,LG}=require('./bank.js');load(['check5152.js','new_5152.js','l3/units3.js']);
const O3=['l12','l48','w51','l912','w52','ad5','ad6','l13','w53','l14','l1719','ad7','ad8','r9','l16','l3g','r10','g12','r1315','l20','l15','r1618','g34','r1112','r1920'],O4=['k2324','k2122','q2527','k2526','q2122','k2728','q2324','k2930','q2831'],O5=['v3132','v3334','x3234','v3536','x3538','v3738','x3941','v3940'];
const UO=[...O3,...O4,...O5];
const txt=r=>r.ko?[r.ko]:r.lines.map(x=>x[1]);
const seq=[];const G=[...W.GLAD.b1.map((l,i)=>['b1g'+i,l]),...W.GLAD.b2.map((l,i)=>['b2g'+i,l])];
for(let i=0;i<Math.max(G.length,UO.length);i++){if(G[i])seq.push([G[i][0],G[i][1].flatMap(r=>txt(r).concat(r.q.o))]);if(UO[i])seq.push([UO[i],W.LADDERS[UO[i]].rungs.flatMap(r=>txt(r).concat(r.q.o))])}
W.GYM.filter(g=>g.lv<=5).forEach(g=>g.items.forEach(it=>seq.push([it.id,it.lines.map(x=>x[1]).concat(it.o)])));
W.TOPICS.forEach(t=>seq.push([t.id,t.words.map(x=>x[0]).concat(t.items.flatMap(it=>it.lines.map(x=>x[1]).concat(it.o||[])))]));
W.RARE.forEach(r=>seq.push([r.id,[r.ex]]));
const M=new Map();seq.forEach(([id,ts],li)=>ts.forEach(t=>toks(t).forEach(s=>{const L=lemOf(s);if(!L||L.glue||!L.l)return;const e=M.get(L.l)||{l:L.l,en:LG[L.l]||L.m,first:li,by:id,n:0,ex:[]};e.n++;M.set(L.l,e)})));
const A=[...M.values()].map(e=>({...e,ix:W.WIDX[e.l]==null?-1:W.WIDX[e.l]}));
console.log('lemmas',A.length,'no audio',A.filter(e=>e.ix<0).length,A.filter(e=>e.ix<0).slice(0,40).map(e=>e.l).join(' '));
console.log('one syllable',A.filter(e=>e.l.length<2).map(e=>e.l+'='+e.en).slice(0,90).join(' ; '));
console.log('names?',A.filter(e=>/name|\(person/i.test(e.en)).map(e=>e.l+'='+e.en).join(' ; '));
const b=A.filter(e=>e.ix>=0&&e.ix<450);console.log('basic by freq <450:',b.length);console.log('sample 400-450',A.filter(e=>e.ix>=380&&e.ix<450).map(e=>e.l).join(' '));console.log('sample rest',A.filter(e=>e.ix>=450).slice(0,120).map(e=>e.l+'='+e.en).join(' ; '));
fs.writeFileSync('lem.json',JSON.stringify({A,seq:seq.map(s=>s[0]),UO}));

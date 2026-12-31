// Builds the study bank for the game from the TOPIK app's own data (no past-exam items).
const fs=require('fs');const load=require('./load.js');
const FILES=['data.js','g2.js','g2s.js','wordidx.js','lemma.js','gl.js','vocab.js','rare.js','spoken.js','topics.js','rampdata.js','gym/data.js','l3/ch1data.js','l3/ch2data.js','l3/ch3data.js','l3/ch4data.js','l3/ch5data.js','l3/ch6data.js','l3/ch7data.js','l3/units1.js','l3/units2.js','l3/units3.js','l4/ch1data.js','l4/ch2data.js','l4/units.js','l5/ch1data.js','l5/ch2data.js','l5/units.js','ladders.js','ladders3.js','ladders456.js','ladders_ext.js','gladders.js','vladders.js','en.js','a2data.js','plan.js'];
const W=load(FILES);
const PARTICLE=new Set(['은','는','이','가','을','를','에','에서','도','하고','의','와','과','로','으로','만','까지','부터','에게','한테','께','요','랑','이랑','처럼','보다','마다','밖에','이나','나','든지','이에요','예요','입니다','이다']);
const outer=m=>{m=m.trim();if(m[0]!=='('||!m.endsWith(')'))return false;let d=0;for(let i=0;i<m.length;i++){d+=(m[i]==='(')-(m[i]===')');if(!d)return i===m.length-1}return false};
const LG=W.LEMG;
function lemRaw(s){const g=W.GL[s];if(!g)return null;const p=g.split(' · ');const m=p[0];if(outer(m)||PARTICLE.has(s))return {glue:1,s,m};if(p.length<2)return {l:s,s,m};let f=p.slice(1).join(' · ').split(' + ')[0].trim().replace(/\(.*?\)/g,'').trim();f=f.split(/ or |\//)[0].trim();if(!/^[가-힣]+$/.test(f))f=s;if(PARTICLE.has(f)&&f!=='보다')return {glue:1,s,m};return {l:f,s,m}}
function lemOf(s){const L=lemRaw(s);if(!L||L.glue)return L;const F=LG.__fix||{};const l=F[s]||F[L.l]||L.l;if((LG.__glue||[]).includes(l))return {glue:1,s,m:L.m};return {l,s,m:LG[l]||L.m}}
const toks=t=>[...new Set(String(t||'').match(/[가-힣]+/g)||[])];
module.exports={W,lemOf,toks,LG};
if(require.main===module){
 const U=[...W.L3U,...W.L4U,...W.L5U];const have=new Set(U.map(u=>u.id));
 console.log('units3 missing:',W.PLAN?W.PLAN.ORDER3.filter(x=>!have.has(x)):'noplan');
 // missing gloss tokens over all rungs
 let miss=new Set(),tot=new Set();const each=r=>(r.ko?[r.ko]:r.lines.map(x=>x[1])).concat(r.q?r.q.o:[]);
 const R=[];[...W.GLAD.b1.map((l,i)=>['b1g'+i,l]),...W.GLAD.b2.map((l,i)=>['b2g'+i,l])].forEach(([k,l])=>l.forEach((r,j)=>R.push([k+'_L'+j,r])));for(const k in W.LADDERS)W.LADDERS[k].rungs.forEach((r,j)=>R.push([k+'_L'+j,r]));
 R.forEach(([k,r])=>each(r).forEach(t=>toks(t).forEach(x=>{tot.add(x);if(!W.GL[x])miss.add(x)})));
 console.log('tokens',tot.size,'no gloss',miss.size,[...miss].slice(0,60).join(' '));
 console.log('EN keys',Object.keys(W.EN).slice(0,6),Object.keys(W.EN).filter(k=>/^g4a1/.test(k)));
 console.log('A2 keys',Object.keys(W.A2),JSON.stringify(W.A2).length);for(const k of Object.keys(W.A2))console.log(' ',k,JSON.stringify(W.A2[k]).slice(0,260));
 console.log(Object.keys(W).filter(k=>/G2S|STORY|KID/i.test(k)));
}

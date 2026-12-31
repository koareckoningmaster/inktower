const load=require('./load.js');
const FILES=['data.js','g2.js','wordidx.js','lemma.js','gl.js','vocab.js','rare.js','spoken.js','topics.js','rampdata.js','gym/data.js','l3/ch1data.js','l3/ch2data.js','l3/ch3data.js','l3/ch4data.js','l3/ch5data.js','l3/ch6data.js','l3/ch7data.js','l3/units1.js','l3/units2.js','l3/units3.js','l4/ch1data.js','l4/ch2data.js','l4/units.js','l5/ch1data.js','l5/ch2data.js','l5/units.js','l6/data.js','l6/gloss.js','l6/units.js','ladders.js','ladders3.js','ladders456.js','ladders_ext.js','gladders.js','vladders.js','dfix_data.js','dfix.js','en.js'];
const W=load(FILES);
const U=[...W.L3U,...W.L4U,...W.L5U];
console.log('units',U.map(u=>u.id+'|'+u.lv+'|'+u.q+'|'+u.ko+'|'+u.en).join('\n'));
// how many rungs lack q, types of ops
let n=0,noq=0,opt={};for(const k in W.LADDERS)for(const r of W.LADDERS[k].rungs){n++;if(!r.q)noq++;else opt[r.q.o.length]=(opt[r.q.o.length]||0)+1}
console.log('rungs',n,'noq',noq,opt);
const missing=['r1315','r1618','w53','g34','q2324','x3538','r10','l15','l16','r1112'];
for(const k of missing){const L=W.LADDERS[k];if(L)console.log(k,Object.keys(L),L.rungs.map(r=>Object.keys(r).join(',')).join(' || '))}
console.log(JSON.stringify(W.LADDERS.r1315.rungs[3]).slice(0,900));console.log(JSON.stringify(W.LADDERS.r10.rungs[2]).slice(0,900));console.log(JSON.stringify(W.LADDERS.w53.rungs[3]).slice(0,700));
console.log('hook',Object.entries(W.LADDERS).slice(0,3).map(([k,v])=>k+': '+v.hook).join('\n'));
console.log(JSON.stringify(W.dfix_data||W.DFIX||Object.keys(W).filter(k=>/FIX/i.test(k))).slice(0,300));
console.log('GYM item',JSON.stringify(W.GYM.find(g=>g.id==='g4').items[0]).slice(0,1200));

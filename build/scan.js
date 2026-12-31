const load=require('./load.js');
const W=load(['data.js','g2.js','wordidx.js','lemma.js','gl.js','vocab.js','rare.js','spoken.js','topics.js','rampdata.js','gym/data.js','l3/ch1data.js','l3/ch2data.js','l3/ch3data.js','l3/ch4data.js','l3/ch5data.js','l3/ch6data.js','l3/ch7data.js','l3/units1.js','l3/units2.js','l3/units3.js','l4/ch1data.js','l4/ch2data.js','l4/units.js','l5/ch1data.js','l5/ch2data.js','l5/units.js','l6/data.js','l6/gloss.js','l6/units.js','ladders.js','ladders3.js','ladders456.js','ladders_ext.js','gladders.js','vladders.js','dfix_data.js','dfix.js']);
const sh=(o,n=700)=>JSON.stringify(o).slice(0,n);
console.log('GLAD',Object.keys(W.GLAD),W.GLAD.b1.length,W.GLAD.b2.length,'rungs',new Set([...W.GLAD.b1,...W.GLAD.b2].map(x=>x.length)));
console.log(sh(W.GLAD.b2[7],1500));
console.log('LAD',Object.entries(W.LADDERS).map(([k,v])=>k+':'+v.rungs.length).join(' '));
for(const k of ['k2324','ad5','r9','v3334','w51','l12']){const L=W.LADDERS[k];console.log('\n',k,L.title,'|',sh(L.rungs[0],420),'\n   last:',sh(L.rungs[L.rungs.length-1],900))}
console.log('\nGYM',W.GYM.map(g=>g.id+' lv'+g.lv+' n'+g.items.length+' '+g.en).join('\n'));
console.log('\nG keys',Object.keys(W.G[0]),Object.keys(W.G2[0]));
console.log('L',sh(W.L[0]),'Q',sh(W.Q[0]));

const load=require('./load.js');const W=load(['wordidx.js','lemma.js','gl.js','vocab.js','rare.js','spoken.js','topics.js','l4/ch2data.js','vladders.js','ladders.js','ladders3.js','ladders456.js','plan.js']);
console.log(W.RARE.map(r=>[r.id,r.t,r.ko,r.en].join('|')).join('\n'));
console.log('\nIDIOMS',W.L4C2.idioms.map(x=>x[0]+'='+x[2]).join(' ; '));
console.log('\nVR',W.VR.map(r=>r.id+': '+r.p.map(p=>p.w+'='+p.en).join(', ')).join('\n'));
console.log('\nVLAD',Object.keys(W.LADDERS).filter(k=>/^vr/.test(k)).map(k=>k+':'+W.LADDERS[k].rungs.length).join(' '));
console.log('\nSPOKEN',W.SPOKEN.map(s=>s.g).join(' '),'TOPICS',W.TOPICS.map(t=>t.id+' '+t.words.length+'w '+t.items.length+'i').join(', '));

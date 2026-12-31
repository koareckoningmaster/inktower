const load=require('./load.js');const W=load(['data.js','g2.js','gladders.js','dfix_data.js','dfix.js']);
const all=[...W.G.map((g,i)=>({...g,L:W.GLAD.b1[i]})),...W.G2.map((g,i)=>({...g,L:W.GLAD.b2[i]}))];
all.forEach((g,i)=>console.log(i+1,'|',g.g,'|',g.tag,'|',(g.kid||'').slice(0,60),'|',g.L.map(r=>r.ko||r.lines.map(x=>x[1]).join('/')).join(' ▸ ').slice(0,330)));

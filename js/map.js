/* map.js: a branching map for each act. Paths never cross, every path has a chest halfway and a fire before the boss. */
(function(R){
const MT=R.MT=R.MT||{};
MT.ROWS=13;MT.COLS=6;
MT.makeMap=run=>{const d=MT.dice(run,'map'),H=MT.ROWS,W=MT.COLS;const N=[];for(let y=0;y<H;y++)N.push(Array(W).fill(null));const edges=new Set();const node=(x,y)=>N[y][x]=N[y][x]||{x,y,to:[],from:0};
  const starts=[];for(let p=0;p<6;p++){let x=d.int(0,W-1);if(p===1)while(x===starts[0])x=d.int(0,W-1);starts.push(x);let c=node(x,0);for(let y=0;y<H-1;y++){let opts=[-1,0,1].map(k=>c.x+k).filter(k=>k>=0&&k<W&&!(k!==c.x&&edges.has(y+':'+k+'>'+c.x)));const nx=d.pick(opts);const t=node(nx,y+1);if(!edges.has(y+':'+c.x+'>'+nx)){edges.add(y+':'+c.x+'>'+nx);c.to.push(nx);t.from++}c=t}}
  const mid=6,last=H-1;for(let y=0;y<H;y++)for(let x=0;x<W;x++){const n=N[y][x];if(!n)continue;n.jx=d.int(-14,14);n.jy=d.int(-10,10);if(y===0)n.t='enemy';else if(y===mid)n.t='chest';else if(y===last)n.t='rest'}
  /* everything else: weighted, with the usual rules */
  const parents=(x,y)=>y?N[y-1].filter(n=>n&&n.to.includes(x)):[];
  for(let y=1;y<last;y++){if(y===mid)continue;for(let x=0;x<W;x++){const n=N[y][x];if(!n)continue;const ps=parents(x,y).map(p=>p.t),sib=new Set();parents(x,y).forEach(p=>p.to.forEach(k=>{const s=N[y][k];if(s&&s!==n&&s.t)sib.add(s.t)}));
    const w=[['enemy',40],['event',30],['elite',y>=4?((run.stage||0)>=1?22:14):0],['rest',y>=4&&y<last-1?12:0],['shop',y>=2?7:0]].map(([t,v])=>{if(['elite','rest','shop'].includes(t)&&ps.includes(t))v=0;if(sib.has(t)&&t!=='enemy')v*=.25;return [t,v]});n.t=d.weighted(w)}}
  /* at least one shop and two elites on the map */
  const all=N.flat().filter(n=>n&&n.y>0&&n.y<last&&n.y!==mid);const cnt=t=>all.filter(n=>n.t===t).length;for(const [t,min,lo] of [['shop',2,2],['elite',(run.stage||0)>=1?3:2,4]]){let g=0;while(cnt(t)<min&&g++<60){const n=d.pick(all.filter(n=>n.y>=lo&&(n.t==='enemy'||n.t==='event')));if(!n)break;if(!parents(n.x,n.y).some(p=>p.t===t)&&!n.to.some(k=>N[n.y+1][k]&&N[n.y+1][k].t===t))n.t=t}}
  return {act:run.act,rows:N,at:null,path:[]}};
MT.mapNext=m=>{if(!m.at)return m.rows[0].filter(Boolean);if(m.at.y===MT.ROWS-1)return ['boss'];return m.at.to.map(x=>m.rows[m.at.y+1][x])};
/* what a “?” turns into: the longer something has not shown up, the likelier it gets */
MT.unknown=run=>{const u=run.unk=run.unk||{enemy:10,shop:3,chest:2};const d=MT.dice(run,'event');const r=d.next()*100;let a=0;for(const k of ['enemy','shop','chest']){a+=u[k];if(r<a){u[k]={enemy:10,shop:3,chest:2}[k];return k}}u.enemy+=10;u.shop+=3;u.chest+=2;
  /* the rest are events: writing carved on walls (reading and writing ladders) and stories, taking turns */
  run.evn=(run.evn||0)+1;return run.evn%2===1?'wall':'story'};
MT.pickEvent=run=>{const d=MT.dice(run,'event');let l=MT.EVENTS.filter(e=>!run.seen.events.includes(e.id));if(!l.length){run.seen.events=[];l=MT.EVENTS}const e=d.pick(l);run.seen.events.push(e.id);return e};
MT.makeShop=run=>{const d=MT.dice(run,'shop'),off=MT.has(run,'abacus')?.8:1;const pr=(lo,hi)=>Math.round(d.int(lo,hi)*off);const P={C:[45,55],U:[68,82],R:[135,165],N:[75,95]};const cards=[];const types=['A','A','S','S','P'];const not=[];for(const t of types){let id,g=0;do{id=MT.rollCard(run,{type:t,not,keepPity:1,rar:t==='P'?d.weighted([['U',75],['R',25]]):d.weighted([['C',54],['U',37],['R',9]])})}while((MT.CARDS[id].t!==t||not.includes(id))&&g++<40);not.push(id);cards.push({c:MT.mkCard(id),p:pr(...P[MT.CARDS[id].r])})}
  const sale=d.int(0,4);cards[sale].p=Math.round(cards[sale].p/2);cards[sale].sale=1;const id=d.shuffle(Object.keys(MT.CARDS).filter(k=>MT.CARDS[k].r==='N'&&!(MT.lockedCards&&MT.lockedCards().has(k)))).slice(0,2);const idioms=id.map(k=>({c:MT.mkCard(k),p:pr(...P.N)}));
  const rel=[];const RP={C:[145,160],U:[190,220],R:[250,280],S:[140,165]};for(let i=0;i<3;i++){let k,g=0;do{k=i===2?d.pick(['cloth','recorder'].filter(z=>!MT.has(run,z)).concat(MT.has(run,'cloth')&&MT.has(run,'recorder')?[MT.rollRelic(run)]:[])):MT.rollRelic(run)}while(rel.some(r=>r.id===k)&&g++<20);rel.push({id:k,p:pr(...RP[MT.RELICS[k].r]||[150,170])})}
  const pots=[];for(let i=0;i<3;i++){let k,g=0;do{k=MT.rollPotion(run)}while(pots.some(p=>p.id===k)&&g++<20);pots.push({id:k,p:pr(...({C:[48,58],U:[60,72],R:[82,96]}[MT.POTIONS[k].r]||[48,72]))})}return {cards,idioms,rel,pots,cut:Math.round(run.removeCost*off),haggled:0}};
})(typeof window!=='undefined'?window:globalThis);

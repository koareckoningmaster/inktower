/* sts2.js: the measuring stick. Enemies with the published numbers of Slay the Spire 2 (wiki, December 2026), played by the same robot
   with this game's cards and NO study bonuses. It shows how much health that game takes from this player, fight by fight. */
{const E={},foe=(id,hp,o)=>{E[id]={id,k:id,e:id,hp,art:'x',...o}};const A=(d,h,o)=>({k:'',e:'',ic:'atk',d,h:h||1,...o}),X=(run,o)=>({k:'',e:'',ic:'x',run,...o});const cyc=(...l)=>(g,e)=>l[e.n%l.length];const me=g=>g.P,junk=(g,n,w)=>g.add('slip',w||'disc',n);
foe('nibbit',[42,46],{ai:cyc('a','b','c'),moves:{a:A(12),b:A(6,1,{b:5}),c:X((g,e)=>g.pow(e,'str',2))}});
foe('nibbitF',[42,46],{ai:cyc('b','c','a'),moves:E.nibbit.moves});foe('nibbitB',[42,46],{ai:cyc('c','a','b'),moves:E.nibbit.moves});
foe('mawler',[72,72],{ai:(g,e)=>{const h=e.hist;let l=[['a',1],['b',1],['c',e.mem.c?0:1]].filter(x=>x[0]!==h[h.length-1]);const m=g.d.weighted(l);if(m==='c')e.mem.c=1;return m},moves:{a:A(14),b:A(4,2),c:X(g=>g.pow(me(g),'vuln',3))}});
foe('slug',[25,27],{ai:(g,e)=>e.n?['a','b','c'][(e.mem.s+e.n)%3]:['a','b','c'][(e.mem.s=g.d.int(0,2))%3],moves:{a:A(3,2),b:A(8),c:X(g=>g.pow(me(g),'frail',2))}});
foe('vine',[61,61],{ai:cyc('a','b','c'),moves:{a:A(6,2),b:A(8,1,{run:g=>g.pow(me(g),'grab',1)}),c:A(16)}});
foe('byrd',[81,84],{elite:1,onRoundEnd:(g,e)=>g.pow(e,'str',1),ai:cyc('a','b'),moves:{a:A(17),b:A(3,3)}});
foe('effigy',[127,127],{elite:1,ai:(g,e)=>e.n===0?'s':e.n===1?'w':'a',moves:{s:X(()=>0),w:X((g,e)=>g.pow(e,'str',10)),a:A(13)}});
foe('vantom',[173,173],{boss:1,init:(g,e)=>{e.mem.sl=9},modIn:(g,e,n)=>e.mem.sl>0?1:n,onHurt:(g,e,n,o)=>{if(o.atk&&e.mem.sl>0)e.mem.sl--},ai:cyc('a','b','c','d'),moves:{a:A(7),b:A(6,2),c:A(27,1,{run:g=>junk(g,3)}),d:X((g,e)=>g.pow(e,'str',2))}});
foe('beast',[252,252],{boss:1,ai:(g,e)=>{if(e.mem.p){const k=e.mem.k++;return ['c','d','e'][k%3]}return e.n?'b':'a'},onHurt:async(g,e)=>{if(!e.mem.p&&e.hp<=150){e.mem.p=1;e.mem.k=0;if((e.pw.str||0)>0)g.setPow(e,'str',0);await g.pow(e,'stun',1)}},moves:{a:X(()=>0),b:A(18,1,{run:(g,e)=>g.pow(e,'str',2)}),c:X(()=>0),d:A(15),e:A(17,1,{run:(g,e)=>g.pow(e,'str',3)})}});
foe('chompA',[60,64],{pw:{ward:2},ai:cyc('a','b'),moves:{a:A(8,2),b:X(g=>junk(g,3))}});foe('chompB',[60,64],{pw:{ward:2},ai:cyc('b','a'),moves:E.chompA.moves});
foe('toad',[116,119],{ai:cyc('a','b','c'),moves:{a:X((g,e)=>g.pow(e,'thorns',5)),b:A(23,1,{run:(g,e)=>g.pow(e,'thorns',-5)}),c:A(17)}});
foe('hunter',[121,121],{ai:(g,e)=>e.n?(g.d.chance(.5)?'a':'b'):'t',moves:{t:X(g=>g.pow(me(g),'weak',1)),a:A(17),b:A(7,3)}});
foe('prism',[161,161],{elite:1,ai:cyc('a','a','b','c'),moves:{a:A(15),b:A(5,3),c:A(8,1,{run:g=>g.pow(me(g),'vuln',1)})}});
foe('insat',[321,321],{boss:1,ai:(g,e)=>e.n?['t','l','s','t'][(e.n-1)%4]:'q',moves:{q:X(g=>junk(g,3)),t:A(8,2),l:A(28),s:X((g,e)=>g.pow(e,'str',2))}});
foe('frog',[191,191],{init:(g,e)=>{e.block=15;e.mem.pl=15},onRoundEnd:(g,e)=>{if(e.mem.pl>0){e.mem.pl--;e.block+=e.mem.pl}},ai:cyc('a','b','c','d'),moves:{a:A(13,1,{run:g=>g.pow(me(g),'frail',2)}),b:A(21),c:X((g,e)=>g.pow(e,'str',5)),d:A(35)}});
foe('owl',[234,234],{ai:cyc('a','b','c','d'),moves:{a:A(16),b:A(4,6),c:X((g,e)=>{e.mem.soar=1}),d:A(33,1,{run:async(g,e)=>{e.mem.soar=0;await g.pow(me(g),'vuln',4)}})},modIn:(g,e,n)=>e.mem.soar?n*.5:n});
foe('slime',[266,266],{ai:cyc('a','b','c','d'),moves:{a:X(g=>junk(g,7)),b:A(4,4),c:X(async(g,e)=>{await g.pow(me(g),'weak',3);await g.pow(e,'str',3)}),d:A(30)}});
foe('mecha',[300,300],{elite:1,ai:(g,e)=>e.n?['f','w','h'][(e.n-1)%3]:'c',moves:{c:A(25),f:A(8,1,{run:g=>junk(g,3)}),w:X((g,e)=>g.pow(e,'str',5),{b:15}),h:A(35)}});
foe('subject',[600,600],{boss:1,final:1,gates:[],init:(g,e)=>{e.mem.p=1;e.mem.k=0},onHurt:async(g,e)=>{const p=e.hp>500?1:e.hp>300?2:3;if(p>e.mem.p){e.mem.p=p;e.mem.k=0;if((e.pw.str||0)>0)g.setPow(e,'str',0);await g.pow(e,'stun',1)}},onPlay:async(g,e,a)=>{if(e.mem.p===1&&MT.def(a.c).t==='S')await g.pow(e,'str',2)},ai:(g,e)=>{const k=e.mem.k++;return e.mem.p===1?['a','b'][k%2]:e.mem.p===2?'m':['l','p','g'][k%3]},moves:{a:A(20),b:A(14,1,{run:g=>g.pow(me(g),'vuln',1)}),m:A(10,(g,e)=>3+Math.max(0,(e.mem.k||1)-1)),l:A(10,3),p:A(45),g:X(async(g,e)=>{await junk(g,3);await g.pow(e,'str',2)})}});
for(const k in E)M.ENEMIES[k]=E[k];const MT=M;
M.ENC={1:{easyN:3,easy:[['nibbit'],['slug','slug']],hard:[['nibbitF','nibbitB'],['mawler'],['slug','slug','slug'],['vine']],elite:[['byrd'],['effigy']],boss:[['vantom'],['beast']]},
2:{easyN:2,easy:[['toad'],['chompA','chompB']],hard:[['toad'],['chompA','chompB'],['hunter']],elite:[['prism']],boss:[['insat']]},
3:{easyN:2,easy:[['frog'],['owl']],hard:[['frog'],['owl'],['slime']],elite:[['mecha']],boss:[['subject']]}};
globalThis.NOSTUDY=1}

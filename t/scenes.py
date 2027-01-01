# scenes.py: what movie.py films. get(name,size) -> start script, ready test, [(ms, action, ...)], length in ms
import json
def fight(act,foes,deck,kind='enemy',extra='',seed='seedA',hp=None):
    return "window.MT={SHOT:1,VEXT:'.webm',testHook(){MT.box.meta.taught=1;MT.box.set.voice=0;MT.apply();MT.S.setStart(46,8,4);const run=MT.run=MT.newRun('%s');run.act=%d;run.map=MT.makeMap(run);run.floor=3;run.gold=143;%srun.deck=%s.map(i=>MT.mkCard(i));%sMT.S.seal(run);MT.hud(1);MT.langUp(1);window.B=new MT.Battle(run,%s,'%s');B.start()}}"%(seed,act,'run.hp=%d;'%hp if hp else '',json.dumps(deck),extra,json.dumps(foes),kind)
T1="window.B&&B.g&&B.g.ready&&B.g.turn===1"
D=['slash','slash','guard','slash','guard','grind','slash','guard','slash','guard']
def get(n,size):
    q=n.split(':');k=q[0]
    if k=='turn': # a whole turn like in the recording: two attacks, one block, end of turn, the enemies act, new cards
        act,foes=int(q[1]),q[2].split('+');kind=q[3] if len(q)>3 else 'enemy'
        A=[(300,'over','slash'),(700,'grab'),(760,'aim'),(1000,'drop'),(1900,'over','slash'),(2200,'grab'),(2260,'aim'),(2500,'drop'),(3500,'over','guard'),(3800,'grab'),(3860,'up'),(4050,'drop'),(5100,'end')]
        return fight(act,foes,D,kind),T1,A,float(q[4]) if len(q)>4 else 13500
    if k=='start':
        act,foes=int(q[1]),q[2].split('+');kind=q[3] if len(q)>3 else 'enemy'
        i=fight(act,foes,D,kind).replace('B.start()','window.GO1=1');return i,"window.GO1&&MT.stage&&MT.stage.gl",[(100,'js','()=>{B.start()}')],float(q[4]) if len(q)>4 else 6000
    if k=='rel': # rel:<act>:<foes>:<relic+relic>:<ms> the start of a fight with relics that work
        act,foes=int(q[1]),q[2].split('+');i=fight(act,foes,D,'enemy',extra='for(const r of %s)MT.gainRelic(run,r,1);'%json.dumps(q[3].split('+'))).replace('B.start()','window.GO1=1');return i,"window.GO1&&MT.stage&&MT.stage.gl",[(100,'js','()=>{B.start()}')],float(q[4]) if len(q)>4 else 6000
    if k=='pot': # pot:<act>:<foes>:<good>:<ms>[:relic+relic] an everyday good is used on the first turn
        act,foes=int(q[1]),q[2].split('+');rl=q[5].split('+') if len(q)>5 and q[5] else []
        i=fight(act,foes,['slash','slash','guard','smear','guard','stab','slash','ambush','slash','guard'],'enemy',extra='for(const r of %s)MT.gainRelic(run,r,1);'%json.dumps(rl));return i,T1,[(250,'js','()=>{MARK("use");B.g.run.potions[0]="%s";MT.hud(1);B.g.usePotion(0,MT.POTIONS[B.g.run.potions[0]].tg?B.g.alive()[0]:undefined)}'%q[3])],float(q[4]) if len(q)>4 else 4000
    if k=='lost': # the hero falls
        act,foes=int(q[1]),q[2].split('+');kind=q[3] if len(q)>3 else 'enemy'
        return fight(act,foes,['guard']*5,kind,hp=2).replace('B.start()','B.start().then(()=>{window.OVER=1})'),T1,[(60,'js','()=>{for(const e of B.g.E){const k=Object.keys(e.def.moves).find(k=>e.def.moves[k].d);e.move=k;e.int={...e.def.moves[k],id:k}}B.sync()}'),(500,'end')],float(q[4]) if len(q)>4 else 12000
    if k=='won': # the last enemy falls
        act,foes=int(q[1]),q[2].split('+');kind=q[3] if len(q)>3 else 'enemy'
        return fight(act,foes,['slash']*5,kind),T1,[(100,'js','()=>{for(const e of B.g.E){e.hp=3;e.gi=9}B.sync()}'),(700,'over','slash'),(1000,'grab'),(1060,'aim'),(1300,'drop')],float(q[4]) if len(q)>4 else 9000
    if k=='foe': # every different move of one enemy, then a blow on it, then its end
        act,foe=int(q[1]),q[2];kind='boss' if foe in('jangsanbeom','imugi','jeongisu','gumiho','mukwang') else 'elite' if foe in('dog','wrestler','exec','yeongno','bulgasari','gangcheori') else 'enemy'
        only=json.dumps(q[3].split('+')) if len(q)>3 else 'null'
        js='''()=>{(async()=>{const w=ms=>new Promise(r=>setTimeout(r,ms));const g=B.g,e=g.E[0],v=B.vs.get(e),O=%s;g.phase='foe';const seen=new Set();
         for(const id in e.def.moves){const M=e.def.moves[id],mv=MT.mvOf(e,{...M,id}),key=mv+'';if(O?!O.includes(id):seen.has(key))continue;seen.add(key);v.acted=0;e.move=id;e.int={...M,id};B.run.hp=70;const H=(typeof M.h==='function'?M.h(g,e):M.h)||1;MARK('MOVE '+id+' '+mv+(M.d!=null?' x'+H:''));if(mv==='run')continue;await B.on_enemyAct({e,m:e.int});if(M.d!=null)for(let i=0;i<H;i++)await B.on_hitMe({e,n:9,b:0,o:{i,h:H}});await w(750)}
         if(!O||O.includes('hit')){MARK('HIT');const c=MT.mkCard('slash');B.cur={c,t:e,acted:0,n:0};e.hp=Math.max(9,e.hp-9);await B.on_hit({t:e,n:9,b:0,o:{atk:1,c,i:0,h:1}});B.back();await w(800)}
         if(!O||O.includes('die')){MARK('DIE');await B.on_die({t:e});await w(1500)}window.DONE=VC.t})()}'''%only
        return fight(act,[foe],['guard']*5,kind),T1,[(100,'js',js)],16000
    if k=='idle':
        act,foes=int(q[1]),q[2].split('+');kind=q[3] if len(q)>3 else 'enemy';return fight(act,foes,['guard']*5,kind),T1,[],float(q[4]) if len(q)>4 else 4000
    if k=='room': # room:<name>[:act] [then @ms=script@ms=script...] : a screen from the very first moment
        body,*more=n.split('@');q=body.split(':');src=open('/home/claude/g/t/rooms.py').read();ns={};exec(src[:src.index("size=sys.argv[1]")].replace('import json,sys,subprocess',''),ns);code,steps=("run.at={s:'event',id:'%s'};MT.flow()"%q[1][3:],[]) if q[1].startswith('ev-') else ns['R'][q[1]];act=int(q[2]) if len(q)>2 and q[2] else 1;L=float(q[3]) if len(q)>3 else 4000
        init=ns['H']%('0,0,0','seedR',act,'window.GO=()=>{'+code+'}');A=[(100,'js','()=>{MARK("open");GO()}')]
        for m in more:t,js=m.split('=',1);A.append((float(t),'js','()=>{MARK("act");'+js+'}'))
        return init,"window.GO&&MT.stage&&document.querySelector('#top .face')",A,L
    if k=='do': # do:<act>:<ms>@100=script@... : a run that stands on the map, then whatever the scripts say (run is MT.run)
        body,*more=n.split('@');q=body.split(':');i,r,A,L=get('go:rest:enemy:::'+q[1]+':'+q[2],size);A=[]
        for m in more:t,js=m.split('=',1);A.append((float(t),'js','()=>{const run=MT.run,$=s=>document.querySelector(s);MARK("do");'+js+'}'))
        return i,r,A,L
    if k=='go': # go:<first place>:<next place>:<ways of the next place, a>b>:<map way>:<act>:<ms>  the real order of things: a room, the map, the next place
        first,nxt,way,mw,act,L=(q[1:]+['']*9)[:6];act=int(act or 1);T={'elite':'elite','boss':'boss'}.get(nxt,nxt)
        code='''window.MT={SHOT:1,VEXT:'.webm',testHook(){MT.box.meta.taught=1;MT.box.set.voice=0;MT.apply();MT.S.setStart(46,8,4);const run=MT.run=MT.newRun('seedG');run.act=%d;run.map=MT.makeMap(run);run.floor=3;run.gold=143;MT.S.seal(run);MT.hud(1);MT.langUp(1);
         const m=run.map;m.seen=1;const n0=m.rows[3].find(Boolean);m.at={x:n0.x,y:3,to:n0.to,t:n0.t};let p=n0;m.path=[[p.x,3]];for(let y=2;y>=0;y--){const q=m.rows[y].find(z=>z&&z.to.includes(p.x));m.path.unshift([q.x,y]);p=q}for(const x of n0.to)m.rows[4][x].t='%s';if('%s'==='boss'){const l=m.rows[12].find(Boolean);m.at={x:l.x,y:12,to:l.to,t:l.t}};
         const W='%s',P=MT.wipe;MT.wipe=(f,to,o)=>P(f,to,W&&to===('%s'==='enemy'?'enemy':'%s')?{...(o||{}),way:W.split('>')}:o);run.at={s:'%s'};if('%s'==='chest')run.at={s:'chest',rel:[MT.rollRelic(run)],gold:44};if('%s'==='shop')run.at.d=MT.makeShop(run);if('%s'==='event')run.at.id='tiger';
         window.PRE=async()=>{for(const k of ['gate','cloth','mist','tear','wave','tags','birds','climb'])await 0;await MT.wipeReady();window.READY=1};PRE()}}'''%(act,T if T!='boss' else 'enemy',nxt,way,nxt,nxt,first,first,first,first)
        A=[(60,'js','()=>{MT.flow()}'),(3600,'js',"()=>{MARK('leave');const b=[...document.querySelectorAll('#room .btn')].pop();b.click()}"),(5900,'js',"()=>{MARK('pick');const n=document.querySelector('.nd.nx,.bossn.nx');n.scrollIntoView({block:'center'});n.click()}")]
        if mw:code=code.replace("window.PRE=","MT.MAPWAY='%s';window.PRE="%mw)
        return code,'window.READY',A,float(L or 11000)
    raise SystemExit('no scene '+n)
async def prep(pg,n,size):
    if n.startswith('room'):
        await pg.wait_for_timeout(900);return
    await pg.evaluate("()=>{window.B&&B.closeIns&&B.closeIns();window.B&&B.g&&(B.g.sLeft=0,B.g.wLeft=0)}")
    await pg.evaluate("async()=>{const w=ms=>new Promise(r=>setTimeout(r,ms));if(window.B&&B.vs&&B.hero){for(let i=0;i<60;i++){let ok=1;for(const v of B.vs.values()){v.unit.prep('atk','atk2','cast','die');for(const k of ['atk','atk2','cast','die'])if(v.unit.cid(k)&&!v.unit.can(k))ok=0}B.hero.prep('atk','atk2','atk3','stab','spin','throw','ink','guard','focus');for(const k of ['atk','atk2','atk3','guard'])if(B.hero.cid(k)&&!B.hero.can(k))ok=0;if(ok)break;await w(250)}}}")
    await pg.wait_for_timeout(600)
FIND="(id)=>{const c=B.g.hand.find(c=>c.id===id&&B.g.can(c)==='ok'&&B.cv.has(c));if(!c)return null;const r=B.cv.get(c).slot.getBoundingClientRect();return [r.left+r.width/2,Math.min(innerHeight-8,r.top+r.height*.4)]}"
async def act(pg,a,pos):
    k=a[0]
    async def mv(x,y,s=1):
        pos[0],pos[1]=x,y;await pg.mouse.move(x,y,steps=s)
    if k=='over':
        r=await pg.evaluate(FIND,a[1])
        if r:await mv(*r)
        await pg.evaluate("(n)=>MARK('over',n)",a[1])
    elif k=='grab':await pg.mouse.down();await pg.evaluate("()=>MARK('grab')")
    elif k=='aim':
        r=await pg.evaluate("()=>{const e=B.g.alive()[0],v=B.vs.get(e);return [v.cx,v.y-v.hh*.5]}");x,y=pos;await mv((x+r[0])/2,(y+r[1])/2);await mv(*r)
    elif k=='up':x,y=pos;v=pg.viewport_size;await mv(x,y-60);await mv(v['width']*.45,v['height']*.42)
    elif k=='drop':await pg.mouse.up();await pg.evaluate("()=>MARK('drop')")
    elif k=='end':
        r=await pg.evaluate("()=>{const r=document.querySelector('.end').getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]}");await mv(*r);await pg.mouse.down();await pg.mouse.up();await pg.evaluate("()=>MARK('end turn')")
    elif k=='js':await pg.evaluate(a[1])
    elif k=='move':await mv(a[1],a[2])
    elif k=='click':await mv(a[1],a[2]);await pg.mouse.down();await pg.mouse.up()

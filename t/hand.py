# hand.py size seconds seed act : a robot that plays with a real pointer (drag, tap, hover) and real keys, to catch what the fast robot cannot
import asyncio,sys,json,time,random
from playwright.async_api import async_playwright
SZ={'pc':(1600,900,1),'ipad':(1180,820,1),'phone':(390,844,1),'phonel':(844,390,1)}
STATE=r"""()=>{const vis=e=>{if(!e||!e.isConnected||e.disabled)return false;const r=e.getBoundingClientRect();return r.width>3&&r.height>3&&r.left<innerWidth&&r.top<innerHeight&&r.right>0&&r.bottom>0};const C=e=>{const r=e.getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]};const $$=(s,r)=>[...(r||document).querySelectorAll(s)].filter(vis);
 const o={at:MT.run&&MT.run.at&&MT.run.at.s,fl:MT.run&&MT.run.floor,act:MT.run&&MT.run.act,hp:MT.run&&MT.run.hp,err:MT.lastErr||null};
 const a=document.querySelector('#ask').lastElementChild;if(a){o.k='ask';o.b=$$('.op:not([disabled]),.tile:not(.used),[data-nx],.btn',a).map(C);return o}
 const co=document.querySelector('.coach .btn');if(vis(co)){o.k='coach';o.b=[C(co)];return o}
 const m=document.querySelector('#modal').lastElementChild;if(m){o.k='modal';o.big=$$('.btn.big',m).map(C);o.b=$$('.btn,.pickc:not(.off),.ib',m).map(C);if(m.classList.contains('shw'))o.b=[[innerWidth/2,innerHeight/2]];return o}
 const B=MT.bt;if(B&&B.g){const g=B.g;o.k='fight';o.over=g.over;o.me=g.phase==='me'&&g.ready&&!g.busy&&!B.pick;o.pick=B.pick?{ok:!B.pick.ok.disabled&&vis(B.pick.ok)?C(B.pick.ok):null,h:g.hand.filter(c=>B.cv.has(c)&&!B.pick.sel.includes(c)).map(c=>C(B.cv.get(c).slot))}:null;
  o.cards=o.me?g.hand.filter(c=>B.cv.has(c)).map(c=>{const r=B.cv.get(c).slot.getBoundingClientRect();return {p:[r.left+r.width*.4,Math.min(innerHeight-12,r.top+r.height*.45)],ok:g.can(c)==='ok',t:g.needsTarget(c)?1:0,id:c.id}}):[];
  o.foes=g.alive().map(e=>{const v=B.vs.get(e);return v?[v.cx,v.y-v.hh*.5]:null}).filter(Boolean);o.ins=$$('#ins .op:not([disabled]),#ins [data-nx]').map(C);o.end=vis(document.querySelector('.end'))?C(document.querySelector('.end')):null;
  o.hov=$$('.rl,.pw,.intent,.pile,.pot,#top .st,.end,.nm').map(C);return o}
 const r=document.querySelector('#room');o.k='room';o.b=$$('.nd.nx,.bossn.nx,.chestb,.stp,.nxt,.li:not([disabled]),.ware:not(.sold),.shc .pickc:not(.sold),.btn.big,.mi',r).map(C);o.hov=$$('.nd,.ware,.rl,.pot',document).map(C);return o}"""
async def main(size,secs,seed,act):
    w,h,d=SZ[size];rnd=random.Random(seed);touch=size!='pc'
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader','--autoplay-policy=no-user-gesture-required'])
        c=await b.new_context(viewport={'width':w,'height':h},device_scale_factor=d,has_touch=touch);pg=await c.new_page();errs=[]
        pg.on('console',lambda m:(errs.append(m.type+': '+m.text) if m.type=='error' else None));pg.on('pageerror',lambda e:errs.append('PAGE '+str(e)+' '+str(getattr(e,'stack',''))[:420]));pg.on('response',lambda r:errs.append(str(r.status)+' '+r.url[-60:]) if r.status>=400 else None)
        await pg.add_init_script("window.MT={VEXT:'.webm',testHook(){MT.box.set.spd=4;MT.box.set.low=1;MT.apply();MT.S.setStart(46,12,8);MT.box.meta.pts=9999;MT.box.meta.taught=1;MT.langUp(1);const o=MT.newRun;MT.newRun=(a,b)=>{const r=o(a,b);r.act=%d;return r};MT.start({seed:'%s'})}}"%(act,seed))
        await pg.goto('http://127.0.0.1:8123/',wait_until='load');await pg.wait_for_timeout(2500)
        await pg.evaluate("()=>{const d=MT.stage.draw;setInterval(()=>{if(MT.run&&MT.run.hp<25&&!(MT.bt&&MT.bt.g&&MT.bt.g.over)){MT.run.hp=MT.run.maxHp}},150)}")
        cdp=await c.new_cdp_session(pg) if touch else None
        async def tap(q):
            if touch:await pg.touchscreen.tap(q[0],q[1])
            else:
                await pg.mouse.move(q[0],q[1],steps=2);await pg.mouse.click(q[0],q[1])
        async def drag(a,z):
            n=7;pts=[(a[0]+(z[0]-a[0])*i/n,a[1]+(z[1]-a[1])*i/n) for i in range(n+1)]
            if touch:
                T=lambda t,q:cdp.send('Input.dispatchTouchEvent',{'type':t,'touchPoints':[{'x':q[0],'y':q[1]}] if q else []})
                await T('touchStart',pts[0])
                for q in pts[1:]:await T('touchMove',q);await pg.wait_for_timeout(16)
                await T('touchEnd',None)
            else:
                await pg.mouse.move(*pts[0],steps=3);await pg.mouse.down()
                for q in pts[1:]:await pg.mouse.move(*q);await pg.wait_for_timeout(12)
                await pg.mouse.up()
        t0=time.time();did={};last='';lt=time.time();stuck=0
        def cnt(k):did[k]=did.get(k,0)+1
        while time.time()-t0<secs:
            await pg.wait_for_timeout(140)
            try:s=await pg.evaluate(STATE)
            except Exception as e:print('STATE',str(e)[:200]);break
            if s['err'] or errs:break
            sig=json.dumps([s.get('at'),s.get('fl'),s['k'],len(s.get('cards') or []),s.get('hp'),len(s.get('b') or [])])
            if sig!=last:last=sig;lt=time.time()
            elif time.time()-lt>45:stuck=1;break
            if s.get('hov') and rnd.random()<.18 and not touch:q=rnd.choice(s['hov']);await pg.mouse.move(q[0],q[1],steps=3);await pg.wait_for_timeout(120);cnt('hover');continue
            if rnd.random()<.02 and s['k'] in('fight','room') and not touch:
                k=rnd.choice(['m','d','Escape']);await pg.keyboard.press(k);cnt('key '+k);await pg.wait_for_timeout(300);await pg.keyboard.press('Escape');continue
            if s['k']=='fight':
                if s['over']:continue
                if s['pick']:
                    if s['pick']['ok'] and (rnd.random()<.4 or not s['pick']['h']):await tap(s['pick']['ok']);cnt('pick ok')
                    elif s['pick']['h']:await tap(rnd.choice(s['pick']['h']));cnt('pick card')
                    continue
                if s['ins'] and rnd.random()<.8:await tap(rnd.choice(s['ins']));cnt('sentence');continue
                if not s['me']:continue
                ok=[x for x in s['cards'] if x['ok']]
                if ok and rnd.random()<.95:
                    x=rnd.choice(ok);z=rnd.choice(s['foes']) if x['t'] and s['foes'] else [w*.5,h*.35]
                    m=rnd.random()
                    if m<.6:await drag(x['p'],z);cnt('drag '+('at foe' if x['t'] else 'up'))
                    elif m<.8 or touch:await tap(x['p']);await pg.wait_for_timeout(160);await tap(z if x['t'] else x['p']);cnt('tap '+('at foe' if x['t'] else 'self'))
                    else:
                        i=[y['p'] for y in s['cards']].index(x['p']);await pg.keyboard.press('1234567890'[i]);await pg.wait_for_timeout(120);await pg.keyboard.press('1234567890'[i]);cnt('key card')
                    continue
                if s['end']:await tap(s['end']);cnt('end turn')
                continue
            if s.get('big') and rnd.random()<.5:await tap(rnd.choice(s['big']));cnt(s['k']+' big');continue
            if s.get('b'):await tap(rnd.choice(s['b']));cnt(s['k'])
        s=await pg.evaluate(STATE);print(size,seed,'at',s.get('at'),'act',s.get('act'),'floor',s.get('fl'),'STUCK' if stuck else '',json.dumps(did,ensure_ascii=False));print('errors',list(dict.fromkeys(errs))[:6],s['err'])
        if stuck or errs:await pg.screenshot(path=f'/home/claude/g/t/hand_{size}_{seed}.png')
        await b.close()
a=sys.argv;asyncio.run(main(a[1],float(a[2]),a[3],int(a[4]) if len(a)>4 else 1))

# scan.py sizes(comma) langs(comma) room[:act]... : opens every screen, takes its picture and lists what is wrong
import asyncio,sys,json,os,re
from playwright.async_api import async_playwright
src=open('/home/claude/g/t/rooms.py').read();ns={};exec(src[:src.index("size=sys.argv[1]")].replace('import json,sys,subprocess',''),ns);R,H=ns['R'],ns['H']
SZ={'pc':(1280,720,1),'hd':(1600,900,1),'fhd':(1920,1080,1),'ipad':(1180,820,1),'ipadp':(820,1180,1),'phone':(390,844,2),'phones':(360,640,2),'phonel':(844,390,2),'wide':(2560,1080,1)}
sizes=sys.argv[1].split(',');langs=sys.argv[2].split(',');names=sys.argv[3:] or list(R);O='/home/claude/mov/scan/';os.makedirs(O,exist_ok=True)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader','--autoplay-policy=no-user-gesture-required']);sem=asyncio.Semaphore(2);tot={}
        async def one(size,lang,n):
            async with sem:
                act=1;nm=n
                if ':' in n:n,act=n.split(':');act=int(act)
                code,steps=R[n];w,h,d=SZ[size];c=await b.new_context(viewport={'width':w,'height':h},device_scale_factor=d,has_touch=size.startswith(('phone','ipad')));pg=await c.new_page();errs=[]
                pg.on('pageerror',lambda e:errs.append('PAGE '+str(e)[:200]));pg.on('response',lambda r:errs.append(f'{r.status} {r.url.split("8123/")[-1]}') if r.status>=400 else None);pg.on('console',lambda m:errs.append(m.text[:200]) if m.type=='error' and '404' not in m.text else None)
                init=H%('0,0,0','seedR',act,code);init=init.replace("MT.langUp(1)",f"MT.langUp(1)")
                await pg.add_init_script(init);await pg.add_init_script(path='/home/claude/g/t/scan.js')
                try:
                    await pg.goto('http://127.0.0.1:8123/',wait_until='load');await pg.wait_for_function("window.MT&&MT.stage&&(document.querySelector('#top .face')||document.querySelector('.tt'))",timeout=40000)
                    if lang!='b':await pg.evaluate(f"MT.box.set.lang='{lang}';MT.apply();MT.langUp&&MT.langUp(1)")
                    for s in steps:
                        if s[0]=='wait':await pg.wait_for_timeout(s[1])
                        elif s[0]=='js':await pg.evaluate(s[1])
                        elif s[0]=='until':
                            try:await pg.wait_for_function(s[1],timeout=s[2])
                            except Exception:errs.append('until timed out')
                        elif s[0]=='move':await pg.mouse.move(s[1],s[2],steps=s[3] if len(s)>3 else 1)
                        elif s[0]=='down':await pg.mouse.down()
                        elif s[0]=='up':await pg.mouse.up()
                        elif s[0]=='shot':pass
                    try:await pg.wait_for_function('!MT.wiping',timeout=15000);await pg.wait_for_timeout(300)
                    except Exception:errs.append('scene change never ended')
                    r=await pg.evaluate('SCAN()');f=f"{O}{size}_{lang}_{nm.replace(':','')}.jpg";await pg.screenshot(path=f,type='jpeg',quality=84)
                except Exception as e:r=[['CRASH','',str(e)[:300]]]
                await c.close();L=[f'   {k:8s} {a[:44]:44s} {x}' for k,a,x in r]+['   LOG '+e for e in dict.fromkeys(errs)]
                print(f'== {size} {lang} {nm}: {"clean" if not L else ""}');print('\n'.join(L[:26])) if L else None;sys.stdout.flush()
        await asyncio.gather(*[one(s,l,n) for s in sizes for l in langs for n in names]);await b.close()
asyncio.run(main())

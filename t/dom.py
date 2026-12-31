import asyncio,sys,json,re
from playwright.async_api import async_playwright
from PIL import Image,ImageDraw
import io
# dom.py size out.jpg room n gap slow action [x0,y0,x1,y1] : films something on a page, slowed down
size,out,room,n,gap,slow,action=sys.argv[1:8];n=int(n);gap=int(gap);slow=float(slow);crop=[int(v) for v in sys.argv[8].split(',')] if len(sys.argv)>8 else None
src=open('/home/claude/g/t/rooms.py').read();ns={};exec(src[:src.index("size=sys.argv[1]")].replace('import json,sys,subprocess',''),ns)
act=1
if ':' in room:room,act=room.split(':');act=int(act)
if room=='fight':
    init="window.MT={SHOT:1,VEXT:'.webm',testHook(){MT.box.meta.taught=1;MT.S.setStart(46,8,4);const run=MT.run=MT.newRun('seedB');run.act=%d;run.map=MT.makeMap(run);run.floor=7;run.gold=143;run.hp=49;run.deck=['slash','guard','smear','grind','ambush','carve','burst'].filter(i=>MT.CARDS[i]).map(i=>MT.mkCard(i));MT.S.seal(run);MT.hud(1);MT.langUp(1);window.B=new MT.Battle(run,['egg'],'enemy');B.start()}}"%act;ready="window.B&&B.g&&B.g.ready&&B.g.turn===1"
else:
    code,steps=ns['R'][room];init=ns['H']%('0,0,0','seedR',act,code);ready="window.MT&&MT.stage&&document.querySelector('#top .face')"
from sh import SZ
async def main():
    w,h,d=SZ[size]
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader'])
        c=await b.new_context(viewport={'width':w,'height':h},device_scale_factor=1,has_touch=size.startswith('phone'));pg=await c.new_page();errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.add_init_script(init);await pg.goto('http://127.0.0.1:8123/',wait_until='load');await pg.wait_for_function(ready,timeout=40000);await pg.wait_for_timeout(2600)
        await pg.evaluate("window.MT.spd=%f;MT.stage.scale=%f"%(slow,slow));await pg.evaluate(action);F=[]
        for i in range(n):
            t=await pg.evaluate("performance.now()");s=await pg.screenshot(type='jpeg',quality=80);im=Image.open(io.BytesIO(s)).convert('RGB');im=im.crop(crop) if crop else im;F.append((t,im));await pg.wait_for_timeout(gap)
        t0=F[0][0];W=460;H=round(F[0][1].height*W/F[0][1].width);C=4 if size!='phone' else 8
        if size=='phone':W=230;H=round(F[0][1].height*W/F[0][1].width)
        R=-(-n//C);S=Image.new('RGB',(C*W,R*H));D=ImageDraw.Draw(S)
        for i,(t,im) in enumerate(F):S.paste(im.resize((W,H),Image.LANCZOS),((i%C)*W,(i//C)*H));D.text(((i%C)*W+4,(i//C)*H+3),f'{(t-t0)*slow:.0f}',fill=(255,255,80))
        S.save(out,quality=86);print('errors:',errs[:4],await pg.evaluate('MT.lastErr||null'));await b.close()
if __name__=='__main__':asyncio.run(main())

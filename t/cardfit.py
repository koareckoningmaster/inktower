# cardfit.py: every card, plain and upgraded, in every language and every place: does its text fit between the plate and the frame? And how big is it?
import asyncio,sys,json
from playwright.async_api import async_playwright
SZ={'fhd':(1920,1080),'pc':(1280,720),'phone':(390,844),'phonel':(844,390),'ipad':(1180,820)}
JS="""(place)=>{const app=document.getElementById('app');let h=document.getElementById('cf');if(h)h.remove();h=document.createElement('div');h.id='cf';h.style.cssText='position:absolute;inset:0;z-index:99;overflow:auto;background:#222';app.append(h);const w=document.createElement('div');w.className=place==='grid'?'gridw':place==='shop'?'shop':place==='hand'?'':'over pick3';if(place==='hand')w.id='hand';w.style.position='static';const r=document.createElement('div');r.className=place==='shop'?'shc r1':'rowc';w.append(r);h.append(w);const out=[];
 for(const lang of ['a','b','c']){MT.box.set.lang=lang==='b'?'b':lang;const L=MT.lang;MT.lang=()=>lang;document.getElementById('app').classList.remove('la','lb','lc');document.getElementById('app').classList.add('l'+lang);
 for(const id in MT.CARDS)for(const up of [0,1])for(const big of place==='hand'?[0,1]:[1]){const c=MT.mkCard(id);c.up=up;c.w=MT.S.ordB[25];const k=MT.card(c,{small:!big});if(place==='pick')k.classList.add('xl1');let host=r;if(place==='hand'){const s=document.createElement('div');s.className='slot';s.append(k);r.append(s);host=s;if(big)k.classList.add('bigc')}else r.append(k);const t=k.querySelector('.tx');const q=t.getBoundingClientRect();let a=1e9,b=-1e9,mn=99;for(const x of t.children){if(getComputedStyle(x).display==='none')continue;const y=x.getBoundingClientRect();a=Math.min(a,y.top);b=Math.max(b,y.bottom);mn=Math.min(mn,parseFloat(getComputedStyle(x).fontSize))}const over=Math.round((b-a)-q.height);const nm=k.querySelector('.nm'),g=document.createRange();g.selectNodeContents(nm);const nw=g.getBoundingClientRect().width-nm.getBoundingClientRect().width;out.push([lang,id,up,big,over,+mn.toFixed(1),+parseFloat(getComputedStyle(t.querySelector('p')).fontSize).toFixed(1),Math.round(nw),+parseFloat(getComputedStyle(nm).fontSize).toFixed(1),+(b-a>0?(b-a)/q.height:0).toFixed(2)]);(place==='hand'?host:k).remove()}MT.lang=L}
 return out}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader'])
        for sz in (sys.argv[1].split(',') if len(sys.argv)>1 else SZ):
            w,h=SZ[sz];pg=await (await b.new_context(viewport={'width':w,'height':h},has_touch=sz.startswith(('phone','ipad')))).new_page();await pg.add_init_script("window.MT={SHOT:1,testHook(){MT.S.setStart(0,0,0);const run=MT.run=MT.newRun('a');run.act=1;run.map=MT.makeMap(run);MT.hud(1);MT.langUp(1);window.RDY=1}}");await pg.goto('http://127.0.0.1:8123/');await pg.wait_for_function('window.RDY',timeout=60000)
            for place in ('grid','shop','pick','hand'):
                R=await pg.evaluate(JS,place)
                for lang in 'abc':
                    for big in (0,1):
                        L=[r for r in R if r[0]==lang and r[3]==big]
                        if not L:continue
                        bad=[r for r in L if r[4]>1];nb=[r for r in L if r[7]>1]
                        print(f'{sz:6s} {place:5s} {lang} {"big" if big else "small"}: main {min(r[6] for r in L)}-{max(r[6] for r in L)} px, smallest {min(r[5] for r in L)} px, too tall {len(bad)} {[(r[1]+("+" if r[2] else ""),r[4]) for r in sorted(bad,key=lambda r:-r[4])[:4]]} fullest {max(r[9] for r in L)}; name too wide {len(nb)} {[(r[1],r[7]) for r in nb[:3]]}, smallest name {min(r[8] for r in L)}')
        await b.close()
asyncio.run(main())

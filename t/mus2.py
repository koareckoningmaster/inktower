# mus2.py: the order of the songs over many climbs, the choice of takes, and whether the beat the game thinks of is the real one
import asyncio,json,random
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader','--autoplay-policy=no-user-gesture-required']);pg=await (await b.new_context(viewport={'width':900,'height':560})).new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('http://127.0.0.1:8123/');await pg.wait_for_function('window.MT&&MT.SONGS&&MT.A&&MT.A.tune',timeout=60000);await pg.wait_for_timeout(1500);await pg.mouse.click(10,10);await pg.wait_for_timeout(800)
        r=await pg.evaluate("""()=>{const out=[],S=MT.SONGS,key=n=>S[n].alt||n;let bad=[];for(let c=0;c<30;c++){const row=[];for(const a of [1,2,3]){const o=MT.A.tune.lay(a);if(new Set(o).size!==o.length)bad.push('twice '+o);for(let i=1;i<o.length;i++)if(S[o[i]].th&&S[o[i-1]].th)bad.push('theme next to theme: '+o.slice(i-1,i+1));const T=new Set(o.map(key)),f=o.slice(0,T.size);if(new Set(f.map(key)).size<T.size-0)bad.push('two takes early '+a+' '+f);const n=3+Math.floor(Math.random()*5);o.slice(0,n).forEach(x=>MT.A.tune.heard(x));row.push(o.slice(0,n).join(' '))}out.push(row)}return{out:out.slice(0,6),bad:bad.slice(0,8),n:bad.length,he:MT.A.tune.heard()}}""")
        for x in r['out']:print(x)
        print('rules broken',r['n'],r['bad']);cnt={};
        # the beat
        F={k:json.load(open(f'/home/claude/g/music/fin/{k}.json')) for k in await pg.evaluate('()=>Object.keys(MT.SONGS)')};tot=[];w=[]
        for k,j in F.items():
            bt=j['bt'];ts=[random.uniform(5,j['r']['end']-6) for _ in range(40)]
            q=await pg.evaluate("""([k,ts])=>{const A=MT.A,o=A.lane.place;const e={currentTime:0,paused:false};A.lane.place={cur:{on:1,e},n:k,g:'x'};const r=ts.map(t=>{e.currentTime=t;const b=A.beat();return t+b.dt});A.lane.place=o;return r}""",[k,ts])
            d=[min(abs(x-y) for y in bt) for x in q];m=sum(d)/len(d);tot.append(m)
            if m>.06:w.append((k,round(m,3)))
        print('mean distance to the nearest beat',round(sum(tot)/len(tot),3),'s; worse than 0.06:',w)
        print('pools',await pg.evaluate('()=>MT.MUSIC'));print('errors',errs);await b.close()
asyncio.run(main())

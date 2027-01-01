# songs at 14 times the speed: does every song play to its end, and does the road go on where it stopped?
import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader','--autoplay-policy=no-user-gesture-required']);pg=await (await b.new_context(viewport={'width':900,'height':560})).new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.add_init_script("window.MT={testHook(){}}");await pg.goto("http://127.0.0.1:8123/");await pg.wait_for_function("MT.SONGS&&MT.A&&MT.A.tune",timeout=60000);await pg.wait_for_timeout(1500);await pg.mouse.click(10,10);await pg.wait_for_timeout(500)
        await pg.evaluate("""()=>{const A=MT.A;window.LOG=[];window.T0=performance.now();const o=A.onSong;A.onSong=(n,l)=>{const c=A.lane[l]&&A.lane[l].cur;LOG.push([Math.round((performance.now()-T0)/100)/10,l,n])};MT.run={act:1};window.RATE=14;setInterval(()=>A.pl.forEach(p=>{if(p.e.playbackRate!==RATE&&p.e.src.startsWith('blob'))p.e.playbackRate=RATE}),30);A.music('act1')}""")
        st="()=>MT.A.pl.map(p=>p.k[0]+(p.on?'+':'-')+(p.n||'')+' '+Math.round(p.e.currentTime)+'/'+Math.round(p.e.duration||0)+' g'+p.gn.gain.value.toFixed(2)+(p.e.paused?' paused':''))"
        for i in range(9):
            await pg.wait_for_timeout(6000);print(i,await pg.evaluate(st))
        print('LOG',await pg.evaluate("()=>LOG"))
        await pg.evaluate("()=>{window.RATE=1}");await pg.wait_for_timeout(300);a=await pg.evaluate(st);print('before the elite',a)
        await pg.evaluate("()=>MT.A.music('elite')");await pg.wait_for_timeout(4000);print('elite',await pg.evaluate(st))
        await pg.evaluate("()=>MT.A.music('act1')");await pg.wait_for_timeout(4500);print('back',await pg.evaluate(st))
        await pg.evaluate("()=>MT.A.music('shop')");await pg.wait_for_timeout(2500);await pg.evaluate("()=>MT.A.music('act1')");await pg.wait_for_timeout(4000);print('after the shop',await pg.evaluate(st))
        print('state',await pg.evaluate("()=>MT.A.roadState()"));print('errors',errs);await b.close()
asyncio.run(main())

# saving: play a bit, reload, continue, quit from settings, continue, save code round trip, two devices
import asyncio,json
from playwright.async_api import async_playwright
from auto import BOT
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader'])
        c=await b.new_context(viewport={'width':1280,'height':720});pg=await c.new_page();errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('console',lambda m:errs.append(m.text) if m.type=='error' and '404' not in m.text else None)
        U='http://127.0.0.1:8123/'
        await pg.add_init_script("window.MT=window.MT||{}")
        await pg.goto(U);await pg.wait_for_selector('.menu');await pg.wait_for_timeout(500)
        S="()=>MT.run?{act:MT.run.act,floor:MT.run.floor,at:MT.run.at.s,enc:MT.run.at.enc,hp:MT.run.hp,gold:MT.run.gold,deck:MT.run.deck.length,rel:MT.run.relics.map(r=>r.id),pot:MT.run.potions,w:Object.keys(MT.S.S.w).length,q:(MT.S.S.d[MT.S.today]||{}).q||0}:'title'"
        await pg.evaluate("()=>{MT.S.setStart(0,0,0);MT.box.meta.taught=1;MT.box.set.spd=9;MT.apply();MT.stage.draw=()=>{};MT.start({seed:'sv1'})}")
        await pg.evaluate(BOT)
        await pg.evaluate("()=>{BOT.iv=setInterval(()=>{try{if(!(MT.run&&MT.run.at&&MT.run.at.s==='fight'&&MT.run.floor>=4&&MT.bt&&MT.bt.g&&MT.bt.g.ready&&MT.bt.g.turn>=2))BOT.step();else window.STOP=1}catch(e){}},25)}")
        await pg.wait_for_function("window.STOP",timeout=60000)
        a=await pg.evaluate(S);print('in a fight  ',json.dumps(a,ensure_ascii=False))
        await pg.wait_for_timeout(600);await pg.reload();await pg.wait_for_selector('.menu');await pg.wait_for_timeout(500)
        t=await pg.locator('.menu').inner_text();print('title says  ',t.split('\n')[:2])
        await pg.locator('.mi').first.click();await pg.wait_for_function("window.MT.bt&&MT.bt.g&&MT.bt.g.ready",timeout=20000)
        d=await pg.evaluate(S);print('after reload',json.dumps(d,ensure_ascii=False));print('same:',{k:(a[k],d[k]) for k in a if a[k]!=d[k]} or 'yes')
        # quit from settings and continue
        await pg.keyboard.press('Escape');await pg.wait_for_timeout(500);await pg.evaluate("()=>[...document.querySelectorAll('.setp .btn')].find(x=>x.textContent.includes('제목으로')).click()");await pg.wait_for_timeout(1800)
        print('quit ->',await pg.evaluate(S),'| menu',(await pg.locator('.menu').inner_text()).split('\n')[0],'| saved',await pg.evaluate("()=>JSON.parse(localStorage.getItem('muktap.v1')).run.at.s"))
        await pg.locator('.mi').first.click();await pg.wait_for_function("window.MT.bt&&MT.bt.g&&MT.bt.g.ready",timeout=20000);e=await pg.evaluate(S);print('continue    ',{k:(d[k],e[k]) for k in d if d[k]!=e[k]} or 'same')
        # save code on a second device
        await pg.evaluate("()=>MT.quit()");await pg.wait_for_timeout(900)
        code=await pg.evaluate("()=>btoa(unescape(encodeURIComponent(JSON.stringify(MT.box))))");print('code length',len(code))
        c2=await b.new_context(viewport={'width':390,'height':844});p2=await c2.new_page();p2.on('pageerror',lambda e:errs.append('p2 '+str(e)));await p2.goto(U);await p2.wait_for_selector('.menu');await p2.wait_for_timeout(500)
        await p2.evaluate("()=>MT.openSettings()");await p2.evaluate("()=>[...document.querySelectorAll('.setp .btn')].find(x=>x.textContent.includes('저장 코드')).click()");await p2.wait_for_timeout(300)
        await p2.locator('textarea.cod').fill(code);await p2.evaluate("()=>[...document.querySelectorAll('.btn')].find(x=>x.textContent.includes('가져오기')).click()");await p2.wait_for_timeout(300);await p2.evaluate("()=>[...document.querySelectorAll('#modal .btn')].filter(x=>x.textContent.includes('Yes')).pop().click()");await p2.wait_for_timeout(2200)
        print('second device title:',(await p2.locator('.menu').inner_text()).split('\n')[:2]);await p2.locator('.mi').first.click();await p2.wait_for_function("window.MT.bt&&MT.bt.g&&MT.bt.g.ready",timeout=20000);f=await p2.evaluate(S);print('second device',{k:(e[k],f[k]) for k in e if e[k]!=f[k]} or 'same')
        print('errors',errs[:5],await pg.evaluate("()=>MT.lastErr||null"));await b.close()
asyncio.run(main())

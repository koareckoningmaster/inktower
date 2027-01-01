# cardk.py: finds for every card the largest text that fits it -> app/data/fit.json. Twelve numbers a card, in hundredths:
# together (en+ko, ko+en), alone (en, ko), the same four with an engraving, then in the hand (en, ko, en engraved, ko engraved)
import asyncio,json,statistics as st
from playwright.async_api import async_playwright
JS="""()=>{const app=document.getElementById('app');const h=document.createElement('div');h.className='gridk';h.style.cssText='position:absolute;inset:0;z-index:99;overflow:auto';const r=document.createElement('div');r.className='rowc';h.append(r);app.append(h);const hd=document.getElementById('hand');MT.FIT=null;const O={};
 const EN=Object.keys(MT.ENCHANT||{}).filter(k=>MT.S.byId[k]).sort((a,b)=>(MT.ENCHANT[b].x+MT.ENCHANT[b].xe).length-(MT.ENCHANT[a].x+MT.ENCHANT[a].xe).length)[3];
 const one=(id,up,ench,lang,solo,hand)=>{MT.lang=()=>lang;app.classList.remove('la','lb','lc');app.classList.add('l'+lang);const c=MT.mkCard(id);c.up=up;if(ench)c.en=EN;const k=MT.card(c,{small:!!solo});let host=k;if(hand){host=document.createElement('div');host.className='slot';host.append(k);hd.append(host)}else r.append(k);let mn=9;for(const px of [7.4,8.9,10.56,15.6]){k.style.fontSize=px+'px';const t=k.querySelector('.tx'),cs=getComputedStyle(t),H=t.getBoundingClientRect().height-parseFloat(cs.paddingTop);const fits=q=>{for(const v of ['--kb','--ks','--kh'])t.style.setProperty(v,q);let a=1e9,b=-1e9;for(const x of t.children){const y=x.getBoundingClientRect();a=Math.min(a,y.top);b=Math.max(b,y.bottom)}return b-a<=H*.97&&![...t.querySelectorAll("p,small")].some(x=>x.scrollWidth>x.clientWidth+1)};let q=solo?1.36:1.14;while(q>.7&&!fits(q))q-=.02;mn=Math.min(mn,q)}host.remove();return Math.round(mn*100)};
 for(const id in MT.CARDS)for(const up of [0,1]){const v=[];for(const e of [0,1])for(const s of [0,1])for(const l of ['a','b'])v.push(one(id,up,e,l,s,0));for(const e of [0,1])for(const l of ['a','b'])v.push(one(id,up,e,l,1,1));O[id+(up?'+':'')]=v}
 h.remove();return O}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader']);pg=await (await b.new_context(viewport={'width':1920,'height':1080})).new_page()
        await pg.add_init_script("window.MT={SHOT:1,testHook(){MT.S.setStart(0,0,0);const run=MT.run=MT.newRun('a');run.act=1;run.map=MT.makeMap(run);MT.hud(1);MT.langUp(1);window.RDY=1}}");await pg.goto('http://127.0.0.1:8123/');await pg.wait_for_function('window.RDY',timeout=60000);O=await pg.evaluate(JS);await b.close()
    json.dump(O,open('/home/claude/g/app/data/fit.json','w'),separators=(',',':'))
    for i,n in enumerate(['en+ko','ko+en','en','ko','en+ko engraved','ko+en engraved','en engraved','ko engraved','hand en','hand ko','hand en engr','hand ko engr']):V=[v[i] for v in O.values()];print(n.ljust(16),'min',min(V),'median',st.median(V),'max',max(V),'smallest:',sorted((v[i],k) for k,v in O.items())[:4])
asyncio.run(main())

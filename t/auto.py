# auto.py size seconds seed [act]: a robot plays the real screens by clicking, to catch errors and dead ends
import asyncio,sys,json,time
from playwright.async_api import async_playwright
SZ={'pc':(1600,900,1),'ipad':(1180,820,1),'ipadp':(820,1180,1),'phone':(390,844,1),'phonel':(844,390,1)}
BOT=r"""
window.BOT={log:[],n:0,last:'',t:Date.now(),shots:[]};
const vis=e=>{if(!e||!e.isConnected||e.disabled)return false;const r=e.getBoundingClientRect();return r.width>3&&r.height>3};
const pick=a=>a[Math.floor(Math.random()*a.length)];
const note=s=>{if(BOT.last!==s){BOT.last=s;BOT.t=Date.now();BOT.log.push(s);if(BOT.log.length>4000)BOT.log.shift()}};
BOT.step=()=>{BOT.n++;const $=(s,r)=>(r||document).querySelector(s),$$=(s,r)=>[...(r||document).querySelectorAll(s)].filter(vis);
 const a=$('#ask').lastElementChild;if(a){const x=a;const nx=$$('[data-nx]',x);const tile=$$('.tile:not(.used)',x);const op=$$('.op',x);if(op.length&&!op.some(o=>o.disabled)){note('ask op '+(x.textContent||'').slice(0,40));const g=op.find(o=>0);pick(op).click();return}if(tile.length&&!$('.why .v',x)){note('tile '+BOT.n);pick(tile).click();return}if(nx.length){note('ask next '+BOT.n);pick(nx).click();return}const b=$$('.btn',x);if(b.length){note('ask btn '+BOT.n);pick(b).click()}return}
 const c=$('.coach .btn');if(vis(c)){c.click();return}
 const m=$('#modal').lastElementChild;if(m){if(m.classList.contains('shw')){m.click();note('shw '+BOT.n);return}const big=$$('.btn.big',m);const cards=$$('.pickc:not(.off)',m);const sel=$$('.pickc.sel',m).length;if(big.length&&(sel||Math.random()<.4||!cards.length)){note('modal ok '+BOT.n);pick(big).click();return}if(cards.length&&Math.random()<.8){note('modal card '+BOT.n);pick(cards).click();return}const b=$$('.btn',m);if(b.length){note('modal btn '+BOT.n);pick(b).click()}return}
 const B=MT.bt;if(B&&B.g){const g=B.g;if(g.over)return;if(B.pick){const h=g.hand.filter(c=>B.cv.has(c)&&!B.pick.sel.includes(c));if(!B.pick.ok.disabled&&(B.pick.sel.length>=B.pick.n||!h.length||Math.random()<.3)){B.pick.ok.click();note('pick ok '+BOT.n);return}if(h.length){B.tapPick(B.cv.get(pick(h)));note('pick card '+BOT.n)}return}
  if(g.phase==='me'&&g.ready&&!g.busy){const s=$$('#ins .op');if(s.length&&!s.some(o=>o.disabled)&&g.sLeft>0){note('ins op T'+g.turn+' '+BOT.n);const o=s;pick(o).click();return}const nx=$$('#ins [data-nx]');if(nx.length&&Math.random()<.7){note('ins next '+BOT.n);nx[0].click();return}
   const pi=MT.run.potions.findIndex(x=>x);if(pi>=0&&Math.random()<.1&&g.alive().length===1){note('potion '+MT.run.potions[pi]);B.potion(pi,$$('#pots .pot')[pi]);return}
   const l=g.hand.filter(c=>g.can(c)==='ok'&&B.cv.has(c));if(l.length&&Math.random()<.97){const c=l.sort((x,y)=>(MT.def(y).d||0)*Math.random()-(MT.def(x).d||0)*Math.random())[0];note(MT.run.act+'/'+MT.run.floor+' '+B.enc.join('+')+' T'+g.turn+' play '+c.id+(c.en?'*'+c.en:'')+' '+BOT.n);B.go(B.cv.get(c),g.needsTarget(c)?pick(g.alive()):null);return}
   note('end T'+g.turn+' '+BOT.n);B.end()}return}
 const r=$('#room');const nd=$$('.nd.nx,.bossn.nx',r);if(nd.length){note('map '+MT.run.act+'/'+MT.run.floor);pick(nd).click();return}
 const ch=$$('.chestb,.stp,.nxt',r);if(ch.length){note('room '+ch[0].className+BOT.n);ch[0].click();return}
 const li=$$('.li',r);const w=$$('.ware:not(.sold),.shc .pickc:not(.sold)',r);const bg=$$('.btn.big',r);
 if(MT.run&&MT.run.at&&MT.run.at.s==='shop'){const q=Math.random();if(q<.25&&w.length){note('shop buy '+BOT.n);pick(w).click();return}if(q<.4&&li.length){note('shop li '+BOT.n);pick(li).click();return}if(q<.55&&bg.length){note('shop leave '+BOT.n);bg[0].click()}return}
 if(li.length&&Math.random()<.85){note((MT.run&&MT.run.at?MT.run.at.s:'?')+' li '+BOT.n);pick(li).click();return}
 if(bg.length){note((MT.run&&MT.run.at?MT.run.at.s:'?')+' big '+BOT.n);pick(bg).click();return}
 const mi=$$('.mi',r);if(mi.length){note('title '+BOT.n);mi[0].click()}};
"""
async def main(size,secs,seed,act,lang):
    w,h,d=SZ[size]
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader','--autoplay-policy=no-user-gesture-required'])
        c=await b.new_context(viewport={'width':w,'height':h},device_scale_factor=d,has_touch=size!='pc');pg=await c.new_page();errs=[]
        pg.on('console',lambda m:(errs.append(m.type+': '+m.text) if m.type=='error' else None));pg.on('pageerror',lambda e:errs.append('PAGE '+str(e)+' '+str(getattr(e,'stack',''))[:700]));pg.on('response',lambda r:errs.append(str(r.status)+' '+r.url[-60:]) if r.status>=400 else None)
        init="window.MT={testHook(){MT.fast=1;MT.box.set.spd=9;MT.box.set.low=1;MT.apply();MT.S.setStart(%s);MT.S.S.set.lang='%s';MT.box.meta.pts=9999;MT.box.meta.taught=1;MT.langUp(1);if(%s)setInterval(()=>{MT.sickAs=MT.run?[0,1,2,3][Math.floor(Date.now()/9000)%%4]:null;MT.direAs=MT.sickAs>1},500);const o=MT.newRun;MT.newRun=(a,b)=>{const r=o(a,b);r.act=%d;return r};MT.start({seed:'%s'})}}"%('0,0,0' if lang=='a' else '46,12,8',lang,1 if 'sick' in sys.argv else 0,act,seed)
        await pg.add_init_script(init);await pg.goto('http://127.0.0.1:8123/',wait_until='load');await pg.wait_for_timeout(1500);await pg.evaluate(BOT)
        await pg.evaluate("()=>{BOT.iv=setInterval(()=>{try{BOT.step()}catch(e){BOT.err=(BOT.err||[]).concat(String(e.stack).slice(0,300))}},25);MT.stage.draw=()=>{};MT.stage.draw2=()=>{};setInterval(()=>{if(MT.run&&MT.run.hp<25&&!(MT.bt&&MT.bt.g&&MT.bt.g.over)){MT.run.hp=MT.run.maxHp}},150)}")
        t0=time.time();snap=0;ends=0
        while time.time()-t0<secs:
            await pg.wait_for_timeout(1500)
            st=await pg.evaluate("()=>({idle:Date.now()-BOT.t,last:BOT.last,n:BOT.log.length,err:MT.lastErr||null,be:BOT.err||null,at:MT.run&&MT.run.at&&MT.run.at.s,act:MT.run&&MT.run.act,fl:MT.run&&MT.run.floor,hp:MT.run&&MT.run.hp,wins:MT.box.meta.wins||0,runs:MT.box.meta.runs||0,deck:MT.run&&MT.run.deck.length,dupes:MT.run&&MT.run.deck.length-new Set(MT.run.deck.map(c=>c.u)).size,up:MT.run&&MT.run.deck.filter(c=>c.up).length,en:MT.run&&MT.run.deck.filter(c=>c.en).map(c=>c.id+'*'+c.en),rel:MT.run&&MT.run.relics.length,won:MT.run&&MT.run.stats.words,busy:MT.bt&&MT.bt.g&&[MT.bt.g.busy,MT.bt.g.ready,MT.bt.g.phase,MT.bt.g.over,MT.bt.g.q.length]})")
            if st['err'] or st['be'] or st['idle']>14000:
                print('PROBLEM',json.dumps(st,ensure_ascii=False)[:900]);await pg.screenshot(path=f'/home/claude/g/t/auto_{size}_{seed}.png');print('LOG',(await pg.evaluate("()=>BOT.log.slice(-14)")));break
        print(size,seed,'end state',json.dumps(st,ensure_ascii=False)[:500]);print('errors',list(dict.fromkeys(errs))[:8])
        await b.close()
if __name__=="__main__":
    a=sys.argv;asyncio.run(main(a[1],float(a[2]),a[3],int(a[4]) if len(a)>4 else 1,a[5] if len(a)>5 else 'a'))

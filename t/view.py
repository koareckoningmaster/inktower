import json,sys,subprocess
# view.py size out act:foes:kind [mode]  : a fight with marks on both sides; modes: plain, hover, aim, tip, turn, end
size,out,job=sys.argv[1:4];mode=sys.argv[4] if len(sys.argv)>4 else 'plain'
act,foes,kind=job.split(':');foes=foes.split(',')
init="window.MT={SHOT:1,VEXT:'.webm',testHook(){MT.box.meta.taught=1;MT.S.setStart(46,8,4);const run=MT.run=MT.newRun('seedB');run.act=%s;run.map=MT.makeMap(run);run.floor=7;run.gold=143;run.hp=49;for(const i of ['cloth','coral','abacus'])if(MT.RELICS[i])MT.gainRelic(run,i,1);run.deck=['slash','guard','smear','grind','ambush','carve','burst','roll'].filter(i=>MT.CARDS[i]).map(i=>MT.mkCard(i));MT.addPotion(run,Object.keys(MT.POTIONS)[1]);MT.addPotion(run,Object.keys(MT.POTIONS)[4]);MT.S.seal(run);MT.hud(1);MT.langUp(1);window.B=new MT.Battle(run,%s,'%s');B.start()}}"%(act,json.dumps(foes),kind)
st=[['init',init],['go'],['until','window.B&&B.g&&B.g.ready&&B.g.turn===1',40000],['wait',2200],
['js',"(()=>{B.closeIns();const g=B.g;g.wLeft=0;g.P.block=9;g.P.pw.str=2;const e=g.E[0];e.pw.ink=7;e.pw.weak=2;e.pw.vul=1;e.hp=Math.round(e.maxHp*.62);if(g.E[1])g.E[1].block=8;B.sync()})()"],['wait',1300]]
M={'plain':[],
'hover':[['js',"(()=>{const v=B.cv.get(B.g.hand[2]);B.hover(v)})()"],['wait',700]],
'aim':[['js',"(()=>{const c=B.g.hand.find(c=>MT.CARDS[c.id].t==='A'&&(B.g.needsTarget?B.g.needsTarget(c):1))||B.g.hand[0];const v=B.cv.get(c);const r=v.slot.getBoundingClientRect();return [r.x+r.width/2,r.y+r.height*.3,c.id]})()"],['aim']],
'aim2':[['js',"(()=>{const c=B.g.hand.find(c=>MT.CARDS[c.id].t==='A'&&B.g.needsTarget(c))||B.g.hand[0];const v=B.cv.get(c);const r=v.slot.getBoundingClientRect();return [r.x+r.width/2,r.y+r.height*.3,c.id]})()"],['aim'],['js',"(()=>{const p=B.tg&&B.tg.dom.querySelector('.pv');if(!p)return 'no target';const s=getComputedStyle(p);return [s.width,s.right,s.opacity,s.backgroundColor,s.backgroundImage.slice(0,80),s.animationName,p.parentNode.className]})()"]],
'tip':[['js',"(()=>{const e=document.querySelector('.foe .pw')||document.querySelector('.pw');const r=e.getBoundingClientRect();return [r.x+r.width/2,r.y+r.height/2]})()"],['tip']],
'pile':[['js',"(()=>{const r=document.querySelector('.end').getBoundingClientRect();return [r.x+r.width/2,r.y+r.height/2]})()"],['tip']],
'end':[['js',"B.end()"],['wait',420]],
}[mode]
st+=M+[['shot',out],['js','MT.lastErr||null']]
json.dump(st,open('/tmp/v_%s.json'%out,'w'),ensure_ascii=False)
print(out,subprocess.run(['python3','sh.py',size,'/tmp/v_%s.json'%out],capture_output=True,text=True).stdout[-700:])

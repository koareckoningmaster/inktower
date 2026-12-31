import json,sys,subprocess
size=sys.argv[1]
init="window.MT={SHOT:1,testHook(){MT.box.meta.taught=1;MT.S.setStart(0,0,0);const run=MT.run=MT.newRun('seedB');run.act=1;run.map=MT.makeMap(run);run.floor=3;run.deck=['slash','guard','slash','smear','guard','grind','ambush'].map(i=>MT.mkCard(i));MT.addPotion(run,Object.keys(MT.POTIONS)[1]);MT.S.seal(run);MT.hud(1);MT.langUp(1);window.B=new MT.Battle(run,['egg','wisp'],'enemy');B.start()}}"
st=[['init',init],['go'],['until','window.B&&B.g&&B.g.ready',30000],['wait',1700],['shot','ph_%s_1'%size],
['js',"document.querySelector('#ins [data-nx]').click()"],['wait',900],['shot','ph_%s_2'%size],
['js',"(()=>{const c=MT.S.current(B.g),q=c.q;const o=[...document.querySelectorAll('#ins .op')];const j=o.findIndex(x=>x.dataset.ok==='1'||x.dataset.i==q.a);(o[j<0?0:j]).click();return {n:o.length,q:JSON.stringify(q).slice(0,300)}})()"],['wait',1100],['shot','ph_%s_3'%size],
['js',"B.closeIns();const v=B.cv.get(B.g.hand[2]);B.hover(v);B.armed=v"],['wait',800],['shot','ph_%s_4'%size],['js','MT.lastErr||null']]
json.dump(st,open('/tmp/ph.json','w'),ensure_ascii=False)
print(subprocess.run(['python3','sh.py',size,'/tmp/ph.json'],capture_output=True,text=True).stdout[-900:])

import json,sys,subprocess
size=sys.argv[1];act=int(sys.argv[2]);boss=sys.argv[3];tag=f'gt_{size}_{boss}'
init="window.MT={SHOT:1,testHook(){MT.box.meta.taught=1;MT.S.setStart(%s);const run=MT.run=MT.newRun('seedB');run.act=%d;run.map=MT.makeMap(run);run.floor=13;run.deck=Array(12).fill('slash').map(i=>MT.mkCard(i));MT.S.seal(run);MT.hud(1);MT.langUp(1);window.B=new MT.Battle(run,['%s'],'boss');B.start();window.HIT=(f)=>{B.closeIns();const g=B.g,e=g.E[0];g.wLeft=0;g.en=9;g.P.pw.str=Math.max(0,Math.ceil(e.maxHp*f)-6);g.play(g.hand.find(c=>c.id==='slash'),e)}}}"%('12,4,0' if act<3 else '46,20,10',act,boss)
ans="(()=>{const o=[...document.querySelectorAll('#ask .op')];const s=document.querySelector('#ask [data-open],#ask .hidden-t');const g=B.g;const i=o.findIndex(x=>x.__ok||x.dataset.k==='1');return o.length})()"
st=[['init',init],['go'],['until','window.B&&B.g&&B.g.ready',30000],['wait',900],['js','JSON.stringify([B.g.E[0].def.gates,B.g.E[0].hp])'],
['js','HIT(.40)'],['wait',1250],['shot',tag+'_1'],['until',"document.querySelector('#ask .op')",9000],['wait',900],['shot',tag+'_2'],
['js',"(()=>{const o=[...document.querySelectorAll('#ask .op')];o[0].click();return o.map(x=>x.textContent)})()"],['wait',900],['shot',tag+'_3'],
['js',"document.querySelector('#ask [data-nx]').click()"],['wait',500],['shot',tag+'_4'],['until','B.g.ready&&!B.g.busy',9000],['wait',700],
['js','HIT(.36)'],['until',"document.querySelector('#ask .op')",12000],['js',"document.querySelectorAll('#ask .op')[1].click()"],['wait',600],['js',"document.querySelector('#ask [data-nx]').click()"],['until','B.g.ready&&!B.g.busy',9000],['wait',1500],['shot',tag+'_5'],
['js','JSON.stringify({hp:B.g.E[0].hp,gi:B.g.E[0].gi,stand:B.vs.get(B.g.E[0]).unit.stand||null,err:MT.lastErr||null})']]
json.dump(st,open('/tmp/gt.json','w'),ensure_ascii=False)
print(subprocess.run(['python3','sh.py',size,'/tmp/gt.json'],capture_output=True,text=True).stdout[-1500:])

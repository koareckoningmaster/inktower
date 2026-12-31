import json
# slow-motion sheets of the new poses
def I(act,deck,enc,kind,extra=''):
    return "window.MT={SHOT:1,testHook(){MT.box.meta.taught=1;MT.S.setStart(46,8,4);const run=MT.run=MT.newRun('seedA');run.act=%d;run.map=MT.makeMap(run);run.floor=3;run.deck=%s.map(i=>MT.mkCard(i));MT.S.seal(run);MT.hud(1);MT.langUp(1);%swindow.B=new MT.Battle(run,%s,'%s');B.start()}}"%(act,json.dumps(deck),extra,json.dumps(enc),kind)
def mk(n,act,deck,enc,kind,action,crop,cnt,gap=70,cols=4,extra=''):
    json.dump({'name':n,'init':I(act,deck,enc,kind,extra),'ready':"window.B&&B.g&&B.g.ready&&B.g.turn===1",'action':action,'n':cnt,'gap':gap,'crop':crop,'cols':cols},open(n+'.json','w'),ensure_ascii=False)
P=lambda c,t='B.g.E[0]':"()=>{B.closeIns();const c=B.g.hand.find(c=>c.id==='%s');B.g.wLeft=0;B.g.en=9;B.g.play(c,%s)}"%(c,t)
E=lambda mv:"()=>{B.closeIns();B.g.wLeft=0;const e=B.g.E[0];e.move='%s';e.int={...e.def.moves['%s'],id:'%s'};B.end()}"%(mv,mv,mv)
C=[60,120,1600,660]
mk('a_slash',1,['slash']*5,['post'],'enemy',P('slash'),C,16,60)
mk('a_grind',1,['grind']*5,['post'],'enemy',P('grind'),C,16,75)
mk('a_burst',2,['burst']*5,['noble','bride'],'enemy',P('burst'),C,20,75)
mk('a_power',3,['grow']*5,['soldier'],'enemy',P('grow'),C,16,90)
mk('e_scare',1,['guard']*5,['scare'],'enemy',E('swing'),C,28,130)
mk('e_dog',1,['guard']*5,['dog'],'elite',E('bite'),C,28,130)
mk('e_gumiho',2,['guard']*5,['gumiho'],'boss',E('lash'),C,28,130)
mk('e_mukwang',3,['guard']*5,['mukwang'],'boss',E('strike'),C,28,130)
E2=lambda mv,hits=1:"()=>{B.closeIns();const g=B.g,e=g.E[0];e.move='%s';e.int={...e.def.moves['%s'],id:'%s'};g.phase='foe';(async()=>{await B.on_enemyAct({e,m:e.int});for(let i=0;i<%d;i++)await B.on_hitMe({e,n:9,b:0,o:{i,h:%d}})})()}"%(mv,mv,mv,hits,hits)
C2=[60,120,1600,640]
mk('h_dog',1,['guard']*5,['dog'],'elite',E2('bite',2),C2,18,75,3)
mk('h_gumiho',2,['guard']*5,['gumiho'],'boss',E2('lash',1),C2,18,75,3)
mk('h_mukwang',3,['guard']*5,['mukwang'],'boss',E2('strike',1),C2,18,75,3)
mk('h_bride',2,['guard']*5,['bride'],'enemy',E2('sleeve',1),C2,18,75,3)

# evl.py size : opens every event and lists choices whose lines wrap
import sys,json,subprocess
src=open('rooms.py').read();ns={};exec(src[:src.index("size=sys.argv[1]")].replace('import json,sys,subprocess',''),ns)
size=sys.argv[1]
st=[['init',ns['H']%('0,0,0','seedR',1,"MT.setScene('bg_act1',1,0)")],['go'],['wait',2500],['js','''async()=>{const w=ms=>new Promise(r=>setTimeout(r,ms)),out=[];const run=MT.run;for(const ev of MT.EVENTS){MT.wiping=0;run.at={s:'event',id:ev.id};MT.rm.event(run,run.at);await w(120);for(const b of document.querySelectorAll('#room .li')){for(const q of b.querySelectorAll('.lt,.fx')){const R=document.createRange();R.selectNodeContents(q);const n=new Set([...R.getClientRects()].map(r=>Math.round(r.bottom/9))).size,h=q.getBoundingClientRect().height,l=parseFloat(getComputedStyle(q).fontSize);if(h>l*1.9)out.push(ev.id+' | '+q.textContent.trim().slice(0,90)+' | '+Math.round(h)+'px')}}document.querySelector('#room').innerHTML=''}return out}''']]
json.dump(st,open('/tmp/evl.json','w'));o=subprocess.run(['python3','sh.py',size,'/tmp/evl.json'],capture_output=True,text=True).stdout
for l in o.split('\n'):
    if l.startswith('JS>'):print(*json.loads(l[4:]),sep='\n')
    elif 'PAGE' in l:print(l[:300])

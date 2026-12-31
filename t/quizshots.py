# quizshots.py size id:rung:mode,... : pictures of question sheets before and after the answer (files qz_<size>_<n>a/b.png)
import json,sys,subprocess
size=sys.argv[1];L=sys.argv[2].split(',');st=[["init","window.MT={SHOT:1,testHook(){MT.S.setStart(46,50,40);MT.S.S.set.lang='lb'}}"],["go"],["wait",1800]]
for n,x in enumerate(L):
    i,j,m=(x.split(':')+['review'])[:3]
    st+= [["js","()=>{const a=document.querySelector('#ask');a.innerHTML='';const x=MT.S.byId['%s'];const q=MT.S.rungQ(x,%s,'%s',x.sec==='L'?'L':x.id[0]==='b'?'g':'R');const s=window.QS=MT.quiz(q,{keys:'1234',next:'계속',nextE:'Continue',speak:false,chip:'TEST'});MT.ask(s);return null}"%(i,j,m)],["wait",500],["shot","qz_%s_%da"%(size,n)],["js","()=>{const o=[...document.querySelectorAll('#ask .op')];const q=window.QS;o[o.length-1].click();return null}"],["wait",700],["shot","qz_%s_%db"%(size,n)]]
json.dump(st,open('/tmp/qz.json','w'));print(subprocess.run(['timeout','120','python3','sh.py',size,'/tmp/qz.json'],capture_output=True,text=True).stdout[-1500:])

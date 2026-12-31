import json,os,glob,subprocess
b='/home/claude/g/app/img/'
n=lambda d:sorted(os.path.splitext(os.path.basename(f))[0] for f in glob.glob(b+d+'/*.webp'))
src=open('/home/claude/g/gpt/prep.py').read()
o=json.loads(subprocess.run(['node','-e',"const s=require('fs').readFileSync('/home/claude/g/art2/art2.js','utf8');const m=s.match(/const GR=(\\[\\[[\\s\\S]*?\\]\\]);/);const G=eval(m[1]).map(x=>x[0]);const W=require('/home/claude/g/art2/words2.js');const L=(Array.isArray(W)?W.map(x=>x[0]):W.trim().split('\\n').map(l=>l.split('|')[0]));console.log(JSON.stringify([G,L]))"],capture_output=True,text=True).stdout)
pose=json.load(open('/home/claude/g/gpt/pose1.json'))
w={x:i for i,x in enumerate(o[1]) if os.path.exists(b+f'w/{i}.webp')};g={x:x for x in o[0] if os.path.exists(b+f'g/{x}.webp')}
import sys;sys.path.insert(0,'/home/claude/g/gpt')
import tint
tone={k:[round(x,2) for x in tint.COL[v]] for k,v in tint.FC.items()}
json.dump({'tone':tone,'ui':[x for x in n('ui')],'c':n('c'),'bg':n('bg'),'ev':n('ev'),'w':w,'g':g,'flip':{},'pose':pose},open('/home/claude/g/app/data/art.json','w'),ensure_ascii=False,separators=(',',':'))
print(len(w),'words',len(g),'grammar',len(n('c')),'cards',len(n('bg')),'places',len(pose),'poses')

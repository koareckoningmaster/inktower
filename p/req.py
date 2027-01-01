# req.py out.json group=kind/id,kind/id ...   orders for Seedream 5.5 (group names ending in _2 are painted at the larger size)
import sys,json,os
from cast2 import *
ids={}
if os.path.exists('ids.txt'):
    for l in open('ids.txt'):
        a=l.split()
        if len(a)==2:ids[a[0]]=a[1]
out={}
for g in sys.argv[2:]:
    k,l=g.split('=');R=[]
    for n,x in enumerate(l.split(',')):
        kind,i=x.split('/');a,p,m=ask(kind,i,ids)
        R.append({'index':n,'params':{'model':'seedream_5_5','resolution':'2k' if k.endswith('_2') else '1.5k','background':'transparent','use_unlim':False,'aspect_ratio':AR[a],'prompt':p,'medias':[{'value':v,'role':'image_references'} for v in m],'use_case':'characters'}})
    out[k]=R
json.dump(out,open(sys.argv[1],'w'));print({k:len(v) for k,v in out.items()},max(len(r['params']['prompt'].split()) for v in out.values() for r in v),'words at most')

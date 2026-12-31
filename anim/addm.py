# addm.py first ids...: notes the media ids that came back for pictures first, first+1, ...
import json,sys
G='/home/claude/g/anim/';L=json.load(open(G+'need.json'));M=json.load(open(G+'media.json'));f=int(sys.argv[1])
for i,v in enumerate(sys.argv[2:]):M[L[f-1+i]]=v
json.dump(M,open(G+'media.json','w'),indent=0)
C=json.load(open(G+'clips.json'));sys.path.insert(0,G)
from need import hh
import os
ok=[c['id'] for c in C if all(hh(G+f"start/{c['id']}_{p}.png") in M for p in 'ab') and not os.path.exists(G+f"v/{c['id']}.mp4")]
print(len(M),'known; ready to order',len(ok),':',' '.join(ok))

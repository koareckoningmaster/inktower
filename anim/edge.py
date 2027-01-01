# edge.py: which raw films let the figure leave the picture (top, left, right), and for how many frames
import json,sys,numpy as np
sys.path.insert(0,'/home/claude/g/anim');sys.path.insert(0,'/home/claude/g/gpt')
from cel import key,C,LAY,MK,FIRE,G
from cut import frames
from concurrent.futures import ProcessPoolExecutor
A=json.load(open(G+'app/data/anim.json'))
def one(n):
    F=frames(G+f'anim/v/{n}.mp4');N,h,w=F.shape[:3];R=[]
    for j,i in enumerate(json.load(open(G+f'anim/out/{n}.json'))['src']):
        co,al,gl=key(F[i][:, :],n in FIRE);s=al>.6;R.append((int(s[:4].any(0).sum()),int(s[:,:4].any(1).sum()),int(s[:,-4:].any(1).sum())))
    return n,w,h,R
if __name__=='__main__':
    ids=sys.argv[1:] or list(A)
    with ProcessPoolExecutor(2) as ex:L=list(ex.map(one,ids))
    for n,w,h,R in L:
        t=[(i,r[0]) for i,r in enumerate(R) if r[0]>12];l=[(i,r[1]) for i,r in enumerate(R) if r[1]>12];r_=[(i,r[2]) for i,r in enumerate(R) if r[2]>12]
        if t or l or r_:print(n.ljust(22),f'{w}x{h}','hit',A[n].get('hit'),'TOP',t,'LEFT',l,'RIGHT',r_)

# tail.py: does the raw clip come back to the standing picture later than where it was cut? For every move: likeness of each later film frame to the still
import json,sys,numpy as np
sys.path.insert(0,'/home/claude/g/anim');sys.path.insert(0,'/home/claude/g/gpt')
from PIL import Image
import cel
from cel import key,clean,C,LAY,MK,FIRE,G
from cut import frames
import seam
from concurrent.futures import ProcessPoolExecutor
REG=json.load(open(G+'anim/reg.json'))
W,H,FX,FY=seam.W,seam.H,seam.FX,seam.FY
def one(n):
    c=C[n];b=n.rsplit('_',1)[0];b='hero_idle' if b=='hero' else b;s0=seam.still(b)[...,3]>110;F=frames(G+f'anim/v/{n}.mp4');N,h,w=F.shape[:3];L=LAY[n];mk=MK.get(n,{});kx,ky=w/L['W'],h/L['H'];foot=(L['x']*kx,L['y']*ky);h0=L['h']*ky;s=REG.get(n,{}).get('first',[0,0,0,1])[3];z=300/h0*s;fire=n in FIRE;R=[]
    def sil(i):
        co,al,gl=key(F[i],fire);al=clean(al,c.get('keep') or mk.get('keep'));im=Image.fromarray((np.clip(al,0,1)*255).astype('uint8'));o=np.asarray(im.transform((W,H),Image.AFFINE,(1/z,0,foot[0]-FX/z,0,1/z,foot[1]-FY/z),Image.BILINEAR));return o>110
    ids=sorted({0,mk['a'],mk['b']-1,*range(mk['b'],N,3),N-1})
    for i in ids:
        a=sil(i);R.append((i,round(float((a&s0).sum()/(a|s0).sum()),2)))
    return n,N,mk,R
if __name__=='__main__':
    ids=sys.argv[1:] or [c for c in C if not c.endswith(('_die','_run'))]
    with ProcessPoolExecutor(2) as ex:L=list(ex.map(one,ids))
    json.dump([(n,N,mk,R) for n,N,mk,R in L],open(G+'anim/tail.json','w'))
    for n,N,mk,R in L:print(n.ljust(22),'N',N,'b',mk['b'],' '.join(f'{i}:{v}' for i,v in R))

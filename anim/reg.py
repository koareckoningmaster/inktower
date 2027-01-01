# reg.py: finds the size and place at which a frame of a drawn move fits a still best. s>1: the frame must grow
import json,sys,numpy as np
from PIL import Image
import seam
from seam import A,U,G,W,H,FX,FY,still,frame
from concurrent.futures import ProcessPoolExecutor
C={c['id']:c for c in json.load(open('/home/claude/g/anim/clips.json'))}
Q=2;h2,w2=H//Q,W//Q
def al(t):return np.asarray(Image.fromarray(t[...,3].astype('uint8')).resize((w2,h2),Image.BOX)).astype('float32')/255
def warp(a,s):
    im=Image.fromarray((a*255).astype('uint8'));fx,fy=FX/Q,FY/Q;return np.asarray(im.transform((w2,h2),Image.AFFINE,(1/s,0,fx-fx/s,0,1/s,fy-fy/s),Image.BILINEAR)).astype('float32')/255
def fit(a,b,S):
    """a: frame, b: still"""
    FB=np.fft.rfft2(b);best=None
    for s in S:
        w=warp(a,s);c=np.fft.irfft2(FB*np.conj(np.fft.rfft2(w)),s=(h2,w2));i=np.unravel_index(np.argmax(c),c.shape);o=c[i];iou=o/(w.sum()+b.sum()-o);dy,dx=i[0],i[1];dy=dy-h2 if dy>h2/2 else dy;dx=dx-w2 if dx>w2/2 else dx
        if best is None or iou>best[0]:best=(float(iou),float(s),int(dx*Q),int(dy*Q))
    return best
def one(n):
    b=n.rsplit('_',1)[0];b='hero_idle' if b=='hero' else b;c=C.get(n,{});sh=Image.open(G+f'img/a/{n}.webp').convert('RGBA');s0=al(still(b));N=len(A[n]['f']);R={}
    for w,i in(('first',0),('last',N-1)):
        if w=='last' and (c.get('b')=='-' or n.endswith(('_die','_run'))):continue
        ref=s0;rn=b
        if w=='first' and c.get('a'):
            rn=c['a']
            if rn not in U:continue
            m=U[rn];bb=U[b];k=300/(bb[1]/bb[4])*float((json.load(open(G+'data/art.json'))['pose']).get(rn,1));ww,hh=m[0]/m[4]*k,m[1]/m[4]*k;ref=al(seam.put(Image.open(G+f'img/u/{rn}.webp').convert('RGBA'),FX-m[2]/m[0]*ww,FY+max(0,(m[3] or 0)-1)/m[4]*k-hh,ww,hh))
        f=al(frame(n,i,sh));r=fit(f,ref,np.arange(.66,1.5,.03));r=fit(f,ref,np.arange(r[1]-.03,r[1]+.031,.01));i0=float((np.minimum(f,ref)).sum()/np.maximum(f,ref).sum());R[w]=(rn,i0,*r)
    return n,R
if __name__=='__main__':
    ids=sys.argv[1:] or list(A)
    with ProcessPoolExecutor(2) as ex:L=list(ex.map(one,ids))
    json.dump(dict(L),open('/home/claude/g/anim/reg.json','w'))
    for n,R in L:
        print(n.ljust(22),'  '.join(f'{w}~{r[0].split("_",1)[1][:16]} iou {r[1]:.2f}->{r[2]:.2f} s {r[3]:.2f} d {r[4]:+d},{r[5]:+d}' for w,r in R.items()))

# reg2.py: like reg.py, but by the drawing inside the figure (not the outline): the true size of the first frame against the still it was made from
import json,sys,numpy as np,cv2
from PIL import Image
import seam
from seam import A,U,G,W,H,FX,FY,still,frame
from concurrent.futures import ProcessPoolExecutor
C={c['id']:c for c in json.load(open(G+'../anim/clips.json'))};POSE=json.load(open(G+'data/art.json'))['pose']
def ref(n,base):
    if n==base:return still(base)
    m=U[n];bb=U[base];k=300/(bb[1]/bb[4])*float(POSE.get(n,1));ww,hh=m[0]/m[4]*k,m[1]/m[4]*k;return seam.put(Image.open(G+f'img/u/{n}.webp').convert('RGBA'),FX-m[2]/m[0]*ww,FY+max(0,(m[3] or 0)-1)/m[4]*k-hh,ww,hh)
def lum(t):a=t[...,3:4]/255;g=(t[...,:3]*a).mean(2);return cv2.GaussianBlur(g.astype('float32'),(0,0),1.2)-cv2.GaussianBlur(g.astype('float32'),(0,0),7)
def one(n):
    b=n.rsplit('_',1)[0];b='hero_idle' if b=='hero' else b;rn=C[n].get('a') or b
    if rn not in U:return n,None
    r=lum(ref(rn,b));sh=Image.open(G+f'img/a/{n}.webp').convert('RGBA');f=lum(frame(n,0,sh));best=None
    def tryy(s):
        w=cv2.warpAffine(f,np.float32([[s,0,FX-FX*s],[0,s,FY-FY*s]]),(W,H),flags=cv2.INTER_LINEAR);c=np.fft.irfft2(np.fft.rfft2(r)*np.conj(np.fft.rfft2(w)),s=(H,W));i=np.unravel_index(np.argmax(c),c.shape);v=c[i]/np.sqrt((w*w).sum()*(r*r).sum());dy=i[0]-H if i[0]>H/2 else i[0];dx=i[1]-W if i[1]>W/2 else i[1];return float(v),float(s),int(dx),int(dy)
    R=[tryy(s) for s in np.arange(.7,1.35,.025)];b1=max(R);R=[tryy(s) for s in np.arange(b1[1]-.024,b1[1]+.0241,.004)];return n,(rn,*max(R))
if __name__=='__main__':
    ids=sys.argv[1:] or list(A)
    with ProcessPoolExecutor(2) as ex:L=list(ex.map(one,ids))
    json.dump({n:r for n,r in L if r},open(G+'../anim/reg2.json','w'))
    for n,r in L:
        if r:print(n.ljust(22),r[0].ljust(24),'match %.2f size %.3f dx %+d dy %+d'%r[1:])

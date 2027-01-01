# hollow.py : parts of a thing are nothing any more: bottomless black, and every edge carries a thin red line on one side and a thin cyan line on the other
import numpy as np,cv2
def hollow(a,where,seed=1,much=.34,line=2.,grain=None):
    """a: h x w x 4, 0..1. where: 0..1, where it may happen. much: about how much of that area. line: width of the two lines in pixels"""
    h,w=a.shape[:2];rng=np.random.default_rng(seed);g=grain or max(h,w)/7.
    def field(s):
        n=rng.normal(size=(max(3,int(h/s)+3),max(3,int(w/s)+3))).astype('float32');return cv2.resize(n,(w,h),interpolation=cv2.INTER_CUBIC)
    f=field(g)+.45*field(g*.42)
    # torn, straight edges: the field is read in strips and along slanted planes instead of round clouds
    sh=np.zeros(h,int);y=0
    while y<h:
        q=int(max(2,line*rng.uniform(1.5,11)));sh[y:y+q]=int(rng.normal()*g*.16) if rng.random()<.45 else 0;y+=q
    yy,xx=np.mgrid[0:h,0:w];k=rng.uniform(-.5,.5);X=np.clip(xx+sh[:,None]+(yy*k*.25).astype(int)%max(1,int(g*.2)),0,w-1);f=np.take_along_axis(f,X,1)
    sol=(a[...,3]>.5);W=(where>.5)&sol
    if W.sum()<30:return a
    t=np.quantile(f[W],1-much);m=((f>t)&W).astype('uint8');r=max(1,int(round(line*1.2)));m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((r*2+1,r*2+1),'uint8'));n,lab,st,_=cv2.connectedComponentsWithStats(m);m=np.isin(lab,[i for i in range(1,n) if st[i,4]>(g*.28)**2]).astype('float32')
    if not m.any():return a
    L=max(1,int(round(line)));def_=lambda dx,dy:np.roll(np.roll(m,dx,1),dy,0)
    red=np.clip(m-def_(L,L//2),0,1);cy=np.clip(m-def_(-L,-(L//2)),0,1);br=(field(g*.3)>-.55).astype('float32') # the lines break off here and there
    s=lambda x:cv2.GaussianBlur(x,(0,0),max(.45,line*.28));mm=np.clip(s(m)*1.5-.25,0,1)[...,None];c=a[...,:3]*(1-mm)+np.array([.008,.010,.016])*mm;R=(s(red*br)*1.25)[...,None];C=(s(cy*br)*1.25)[...,None];c=c*(1-np.clip(R,0,1))+np.array([1.,.20,.17])*np.clip(R,0,1);c=c*(1-np.clip(C,0,1))+np.array([.22,.95,1.])*np.clip(C,0,1);return np.dstack([np.clip(c,0,1),a[...,3]])

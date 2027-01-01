# mosh.py : breaks a horror version like corrupted video, but only where it differs from the clean picture. So what the machine painted never looks like a healthy person.
# mosh(twin, clean, seed, k): both are arrays 0..1, h x w x 3 or 4, exactly on top of each other. k how hard (1 normal)
import numpy as np,cv2
def ss(x,a,b):t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
def skin(rgb):
    """how much a color is warm, healthy flesh"""
    r,g,b=rgb[...,0],rgb[...,1],rgb[...,2];mx=rgb.max(-1);mn=rgb.min(-1);s=(mx-mn)/np.maximum(mx,.02);warm=ss(r-b,.03,.12)*ss(r-g,-.01,.05);return warm*(1-ss(s,.55,.8))*ss(mx,.12,.3)
def cold(rgb,m,k=1):
    """flesh loses its warmth: ash and screen light"""
    l=(rgb*np.array([.35,.5,.15])).sum(-1,keepdims=True);c=l*np.array([.90,1.0,1.07])+.004;c=np.clip((c-.5)*1.16+.49,0,1);q=(skin(rgb)*m*.92*k)[...,None];q=np.clip(q,0,.95);return rgb*(1-q)+c*q
def diff(a,b,s):
    d=np.abs(a[...,:3]-b[...,:3]).max(-1);
    if a.shape[2]>3:d=np.maximum(d*np.maximum(a[...,3],b[...,3]),np.abs(a[...,3]-b[...,3])*.8)
    d=cv2.GaussianBlur(d.astype('float32'),(0,0),s*2.2);return ss(d,.045,.15)
def mosh(a,b,seed=1,k=1.,unit=None):
    a=a.astype('float32').copy();b=b.astype('float32');h,w=a.shape[:2];U=unit or max(3,round(min(h,w)/90));rng=np.random.default_rng(seed);al=a.shape[2]>3;m=diff(a,b,U*.8);pr=lambda z:np.dstack([z[...,:3]*z[...,3:],z[...,3:]]) if al else z
    A=a.copy();A[...,:3]=cold(A[...,:3],m,1);P=pr(A);B=pr(b);out=P.copy();M=m[...,None]
    # 1 stuck copies: a slab of the changed part is stamped again and again to one side, each copy with a red and a cyan edge
    ys,xs=np.where(m>.6)
    if len(ys)>40:
        for _ in range(max(2,int(4*k))):
            i=rng.integers(len(ys));cy,cx=ys[i],xs[i];hh=int(U*rng.uniform(3,9));ww=int(U*rng.uniform(2.2,6));n=int(rng.integers(4,9));d=int(rng.choice([-1,1]));y0,y1=max(0,cy-hh//2),min(h,cy+hh//2);x0,x1=max(0,cx-ww//2),min(w,cx+ww//2)
            if y1-y0<4 or x1-x0<4 or m[y0:y1,x0:x1].mean()<.5:continue
            q=P[y0:y1,x0:x1].copy()
            for j in range(1,n+1):
                X0=x0+d*j*(x1-x0);X1=X0+(x1-x0)
                if X0<0 or X1>w:break
                dy=int(j*rng.uniform(-.2,.2)*U*.5);Y0,Y1=y0+dy,y1+dy
                if Y0<0 or Y1>h:break
                if al and out[Y0:Y1,X0:X1,3].mean()<.25 and rng.random()<.7:break
                f=1-.07*j;z=q*f;z[:,:max(1,U//4),:3]=z[:,:max(1,U//4),:3]*.3+np.array([.05,.75,.85])*(z[:,:max(1,U//4),3:] if al else 1)*.6;z[:,-max(1,U//4):,:3]=z[:,-max(1,U//4):,:3]*.3+np.array([.9,.12,.16])*(z[:,-max(1,U//4):,3:] if al else 1)*.6;out[Y0:Y1,X0:X1]=z
    # 2 dragged blocks: macroblocks take their picture from somewhere else, all in one direction, and lose detail
    s=U*3;gh,gw=-(-h//s),-(-w//s);bm=cv2.resize(m,(gw,gh),interpolation=cv2.INTER_AREA);fld=cv2.resize(rng.normal(size=(max(2,gh//5+2),max(2,gw//5+2))).astype('float32'),(gw,gh),interpolation=cv2.INTER_CUBIC);pick=(bm>.35)&(fld+rng.normal(size=(gh,gw))*.35>1.05-.45*k)
    src=out.copy();low=cv2.resize(cv2.resize(src,(max(1,w//s*3),max(1,h//s*3)),interpolation=cv2.INTER_AREA),(w,h),interpolation=cv2.INTER_NEAREST)
    for gy,gx in zip(*np.where(pick)):
        y,x=gy*s,gx*s;y1,x1=min(h,y+s),min(w,x+s);dx=int(fld[gy,gx]*s*1.8);X=int(np.clip(x-dx,0,w-(x1-x)));z=(low if rng.random()<.45 else src)[y:y1,X:X+(x1-x)]
        if al and z[...,3].mean()<.2:continue
        out[y:y1,x:x1]=z
    # 3 strips slip sideways
    y=0
    while y<h:
        hh=int(U*rng.choice([.7,1.2,2,3.4,6]));y1=min(h,y+hh);amt=m[y:y1].max()
        if amt>.5 and rng.random()<.24*k:
            dx=int(rng.normal()*U*(1.2+2.4*k));c=np.roll(out[y:y1],dx,1);mk=np.maximum(M[y:y1],np.roll(M[y:y1],dx,1));mk=ss(mk,.3,.6);out[y:y1]=out[y:y1]*(1-mk)+c*mk
        y=y1
    # 4 pixels run out into straight smears
    for _ in range(int(5*k)):
        if len(ys)<40:break
        i=rng.integers(len(ys));cy,cx=ys[i],xs[i];hh=int(U*rng.uniform(.8,3));L=int(U*rng.uniform(6,20));d=int(rng.choice([-1,1]));y0,y1=max(0,cy),min(h,cy+hh);X=np.arange(1,L)*d+cx;X=X[(X>=0)&(X<w)]
        if len(X)<3 or y1<=y0:continue
        fade=np.linspace(1,.15,len(X))[None,:,None];c=out[y0:y1,cx:cx+1];z=out[y0:y1][:,X];keep=(z[...,3:]>.35) if al else np.ones(z.shape[:2]+(1,),bool);out[y0:y1][:,X]
        t=out[y0:y1];t[:,X]=np.where(keep,z*(1-fade)+c*fade,z);out[y0:y1]=t
    # 5 the three colors come apart, scan lines, and holes where nothing was left
    e=max(1,round(U*.55));m2=np.maximum(diff(np.dstack([np.divide(out[...,:3],np.maximum(out[...,3:],1e-3)) if al else out,out[...,3:]]) if al else out,b,U*.8),m)[...,None];sh=out.copy();sh[...,0]=np.roll(out[...,0],e,1);sh[...,2]=np.roll(out[...,2],-e,1)
    if al:sh[...,3]=np.maximum(out[...,3],np.maximum(np.roll(out[...,3],e,1),np.roll(out[...,3],-e,1))*.6)
    rows=(np.arange(h)//max(1,U//2))%2;sc=(1-.17*rows)[:,None,None];sh[...,:3]*=sc;out=out*(1-m2)+sh*m2
    # holes come in little swarms on one grid: black, with one cyan or red side
    for _ in range(max(1,int(4*k))):
        if len(ys)<40:break
        i=rng.integers(len(ys));s2=max(3,int(U*rng.uniform(.8,1.8)));gy0,gx0=ys[i]//s2,xs[i]//s2
        for _ in range(int(rng.integers(3,9))):
            y0=(gy0+int(rng.integers(-2,3)))*s2;x0=(gx0+int(rng.integers(-5,6)))*s2;y1=y0+s2;x1=x0+s2*int(rng.choice([1,1,2,3]))
            if y0<0 or x0<0 or y1>h or x1>w or m[y0:y1,x0:x1].mean()<.4:continue
            ap=out[y0:y1,x0:x1,3:] if al else 1;out[y0:y1,x0:x1,:3]=np.array([.012,.014,.02])*ap;q=max(1,U//5);c=np.array([.05,.8,.9]) if rng.random()<.6 else np.array([.95,.12,.16]);ap=out[y0:y1,x0:x0+q,3:] if al else 1;out[y0:y1,x0:x0+q,:3]=c*ap*.8
    if al:
        A_=np.clip(out[...,3:],0,1);out=np.dstack([np.clip(out[...,:3]/np.maximum(A_,1e-3),0,1),A_])
    return np.clip(out,0,1)
if __name__=='__main__':
    import sys
    from PIL import Image
    f,g,o=sys.argv[1:4];k=float(sys.argv[4]) if len(sys.argv)>4 else 1.
    A=Image.open(f);B=Image.open(g).resize(A.size,Image.LANCZOS);md='RGBA' if 'A' in A.mode else 'RGB';r=mosh(np.asarray(A.convert(md))/255.,np.asarray(B.convert(md))/255.,3,k);Image.fromarray((r*255).astype('uint8')).save(o)

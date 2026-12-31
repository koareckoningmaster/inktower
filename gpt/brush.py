# brush.py: the big stroke of the screen change and the burning edge of a card that vanishes. Drawn from noise, no source needed.
import numpy as np
from PIL import Image
from scipy import ndimage as nd
U='/home/claude/g/app/img/ui/';rng=np.random.default_rng(11)
sm=lambda a,b,x:np.clip((x-a)/(b-a),0,1)**2*(3-2*np.clip((x-a)/(b-a),0,1))
def nz(h,w,s,mode='reflect'):z=nd.gaussian_filter(rng.standard_normal((h,w)),s,mode=mode);return z/z.std()
# ---- the stroke: dry at both ends, wet in the middle
H,W=420,1700;yy,xx=np.mgrid[0:H,0:W].astype('float32')
hair=nz(H,W,(1.1,90))*.6+nz(H,W,(3.2,140))*.5+nz(H,W,(.7,34))*.25 # bristles
row=nd.gaussian_filter1d(rng.standard_normal(H),7);row=row/row.std();row2=nd.gaussian_filter1d(rng.standard_normal(H),7);row2/=row2.std()
L=235+row*46+30*np.abs((yy[:,0]/H-.5)*2)**2*2;R=W-285-row2*60-60*np.abs((yy[:,0]/H-.5)*2)**2
tl=(xx-L[:,None])/260;tr=(R[:,None]-xx)/330
ink=np.minimum(sm(-.55,.45,tl+hair*.24),sm(-.6,.4,tr+hair*.27))
edge=22+nz(H,W,(3,70))[0:1,:]*7;edge2=22+nz(H,W,(3,70))[5:6,:]*7
v=np.minimum(yy-edge,H-1-yy-edge2)/7+hair*.8;ink=ink*sm(-.5,1.2,v)
ink=sm(.32,.62,ink*sm(0,70+30*np.sin(yy*.9),xx)*sm(0,80+40*np.sin(yy*.7+1),W-1-xx))
body=np.clip(9+hair*4.2+nz(H,W,(1.4,60))*2.2,2,30)
rgb=np.stack([body*1.06,body*.96,body*.98],-1)
# a few bristles carried paper white and red
lo=sm(1.55,2.0,nz(H,W,(1.6,150)))*.55;rd=sm(1.5,2.0,nz(H,W,(2.2,170)))*.8
rgb=rgb*(1-lo[...,None])+np.array([176,162,148])*lo[...,None]*.75;rgb=rgb*(1-rd[...,None])+np.array([122,14,22])*rd[...,None]
out=np.dstack([rgb,ink*255]).clip(0,255).astype('uint8');Image.fromarray(out,'RGBA').save(U+'stroke.webp',quality=82,method=6,alpha_quality=90)
# ---- the burn: 14 steps
N=14;w,h=170,255;yy,xx=np.mgrid[0:h,0:w].astype('float32')
n=nz(h,w,14)*.55+nz(h,w,5)*.3+nz(h,w,1.8)*.16;T=(1-yy/h)*1.0+n*.17+.10*np.abs(xx/w-.5)*-2;T=(T-T.min())/(T.max()-T.min())
M=np.zeros((h,w*N,4),'float32');G=np.zeros((h,w*N,4),'float32')
for k in range(N):
    t=-.04+(k/(N-1))*1.1;a=sm(t-.012,t+.012,T);d=T-t;s=slice(k*w,(k+1)*w)
    M[:,s,3]=a*255
    core=sm(.075,.0,d)*sm(-.03,.004,d);wide=sm(.2,.02,d)*sm(-.03,.004,d)*.6
    c=np.stack([core*255+wide*196,core**1.5*206+wide*30,core**2.4*160+wide*26],-1);al=np.clip(core+wide,0,1);G[:,s,:3]=c/np.maximum(al[...,None],.02);G[:,s,3]=al*255
Image.fromarray(M.clip(0,255).astype('uint8'),'RGBA').save(U+'burn.webp',quality=40,method=6,alpha_quality=80)
Image.fromarray(G.clip(0,255).astype('uint8'),'RGBA').save(U+'burng.webp',quality=70,method=6,alpha_quality=80)

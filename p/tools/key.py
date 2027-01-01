# key.py : cleans painted pieces. White paper behind or inside a piece becomes see-through, light fringes disappear, the color under a soft edge comes from the piece itself
import numpy as np,cv2
from PIL import Image
from scipy import ndimage as ni
def key(im,paper=False,hole=120,fringe=True):
    a=np.asarray(im.convert('RGBA')).astype('float32').copy();c=a[...,:3];al=a[...,3]
    mn=c.min(-1);mx=c.max(-1);sat=mx-mn
    if not paper:
        w=(mn>232)&(sat<16)&(al>0);l,n=ni.label(w)
        if n:
            s=ni.sum(w,l,np.arange(1,n+1));big=np.zeros(n+1,bool);big[1:]=s>hole;al[big[l]]=0
    if fringe:
        # light, colorless pixels that hang on the see-through part belong to the white paper, not to the piece
        out=al<24;lo=(mn>(150 if not paper else 236))&(sat<34)&~out
        reach=ni.binary_propagation(ni.binary_dilation(out,iterations=2)&(lo|out),mask=lo|out)&lo
        near=ni.distance_transform_edt(~out)<(26 if not paper else 5);reach&=near
        k=np.clip((255-mn)/(255-118),0,1);al[reach]*=(k[reach]**1.25)
        solid=(al>244)&~ni.binary_dilation(reach,iterations=1)&(ni.distance_transform_edt(al>12)>2.4)
        if solid.any():
            i=ni.distance_transform_edt(~solid,return_distances=False,return_indices=True);soft=(al>0)&(~solid)&((al<246)|reach|(ni.distance_transform_edt(al>12)<=1.6));f=c[i[0],i[1]]
            t=np.where(reach,1.,np.clip((246-al)/90,0,1)*.9)[...,None];t=np.where(soft[...,None],t,0);c[:]=c*(1-t)+f*t
    al[al<6]=0;c[al==0]=0
    return Image.fromarray(np.clip(np.dstack([c,al]),0,255).astype('uint8'),'RGBA')
def crop(im,b):
    """a cut that may reach over the edge of the picture"""
    x0,y0,x1,y1=[int(round(v)) for v in b];o=Image.new('RGBA',(x1-x0,y1-y0));o.paste(im,(-x0,-y0));return o
def lonely(im,least=40):
    a=np.asarray(im).copy();l,n=ni.label(a[...,3]>30,np.ones((3,3)))
    if n>1:
        s=ni.sum(a[...,3]>30,l,np.arange(1,n+1));bad=np.zeros(n+1,bool);bad[1:]=s<least;a[...,3][ni.binary_dilation(bad[l],iterations=2)&~ni.binary_dilation((l>0)&~bad[l],iterations=1)]=0
    return Image.fromarray(a,'RGBA')
HUE={'A':(1.,.235,.20),'S':(.16,.80,.76),'P':(1.,.66,.20),'N':(.50,.86,.34),'X':(.66,.47,1.)}
def hue(im,h,gums=True):
    """red neon and red plates take the color of the card's kind; gums, blood-dark flesh and burning rims stay"""
    if h=='A':return im
    a=np.asarray(im).astype('float32')/255;r,g,b=a[...,0],a[...,1],a[...,2];mx=np.maximum(r,1e-3);s=(r-np.maximum(g,b))/mx;org=np.clip((g-b)/mx-.13,0,1)/.12
    lo,hi=(.40,.56) if gums else (.26,.44);m=np.clip((s-lo)/(hi-lo),0,1)*np.clip(1-org,0,1)*np.clip((r-.10)/.10,0,1)
    m=cv2.GaussianBlur(m.astype('float32'),(0,0),.8)
    # the glow around a tube is red as well, only weaker
    T=np.array(HUE[h],'float32');w=np.clip(np.minimum(g,b)/mx,0,1)[...,None];v=r[...,None]
    n=v*(T*(1-w)+w);n=n*(1.06 if h in 'SX' else .96);m=m[...,None];a[...,:3]=a[...,:3]*(1-m)+np.clip(n,0,1)*m;return Image.fromarray((np.clip(a,0,1)*255).round().astype('uint8'),'RGBA')

# words.py : sheets of four small paintings -> img/w/s0..17 (4 x 3, 480 x 400 each) and img/g/s0..8 (2 x 3, 800 x 532 each)
import numpy as np,colorsys,sys
from PIL import Image,ImageFilter
R='/home/claude/g/p/raw/';A='/home/claude/g/app/img/'
def gap(p,lo,hi,mid):
    # the black line between two paintings: the darkest narrow stripe that lies closest to where it should be
    L=len(p);c=[i for i in range(int(L*lo),int(L*hi)) if p[i]<26]
    if not c:c=[int(L*lo)+int(np.argmin(p[int(L*lo):int(L*hi)]))]
    G=[];s=c[0];q=c[0]
    for i in c[1:]+[10**9]:
        if i>q+2:G.append((s,q));s=i
        q=i
    g=min(G,key=lambda g:abs((g[0]+g[1])/2/L-mid)+(0 if g[1]-g[0]>=3 else .2));return g[0],g[1]+1
def edge(p):
    i=0
    while i<len(p)*.06 and p[i]<26:i+=1
    return i
def cells(f,at={}):
    im=Image.open(f).convert('RGB');a=np.asarray(im).astype(float).max(-1);H,W=a.shape;P=np.percentile(a,96,axis=1);y0=edge(P);y1=H-edge(P[::-1]);g=gap(P,.42,.58,.5);o=[]
    for r,(ya,yb) in enumerate(((y0,g[0]),(g[1],y1))):
        Q=np.percentile(a[ya:yb],96,axis=0);x0=edge(Q);x1=W-edge(Q[::-1]);m=at.get(r,.5);h=gap(Q,m-.16 if m==.5 else m-.05,m+.16 if m==.5 else m+.05,m)
        o+=[im.crop((x0+4,ya+4,h[0]-4,yb-4)),im.crop((h[1]+4,ya+4,x1-4,yb-4))]
    return o
def fit(im,w,h,fx=.5,fy=.45,z=1):
    r=w/h;W,H=im.size
    if W/H>r:n=H*r/z;m=H/z
    else:n=W/z;m=W/r/z
    x=(W-n)*fx;y=(H-m)*fy;return im.resize((w,h),Image.LANCZOS,box=(x,y,x+n,y+m))
def widen(im,r=1.2):
    # a tall painting on a plain ground gets more of its ground on both sides
    im=im.crop((40,0,im.width-40,im.height));W,H=im.size;n=round(H*r)
    if W>=n:return im
    k=(n-W)//2;q=max(6,W//14);o=Image.new('RGB',(n,H));l=im.crop((0,0,q,H)).transpose(0);e=im.crop((W-q,0,W,H)).transpose(0)
    o.paste(l.resize((k+62,H)).filter(ImageFilter.GaussianBlur(5)),(0,0));o.paste(e.resize((n-W-k+62,H)).filter(ImageFilter.GaussianBlur(5)),(k+W-62,0));m=np.ones((H,W));z=np.linspace(0,1,60);m[:,:60]=z;m[:,-60:]=z[::-1];o.paste(im,(k,0),Image.fromarray((m*255).astype('uint8')));return o
def hsv(im):return np.asarray(im.convert('HSV')).astype(float)
def soft(m,r=3):return np.asarray(Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.GaussianBlur(r))).astype(float)/255
def gray_red(im):
    # the runner's coat must not look like the hero's: dark reds turn into a worn blue grey
    h=hsv(im);m=((h[...,0]>236)|(h[...,0]<10))&(h[...,1]>70)&(h[...,2]<150);m=soft(m.astype(float),2);a=np.asarray(im).astype(float);l=a@[.35,.45,.2];c=np.stack([l*.72,l*.86,l*1.02],-1);return Image.fromarray((a*(1-m[...,None])+c*m[...,None]).clip(0,255).astype('uint8'))
def skin(im):
    h=hsv(im);m=((h[...,0]>140)&(h[...,0]<176)&(h[...,1]>95)&(h[...,2]>55));m=soft(m.astype(float),3)[...,None];a=np.asarray(im).astype(float);l=a@[.3,.4,.3];c=np.stack([l*1.12,l*.9,l*.84],-1);return Image.fromarray((a*(1-.8*m)+c*.8*m).clip(0,255).astype('uint8'))
def lift(im,k):
    a=np.asarray(im).astype(float)/255;return Image.fromarray((255*(1-(1-a)**k)).clip(0,255).astype('uint8'))
def dim_eyes(im):
    h=hsv(im);H,W=h.shape[:2];m=((h[...,0]>200)&(h[...,0]<245)&(h[...,1]>60)&(h[...,2]>150)).astype(float);m[int(H*.36):]=0;m[:int(H*.2)]=0;m[:,:int(W*.42)]=0;m[:,int(W*.58):]=0;m=soft(np.asarray(Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.MaxFilter(9)))/255.,3)[...,None];a=np.asarray(im).astype(float);return Image.fromarray((a*(1-m)+np.array([38,20,34.])*m).astype('uint8'))
if __name__=='__main__':
    P=[];AT={24:{1:.66},22:{0:.35,1:.35}}
    for i in range(1,55):
        try:P+=cells(R+f'w8/t{i:02d}.png',AT.get(i,{}))
        except Exception as e:print('sheet',i,repr(e));raise
    F=cells(R+'w8/f1.png')+cells(R+'w8/f2.png');g13=cells(R+'g8/g13.png')
    for n,im in zip((40,101,102,103,104,167,216,203),F):P[n-1]=im
    P[115-1]=g13[3]
    kw={n:dict(fx=1.) for n in (105,106,107,108)};kw[135]=dict(fx=.42,fy=0,z=1.3);kw[19]=dict(z=1.35,fy=.62)
    P[60-1]=gray_red(P[60-1]);P[186-1]=skin(P[186-1]);P[19-1]=lift(P[19-1],2.1);P[151-1]=dim_eyes(P[151-1]);P[87-1]=widen(P[87-1])
    bad=[(n+1,im.size) for n,im in enumerate(P) if not .7<im.width/im.height<1.75];print(len(P),'odd shapes',bad)
    for s in range(18):
        o=Image.new('RGB',(1920,1200))
        for k in range(12):o.paste(fit(P[s*12+k],480,400,**kw.get(s*12+k+1,{})),((k%4)*480,(k//4)*400))
        o.save(A+f'w/s{s}.webp',quality=84,method=6)
    G=[]
    for i in range(1,13):G+=cells(R+f'g8/g{i:02d}.png')
    G[13]=g13[2];G+=g13[:2]
    for s in range(-(-len(G)//6)):
        o=Image.new('RGB',(1600,1596))
        for k in range(6):
            if s*6+k<len(G):o.paste(fit(G[s*6+k],800,532),((k%2)*800,(k//2)*532))
        o.save(A+f'g/s{s}.webp',quality=84,method=6)
    print(len(P),len(G))

#!/usr/bin/env python3
"""Cuts hundreds of single painted pieces (drops, flecks, paper shards, wisps) out of the effect sheets and lays the best ones
   out as one atlas, each piece turned so that its long side points right. Loose-piece sheets (pt_*.png) are used too once they exist."""
import numpy as np,os,json,glob
from PIL import Image
from scipy import ndimage as ND
SRC='/home/claude/g/gpt/src/';OUT='/home/claude/g/app/img/ui/';CELL=96
def comps(im,box=None,thr=.075,mn=40,mx=20000):
    a=np.asarray(im.convert('RGB')).astype(np.float32)/255
    if box:a=a[box[1]:box[3],box[0]:box[2]]
    l=a.max(-1);m=ND.binary_dilation(l>thr,iterations=1);lab,n=ND.label(m);out=[]
    for i,s in enumerate(ND.find_objects(lab)):
        h,w=s[0].stop-s[0].start,s[1].stop-s[1].start
        if h<3 or w<3 or s[0].start<2 or s[1].start<2 or s[0].stop>a.shape[0]-2 or s[1].stop>a.shape[1]-2:continue
        k=(lab[s]==i+1);ar=k.sum()
        if ar<mn or ar>mx:continue
        c=a[s]*k[...,None];out.append((c,l[s]*k,ar))
    return out
def cells(im,ids,cols=3,rows=2):
    W,H=im.size;r=[]
    for i in ids:
        x,y=i%cols,i//cols;r.append((x*W//cols+6,y*H//rows+6,(x+1)*W//cols-6,(y+1)*H//rows-6))
    return r
def norm(c,l,size,solid,pad=5):
    """turn it so the long side lies along x, thick end to the right, and fit it into a cell"""
    ys,xs=np.nonzero(l>.05);w=l[ys,xs]
    if len(xs)<8:return None
    cx,cy=(xs*w).sum()/w.sum(),(ys*w).sum()/w.sum();dx,dy=xs-cx,ys-cy;C=np.array([[(w*dx*dx).sum(),(w*dx*dy).sum()],[(w*dx*dy).sum(),(w*dy*dy).sum()]])/w.sum();ev,evec=np.linalg.eigh(C);v=evec[:,1];ang=np.degrees(np.arctan2(v[1],v[0]));ratio=np.sqrt(max(ev[1],1e-6)/max(ev[0],1e-6))
    if solid:
        m=ND.binary_fill_holes(ND.binary_closing(np.pad(l>.05,6),iterations=3))[6:-6,6:-6];al0=np.clip(ND.gaussian_filter(m.astype(np.float32),.8)*1.25-.12,0,1)
    else:t=np.clip((l-.03)/.34,0,1);al0=t*t*(3-2*t)
    c=np.clip(c*1.12,0,1);a=np.dstack([c,al0]);im=Image.fromarray((np.clip(a,0,1)*255).astype('uint8'),'RGBA');q=int(np.hypot(*im.size))+8;sq=Image.new('RGBA',(q,q),(0,0,0,0));sq.paste(im,((q-im.width)//2,(q-im.height)//2));sq=sq.resize((q*2,q*2),Image.LANCZOS).rotate(ang,Image.BICUBIC).resize((q,q),Image.LANCZOS)
    b=np.asarray(sq).astype(np.float32)/255;al=b[...,3];yy,xx=np.nonzero(al>.06)
    if len(xx)<8:return None
    b=b[yy.min():yy.max()+1,xx.min():xx.max()+1];h2=b.shape[1]//2
    if b[:,:h2,3].sum()>b[:,h2:,3].sum():b=b[:,::-1]
    im=Image.fromarray((b*255).astype('uint8'),'RGBA');k=(size-2*pad)/max(im.size);im=im.resize((max(2,round(im.width*k)),max(2,round(im.height*k))),Image.LANCZOS);o=Image.new('RGBA',(size,size),(0,0,0,0));o.paste(im,((size-im.width)//2,(size-im.height)//2));return o,ratio
def grab(names,cond,mn=60,mx=20000,n=24,seed=1,solid=0):
    L=[]
    for f,ids in names:
        im=Image.open(SRC+f+'.png').convert('RGB')
        for b in cells(im,ids) if ids is not None else [None]:
            for c,l,ar in comps(im,b,mn=mn,mx=mx):
                r=norm(c,l,CELL,solid)
                if r is None:continue
                red=(c[...,0].sum()-c[...,1].sum())/max(1e-6,c.sum());o,ra=r
                if cond(ar,ra,red):L.append((ar,ra,red,o))
    L.sort(key=lambda t:-t[0]);
    if len(L)>n:
        rng=np.random.default_rng(seed);top=L[:n//3];rest=[L[i] for i in sorted(rng.choice(np.arange(n//3,len(L)),n-n//3,replace=False))];L=top+rest
    return L
G={}
G['drop']=grab([('fx_burst',[4,5]),('fx_ink',[1])],lambda a,r,red:red<.12 and r<5.5,mn=230,mx=6000,n=16,solid=1)
G['fleck']=grab([('fx_cut',[3,4,5]),('fx_claw',[3,4,5]),('fx_thrust',[3,4,5]),('fx_burst',[3]),('fx_fire',[3])],lambda a,r,red:red<.12 and r>2.2,mn=260,mx=9000,n=24)
G['shard']=grab([('fx_paper',[1,2,3,4,5]),('fx_break',[3,4,5]),('fx_ink',[3])],lambda a,r,red:red<.12 and r<4.6,mn=700,mx=16000,n=24,solid=1)
G['red']=grab([('fx_cut',[2,3,4]),('fx_claw',[2,3,4]),('fx_fire',[2,3]),('fx_slash',[0,2,5]),('fx_break',[3,4])],lambda a,r,red:red>.2,mn=170,mx=6000,n=8)
G['wisp']=grab([('fx_heal',[1,2,3]),('fx_fire',[4,5]),('fx_ink',[4])],lambda a,r,red:red<.14,mn=900,mx=60000,n=8)
for k,v in G.items():print(k,len(v),[int(x[0]) for x in v[:6]])
flat=[];idx={}
for k,v in G.items():
    idx[k]=[len(flat),len(v)];flat+=[x[3] for x in v]
cols=16;rows=(len(flat)+cols-1)//cols;A=Image.new('RGBA',(cols*CELL,rows*CELL),(0,0,0,0))
for i,o in enumerate(flat):A.paste(o,((i%cols)*CELL,(i//cols)*CELL))
A.save('/tmp/atlas.png');B=Image.new('RGB',A.size,(58,60,70));B.paste(A,(0,0),A);B.save('/tmp/atlas_v.jpg',quality=90);print(A.size,idx);json.dump(idx,open('/tmp/atlas.json','w'))

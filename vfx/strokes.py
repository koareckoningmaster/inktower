#!/usr/bin/env python3
"""A long dry-brush stroke for trails: left end is the tail, where the bristles come apart; right end is the wet head.
   Two versions, one above the other: 0 thick and wet, 1 thin and dry."""
import numpy as np
from PIL import Image
from scipy import ndimage as ND
rng=np.random.default_rng(7);W,H=1024,128
def one(wet,seed):
    r=np.random.default_rng(seed);y=np.linspace(-1,1,H)[:,None];x=np.linspace(0,1,W)[None,:]
    br=ND.gaussian_filter1d(r.random(H),1.1);br=(br-br.min())/(br.max()-br.min())            # how much ink each bristle holds
    clump=ND.gaussian_filter1d(r.random(H),5);clump=(clump-clump.min())/(clump.max()-clump.min())
    start=(1-(.45*br+.55*clump))*(.72 if wet else .9)-.12                                       # where each bristle runs dry
    n=ND.gaussian_filter(r.random((H,W)),(.7,14));n=(n-n.min())/(n.max()-n.min());n2=ND.gaussian_filter(r.random((H,W)),(1.6,60));n2=(n2-n2.min())/(n2.max()-n2.min())
    ink=np.clip((x-start[:,None]+(n-.5)*.34+(n2-.5)*.3)/.16,0,1)
    edge=.93-.10*n2-.05*n;prof=np.clip((edge-np.abs(y))/.10,0,1)
    gaps=np.clip((n-(.52-.45*np.clip(x*1.5,0,1))*(.55 if wet else 1.05))/.10,0,1)
    a=ink*prof*gaps;a*=np.clip((1.0-x)/.02,0,1)**.4;a*=np.clip(x/.02,0,1)
    sh=.62+.38*ND.gaussian_filter(r.random((H,W)),(.6,22))/.5*.5+.22*np.clip(1-np.abs(y+.25)*1.6,0,1)
    return np.clip(a,0,1),np.clip(sh,0,1)
L=[]
for wet,seed in ((1,11),(0,23)):
    a,s=one(wet,seed);L.append(np.dstack([s*255]*3+[a*255]))
im=Image.fromarray(np.vstack(L).astype('uint8'),'RGBA');im.save('/tmp/stroke.png');im.save('/home/claude/g/app/img/ui/stroke.webp',quality=88,method=6)
B=Image.new('RGB',im.size,(70,40,45));B.paste(im,(0,0),im);B.save('/tmp/stroke_v.jpg',quality=88)
A=Image.open('/tmp/atlas.png');A.save('/home/claude/g/app/img/ui/bits.webp',quality=90,method=6)
import os;print([ (f,os.path.getsize('/home/claude/g/app/img/ui/'+f)//1024) for f in ('stroke.webp','bits.webp')],A.size)

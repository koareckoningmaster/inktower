# tr.py : the painted pieces of the scene changes (js/wipe.js) -> img/ui/tr_*.webp
import numpy as np,os,sys
from PIL import Image,ImageFilter
import scipy.ndimage as ni
sys.path.insert(0,'/home/claude/g/p/tools')
R='/home/claude/g/p/raw/tr/';A='/home/claude/g/app/img/ui/'
def save(im,n,q=84,alpha=None):im.save(A+n+'.webp',quality=q,method=6,**({'alpha_quality':alpha} if alpha else {}));print(n,im.size,os.path.getsize(A+n+'.webp')//1024,'KB')
def lift(im,k):a=np.asarray(im.convert('RGB')).astype('float32')/255;return Image.fromarray((255*(1-(1-a)**k)).clip(0,255).astype('uint8'))
save(lift(Image.open(R+'shutter_b.png'),1.35).resize((1600,900),Image.LANCZOS),'tr_shutter')
save(lift(Image.open(R+'gate.png'),1.3).resize((1600,900),Image.LANCZOS),'tr_gate')
save(Image.open(R+'cloth.png').convert('RGB').resize((1600,900),Image.LANCZOS),'tr_cloth')
# smoke: its light is its shape, so it is spread over the whole range
a=np.asarray(Image.open(R+'mist.png').convert('RGB').resize((1280,720),Image.LANCZOS)).astype('float32')/255;l=a@np.array([.3,.55,.15],'float32');lo,hi=np.percentile(l,3),np.percentile(l,99);m=np.clip((l-lo)/(hi-lo),0,1)**.62;t=np.array([.94,1.,1.03],'float32');warm=np.clip((a[...,0]-a[...,2])*3,0,1)[...,None];c=m[...,None]*(t*(1-warm)+np.array([1.1,.86,.62],'float32')*warm);save(Image.fromarray((np.clip(c,0,1)*255).astype('uint8')),'tr_mist',80)
# six tags in six equal cells, hanging from the upper edge
im=Image.open(R+'tags.png').convert('RGBA');al=np.asarray(im)[...,3]>60;L,n=ni.label(ni.binary_dilation(al,iterations=2));B=[(s[1].start,s[0].start,s[1].stop,s[0].stop) for s in ni.find_objects(L) if (s[0].stop-s[0].start)>im.height*.5];B.sort();print('tags',len(B),B[:2])
h=max(b[3]-b[1] for b in B);w=max(b[2]-b[0] for b in B);H=760;W=round(w*H/h)+6;o=Image.new('RGBA',(W*6,H))
for i,b in enumerate(B[:6]):q=im.crop(b);q=q.resize((round(q.width*H/h),round(q.height*H/h)),Image.LANCZOS);o.alpha_composite(q,(i*W+(W-q.width)//2,0))
save(o,'tr_tags',84,88);print('tag cell',W,H)
# four crows, every beak at the same place of its cell
def crows(f,n,P,K):
    im=Image.open(R+f+'.png').convert('RGBA');a=np.asarray(im).copy();L,_=ni.label(ni.binary_dilation(a[...,3]>24,iterations=3));o=Image.new('RGBA',(1024,1000))
    for i,(x,y) in enumerate(P):
        k=L[y-3:y+12,x:x+40].max();q=a.copy();q[...,3]=np.where(L==k,q[...,3],0);q=Image.fromarray(q,'RGBA').crop([round(v) for v in (x-215*K,y-435*K,x+605*K,y+366*K)]).resize((512,500),Image.LANCZOS);o.paste(q,((i%2)*512,(i//2)*500))
    save(o,n,84,88)
crows('birds','tr_birds',((260,544),(981,404),(365,892),(1036,839)),1)
# one floor of the ruin
im=Image.open(R+'roof.png').convert('RGBA');a=np.asarray(im).copy();a[...,3][a[...,3]<10]=0;im=Image.fromarray(a,'RGBA');im=im.crop(im.getbbox());s=1600/im.width;im=im.resize((1600,round(im.height*s)),Image.LANCZOS);save(im,'tr_roof',84,88);print('floor',im.height/im.width)

# ---------- the same pieces once the rogue AI is in them: every part lies exactly where it lies in the healthy picture
J=lambda f,n,q=80,w=1600,h=900:save(Image.open(R+f+'.png').convert('RGB').resize((w,h),Image.LANCZOS),n,q)
for f in ('shutter_X','gate_X'):save(lift(Image.open(R+f+'.png'),1.15).resize((1600,900),Image.LANCZOS),'tr_'+f,80)
J('cloth_X','tr_cloth_X');J('mist_X','tr_mist_X',80,1280,720)
for f in ('poster','poster_X','lift','lift_X'):save(lift(Image.open(R+f+'.png'),1.12 if 'lift' in f else 1).resize((1600,900),Image.LANCZOS),'tr_'+f,80)
crows('birds_X','tr_birds_X',((348,727),(1310,537),(490,1185),(1385,1107)),1.31)
im=Image.open(R+'tags_X.png').convert('RGBA');K=im.width/1872;o=Image.new('RGBA',(W*6,H))
for i,b in enumerate(B[:6]):q=im.crop([round(v*K) for v in b]).resize((round((b[2]-b[0])*H/h),round((b[3]-b[1])*H/h)),Image.LANCZOS);o.alpha_composite(q,(i*W+(W-q.width)//2,0))
save(o,'tr_tags_X',84,88)
im=Image.open(R+'roof_X.png').convert('RGBA');K=im.width/2336;im=im.crop([round(v*K) for v in (80,228,2266,936)]).resize((1600,518),Image.LANCZOS);save(im,'tr_roof_X',84,88)
# ---------- what only he can see
# the train: one car from gap to gap, without the tunnel around it
for f in ('train','train_X'):
    im=Image.open(R+f+'.png').convert('RGB');w_,h_=im.size;im=im.crop((round(w_*.0585),round(h_*.190),round(w_*.9425),round(h_*.822)));print('car',im.width/im.height);save(lift(im,1.15).resize((2048,round(2048*im.height/im.width)),Image.LANCZOS),'tr_'+f,80)
J('eyes','tr_eyes');J('veins','tr_veins')
# the mouth is a hole: through it he sees the dark, or the next place
im=Image.open(R+'maw.png').convert('RGB');a=np.asarray(im.convert('L')).astype('float32');Hh,Ww=a.shape;d=ni.gaussian_filter(a,3)<15;L,n=ni.label(d);r=L==L[int(Hh*.66),int(Ww*.495)];r=ni.binary_closing(np.pad(r,40),iterations=26)[40:-40,40:-40];r=ni.binary_fill_holes(r);al=(255*(1-ni.gaussian_filter(r.astype('float32'),2.2))).clip(0,255).astype('uint8');save(Image.merge('RGBA',(*im.split(),Image.fromarray(al))).resize((1600,900),Image.LANCZOS),'tr_maw',80,90)
ys,xs=np.where(r);print('mouth',round(xs.mean()/Ww,3),round(ys.mean()/Hh,3),round((xs.max()-xs.min())/Ww/2,3),round((ys.max()-ys.min())/Hh/2,3))
im=Image.open(R+'jaw.png').convert('RGBA');a=np.asarray(im).copy();a[...,3][a[...,3]<10]=0;save(Image.fromarray(a,'RGBA').resize((1600,904),Image.LANCZOS),'tr_jaw',82,88)
# six hands, the palm in the middle of its cell, the wrist fades away
im=Image.open(R+'hands.png').convert('RGBA');o=Image.new('RGBA',(1440,1040))
for i,b in enumerate(((124,34,700,810),(982,35,1514,811),(1788,33,2363,813),(128,853,673,1633),(998,855,1501,1632),(1721,870,2442,1625))):
    q=im.crop(b);q=q.resize((round(q.width*.66),round(q.height*.66)),Image.LANCZOS);z=np.asarray(q).copy().astype('float32');f=np.clip((z.shape[0]-np.arange(z.shape[0]))/(z.shape[0]*.24),0,1)[:,None];z[...,3]*=f;q=Image.fromarray(z.astype('uint8'),'RGBA');o.alpha_composite(q,((i%3)*480+(480-q.width)//2,(i//3)*520+(520-q.height)//2))
save(o,'tr_hands',84,88)

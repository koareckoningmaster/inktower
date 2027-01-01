# units.py [names]: turns the painted people and their machine ghosts into game figures.
# A ghost painted over its person keeps the person's measure and ground line, so both lie exactly over each other.
import sys,os,json,io,base64,numpy as np
from PIL import Image
from scipy import ndimage as nd
R='/home/claude/g/p/raw/';A='/home/claude/g/app/img/';only=set(sys.argv[1:])
META=json.load(open(A+'units.json'));MASK=json.load(open(A+'masks.json'))
AI='en_egg en_water en_tigerghost boss_jangsanbeom el_yeongno en_dark en_haetae el_gangcheori boss_imugi boss_gumiho en_rat boss_mukwang'.split()
H=lambda n:1000 if n.startswith('boss_') else 900 if n.startswith('el_') else 860
# ghosts with a shape of their own: size against the person's picture, and where their middle stands (in pictures of the person)
OWN={'g1_en_egg':(1.0,.0),'g1_boss_jangsanbeom':(1.0,.0),'g1_el_yeongno':(.98,.06)}
def clean(im):
    a=np.asarray(im)[...,3].astype('float32')/255;big=nd.binary_dilation(a>.5,iterations=3);lab,k=nd.label(big)
    if k>1:
        sz=nd.sum(np.ones_like(lab),lab,range(1,k+1));keep=np.isin(lab,[i+1 for i,s in enumerate(sz) if s>sz.max()*.0009]);a=np.where(keep|(nd.uniform_filter(a,9)>.4),a,0)
    a=np.where(a<.035,0,a);q=np.asarray(im).copy();q[...,3]=(a*255).astype('uint8');return Image.fromarray(q),a
def feet(a,b=.07):
    ys,xs=np.where(a>.35);y0,y1=ys.min(),ys.max()+1;band=a[int(y1-(y1-y0)*b):y1]>.5;bx=np.where(band.any(0))[0];return ((bx.min()+bx.max())/2 if len(bx) else (xs.min()+xs.max())/2),y1
def flutter(im,n):
    w,h=im.size;m=im.resize((max(8,round(w*200/max(w,h))),max(8,round(h*200/max(w,h)))),Image.LANCZOS);al=np.asarray(m)[...,3]/255.>.45;hh,ww=al.shape;r=max(3,round(min(hh,ww)*.052));yy,xx=np.mgrid[-r:r+1,-r:r+1];disc=(xx*xx+yy*yy)<=r*r
    core=nd.binary_opening(np.pad(al,r+2),disc)[r+2:-r-2,r+2:-r-2];d=nd.distance_transform_edt(~core)/(r*3.2);fl=np.clip(d,0,1)*al
    yn=np.linspace(0,1,hh)[:,None];gd=GD.get(n,.2);g=np.clip((1-yn)/gd,0,1)**(1.2 if gd<.25 else 2.2);fl=np.clip(fl*.85,0,1)*g
    # hard things do not flutter: gray, low color and bright edges mean steel
    fl=nd.maximum_filter(fl,3);fl=nd.gaussian_filter(fl,2.0);b=io.BytesIO();Image.fromarray((np.clip(fl,0,1)*255).astype('uint8')).save(b,'PNG',optimize=True);return base64.b64encode(b.getvalue()).decode()
GD={'el_dog':.62,'el_bulgasari':.5,'boss_jangsanbeom':.3,'en_water':.35,'g1_en_water':.35,'g2_en_water':.35,'g1_boss_jangsanbeom':.35,'g2_boss_jangsanbeom':.3,'g1_el_yeongno':.4}
def save(im,a,box,sc,name,foot,base):
    x0,y0,x1,y1=box;im=im.crop(box);w,h=im.size;W,HH=round(w*sc),round(h*sc);im.resize((W,HH),Image.LANCZOS).save(A+f'u/{name}.webp',quality=88,method=6,alpha_quality=92)
    META[name]=[W,HH,round((foot-x0)*sc),round((y1-base)*sc),round(sc*1000)/1000];MASK[name]=flutter(im,name);print(name,META[name],os.path.getsize(A+f'u/{name}.webp')//1024,'KB')
def box(a,p=12):
    ys,xs=np.where(a>.12);return max(0,xs.min()-p),max(0,ys.min()-p),min(a.shape[1],xs.max()+1+p),min(a.shape[0],ys.max()+1+p)
def person(n,src):
    im,a=clean(Image.open(src).convert('RGBA'));foot,base=feet(a);b=box(a);w,h=b[2]-b[0],b[3]-b[1];sc=min(1,H(n)/h) if not w>h*1.25 else min(1,1180/w);save(im,a,b,sc,n,foot,base);return foot,base,sc,im.size,h
if __name__=='__main__':
    for f in sorted(os.listdir(R+'real')):
        n=f[:-4]
        if only and n not in only:continue
        foot,base,sc,size,h=person(n,R+'real/'+f)
        if n=='hero_idle': # the implant takes him over: painted on a larger sheet of the same picture
            for k,s_ in ((1,''),(2,'_b')):
                g=f'g{k}_{n}';im,a=clean(Image.open(R+f'ghost/{n}{s_}.png').convert('RGBA'));ph=im.size[0]/size[0];save(im,a,box(a),sc/ph,g,foot*ph,base*ph);META[g].append(round(sc*1000)/1000)
        if n in AI:
            for k,s in ((1,''),(2,'_b')):
                g=f'g{k}_{n}';im,a=clean(Image.open(R+f'ghost/{n}{s}.png').convert('RGBA'));b=box(a)
                if g in OWN:
                    # its own shape: stands on the same ground, middle over the person's middle
                    q,dx=OWN[g];f2,b2=feet(a);cx=(b[0]+b[2])/2;ph=im.size[0]/size[0];ks=sc*q/ph if im.size!=size else sc*q;save(im,a,b,ks,g,(f2 if n=='en_egg' else cx)+dx*h,b2);META[g][4]=round(ks*1000)/1000;META[g].append(round(sc*1000)/1000)
                else:save(im,a,b,sc,g,foot,base)
    json.dump(META,open(A+'units.json','w'),separators=(',',':'));json.dump(MASK,open(A+'masks.json','w'),separators=(',',':'))

# last.py : the last form of the last boss. Every picture is laid over the one the user chose (f_2): a scale and a shift, measured on the sword of the old man who kneels below.
# writes img/u/*.webp, img/ev/last_c*.webp and the lines in units.json and masks.json
import sys,json,os,numpy as np,cv2
from PIL import Image,ImageDraw
from scipy import ndimage as nd
sys.path.insert(0,'/home/claude/g/p/tools')
import units as U
R='/home/claude/g/p/raw/mirror/';A=U.A
AX,AY=1040,1950 # the point that stands on the ground, in the chosen picture
# name: (picture, scale, shift x, shift y, height or width limit in px)
I=(1,0,0)
P={'boss_last':('f_2',*I,1150),'boss_last_windup':('L_rear',1.035,43.9,-72.9,1060),'boss_last_attack':('L_strike',1.0255,-669,349,1000),'boss_last_hurt':('L_hurt',*I,960),
'm1_boss_last':('L_hv1',*I,1000),'m2_boss_last':('L_hv3',*I,1000),'m3_boss_last':('L_hv4',*I,1000),'m4_boss_last':('L_hv5',*I,1000),'m5_boss_last':('L_hv6',*I,1000),
'm1_boss_last_windup':('L_rear1',1.035,43.9,-72.9,940),'m2_boss_last_windup':('L_rear5',1.035,43.9,-72.9,940),'m1_boss_last_attack':('L_strike1',1.0255,-669,349,900),'m2_boss_last_attack':('L_strike4',1.0255,-669,349,900),
'boss_last_k1':('L_k1',.3687,681.2,1241.8,980),'boss_last_k1h':('L_k1h',.3687,681.2,1241.8,980),'boss_last_k2':('L_k2',.526,641.4,943.5,980),'boss_last_k3':('L_k3',.698,330,605,980),'boss_last_k4':('L_k4',.982,122.7,138,900),'boss_last_k5':('L_k5',*I,980)}
def rgba(f):return np.asarray(Image.open(R+f+'.png').convert('RGBA')).copy()
F3=None
def wipe(f,a):
    """the pale smear above the far wing"""
    global F3
    if f in('f_2','L_hv1','L_hv5'):
        if F3 is None:F3=nd.binary_dilation(rgba('f_3')[...,3]>40,iterations=2)
        b=a[430:545,230:640,3];a[430:545,230:640,3]=np.where(F3[430:545,230:640],b,0)
    if f in('L_rear','L_rear1','L_rear5'):
        k=.839;q=[(40,60),(236,60),(245,108),(300,112),(345,150),(388,172),(290,134),(200,117),(140,121),(112,140),(98,170),(40,170)];m=Image.new('L',(a.shape[1],a.shape[0]),0);ImageDraw.Draw(m).polygon([(380+x*k,560+y*.84) for x,y in q],fill=255);m=np.asarray(m)>0
        c=a[...,:3].astype('float32')/255;lum=c.mean(2);hit=m&((lum>.52)|(a[...,3]<200));hit=nd.binary_dilation(hit,iterations=3)&m;a[...,3]=np.where(hit,0,a[...,3])
    return a
def coat(a,k=1.):
    """the red of the coat as dark as the hero wears it: oxblood, never wet red"""
    h=cv2.cvtColor(a[...,:3],cv2.COLOR_RGB2HSV).astype('float32');H,S,V=h[...,0],h[...,1]/255,h[...,2];red=np.clip(1-np.minimum(np.abs(H),np.abs(H-180))/11,0,1)*np.clip((S-.38)/.25,0,1);red=cv2.GaussianBlur(red,(0,0),1.2)
    h[...,0]=(H-3.5*red)%180;h[...,1]=np.clip(h[...,1]*(1-.07*red),0,255);h[...,2]=V*(1-.27*k*red);a[...,:3]=cv2.cvtColor(h.astype('uint8'),cv2.COLOR_HSV2RGB);return a
def outline(a,b):
    """the few pixels between two outlines that should be the same: b is moved onto a"""
    k=4;x=(a[::k,::k,3]>128).astype('float32');y=(b[::k,::k,3]>128).astype('float32');r=None
    for dy in range(-7,8):
        for dx in range(-7,8):
            q=np.roll(np.roll(y,dy,0),dx,1);v=(q*x).sum()/np.maximum(q,x).sum()
            if r is None or v>r[0]:r=(v,dx*k,dy*k)
    return r
def clean(a):
    im,al=U.clean(Image.fromarray(a));return np.asarray(im).copy(),al
ref={}
only=set(sys.argv[1:])
for n,(f,s,tx,ty,lim) in P.items():
    if only and n not in only:continue
    a=wipe(f,rgba(f))
    if n[0]=='m' or n.endswith('h'):a=coat(a,1.55 if f=='L_hv6' else 1.)
    a,al=clean(a);note=''
    if n[0]=='m' or n.endswith('k1h'):
        b='L_k1' if n.endswith('k1h') else 'f_2' if n.count('_')==2 else P[n[3:]][0]
        if b not in ref:ref[b]=clean(wipe(b,rgba(b)))[0]
        v,dx,dy=outline(ref[b],a);tx+=dx*s;ty+=dy*s;note='fits %.3f, moved %d %d'%(v,dx,dy)
    x0,y0,x1,y1=U.box(al,8);w,h=x1-x0,y1-y0;r=min(1,lim/h);im=Image.fromarray(a).crop((x0,y0,x1,y1));W,H=round(w*r),round(h*r)
    im.resize((W,H),Image.LANCZOS).save(A+f'u/{n}.webp',quality=86,method=6,alpha_quality=92);fx=((AX-tx)/s-x0)*r;pb=(y1-(AY-ty)/s)*r
    U.META[n]=[W,H,round(fx),round(pb),round(r/s*1000)/1000];U.MASK[n]=U.flutter(im,n);print(n,U.META[n],os.path.getsize(A+f'u/{n}.webp')//1024,'KB',note)
json.dump(U.META,open(A+'units.json','w'),separators=(',',':'));json.dump(U.MASK,open(A+'masks.json','w'),separators=(',',':'))
if not only or 'shots' in only:
    for c in('c1','c1h','c2','c3','c4','c5'):
        im=Image.open(R+f'L_{c}.png').convert('RGB').resize((1440,813),Image.LANCZOS);im.save(A+f'ev/last_{c}.webp',quality=82,method=6);print(c,os.path.getsize(A+f'ev/last_{c}.webp')//1024,'KB')

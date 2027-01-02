# keys.py [clip ...] : six key drawings -> one move sheet for the game (img/a/<clip>.webp, for the machine ghosts also img/a/g_<clip>.webp) and its line in data/anim.json
import sys,os,json,numpy as np,cv2
from PIL import Image
sys.path.insert(0,'/home/claude/g/anim')
from core import core
R='/home/claude/g/p/raw/';A='/home/claude/g/app/';U=json.load(open(A+'img/units.json'))
# how a move is played. t: how long each drawing stays, s: the blow begins, hit: it lands, re: the next blow begins, c: the way back, p: the height of a power move, air: drawings off the ground, m: what keeps still (b back foot, c middle of the feet, m the body)
ONE=dict(t=[45,200,55,170,140,110],s=2,hit=[3],c=4);DBL=dict(t=[45,170,110,100,150,120],s=2,hit=[2,4],re=[3],c=5);TWO=dict(t=[45,180,90,120,150,120],s=2,hit=[2,3],re=[3],c=4)
CAST=dict(t=[60,170,190,430,180,130],p=3,c=4);DIE=dict(t=[140,170,190,150,190,700],m='bbbmmm')
P={'atk':ONE,'atk2':ONE,'cast':CAST,'die':DIE}
S={'en_wisp_atk':dict(ONE,air={i:.30 for i in range(6)},m='mmmmmm'),'en_wisp_cast':dict(CAST,air={i:.30 for i in range(6)},m='mmmmmm'),'en_wisp_die':dict(DIE,air={0:.30,1:.24,2:.12},m='mmmmmm'),
'en_shoe_run':dict(t=[110,110,90,90,90],n=5,s=2,p=2,m='mmmmm'),'el_dog_atk':dict(ONE,air={2:.12},m='bbmmmb'),'el_dog_atk2':dict(t=[45,150,90,110,110,130],s=2,hit=[2,5],re=[4]),
'el_wrestler_atk':dict(t=[45,150,150,230,150,190],s=2,hit=[4],c=5),'el_wrestler_atk2':DBL,'boss_jangsanbeom_atk':dict(ONE,air={2:.16},m='bbmmbb'),'boss_jangsanbeom_atk2':DBL,'boss_imugi_atk2':dict(DBL,hit=[2,3,4],re=[3,4]),
'en_bride_atk':DBL,'en_rat_atk':TWO,'el_exec_atk2':DBL,'el_exec_atk':dict(t=[45,330,55,230,170,120],s=2,hit=[3],c=5),'boss_jeongisu_atk':DBL,'boss_jeongisu_atk2':dict(t=[45,190,260,150,240,150],s=3,hit=[4],c=5,air={3:.14}),
'boss_gumiho_atk':dict(ONE,r1=2),'en_lady_atk':dict(t=[45,170,120,120,160,120],s=2,hit=[2,3,4],re=[3,4],c=5),'en_painter_atk':DBL,'el_bulgasari_atk':dict(ONE,air={2:.05},m='bbmmbb'),'el_bulgasari_atk2':dict(t=[45,150,90,110,110,130],s=2,hit=[2,5],re=[4]),
'el_gangcheori_atk':dict(t=[45,150,90,420,170,140],s=2,hit=[3],c=4),'el_gangcheori_atk2':DBL,'boss_mukwang_atk':TWO,'boss_mukwang_atk2':dict(t=[45,320,60,240,180,140],s=2,hit=[3],c=4),'en_bell_cast':dict(t=[60,170,220,330,190,140],p=3,c=4),
'hero_atk':dict(t=[25,95,45,130,95,85],s=2,hit=[3],c=4),'hero_atk2':dict(t=[25,95,60,110,95,85],s=2,hit=[2],c=4,air={2:.10},m='bbmbbb'),'hero_atk3':dict(t=[25,170,60,190,120,95],s=2,hit=[3],c=4,air={1:.30,2:.20},m='bmmbbb'),
'hero_stab':dict(t=[25,90,45,140,90,80],s=2,hit=[3],c=4),'hero_spin':dict(t=[25,85,75,130,110,90],s=2,hit=[3],c=4,m='bcccbb'),'hero_throw':dict(t=[25,60,85,130,90,80],s=2,hit=[3],c=4),'hero_ink':dict(t=[25,80,90,240,110,90],s=2,hit=[3],c=4),
'hero_guard':dict(t=[25,60,120,170,100,80],p=2,c=4),'hero_dodge':dict(t=[25,90,170,100,100,80],p=2,c=3,m='bbmbbb'),'hero_focus':dict(t=[40,120,190,330,150,110],p=3,c=4,m='bccccb'),'hero_win':dict(t=[90,260,280,460,520,600],p=5,m='bbbbbb'),'hero_die':dict(t=[150,220,420,260,260,900],m='bbbmmm')}
# drawings that came out a little too large or too small against the others
FIX=json.load(open('/home/claude/g/p/tools/fix.json')) if os.path.exists('/home/claude/g/p/tools/fix.json') else {}
OWN={'boss_jangsanbeom':1.0,'el_yeongno':.98}
AI='en_egg en_water en_tigerghost boss_jangsanbeom el_yeongno en_dark en_haetae el_gangcheori boss_imugi boss_gumiho en_rat boss_mukwang'.split()
def load(f):return np.asarray(Image.open(f).convert('RGBA')).copy()
def tidy(a,unit):
    """soft smears, breath and ground shadows that the painter left"""
    al=a[...,3].astype('float32')/255
    if unit!='en_rat':
        near=cv2.dilate((al>.72).astype('uint8'),np.ones((13,13),'uint8'));al=np.where(near>0,al,0)
    s=(al>.4).astype('uint8');n,lab,st,ce=cv2.connectedComponentsWithStats(cv2.dilate(s,np.ones((5,5),'uint8')),connectivity=8);big=st[1:,4].max();hsv=cv2.cvtColor(a[...,:3],cv2.COLOR_RGB2HSV);drop=np.zeros(n,bool)
    for i in range(1,n):
        x,y,w,h,q=st[i]
        if q<big*.0011:drop[i]=1;continue
        if q<big*.05:
            m=lab[y:y+h,x:x+w]==i;v=al[y:y+h,x:x+w][m];z=hsv[y:y+h,x:x+w][m]
            if v.mean()<.62 and z[:,1].mean()<60:drop[i]=1
            if h<w*.09 and z[:,2].mean()<90:drop[i]=1
    al=np.where(drop[lab],0,al);a[...,3]=(al*255).astype('uint8');return a
def split(a,n=6):
    """which pixels belong to which drawing"""
    H,W=a.shape[:2];s=(a[...,3]>90).astype('uint8');k,lab,st,ce=cv2.connectedComponentsWithStats(cv2.dilate(s,np.ones((7,7),'uint8')),connectivity=8);main=[None]*6
    for i in range(1,k):
        c=min(2,int(ce[i][0]/(W/3)))+3*min(1,int(ce[i][1]/(H/2)))
        if main[c] is None or st[i,4]>st[main[c],4]:main[c]=i
    own=np.zeros(k,int);own[0]=-1
    for i in range(1,k):
        x,y,w,h,q=st[i];b=None
        for c,m in enumerate(main):
            if m is None:continue
            X,Y,Wm,Hm,_=st[m];d=max(0,X-(x+w),x-(X+Wm))+1.6*max(0,Y-(y+h),y-(Y+Hm))+.002*abs(X+Wm/2-x-w/2)
            if b is None or d<b[0]:b=(d,c)
        own[i]=b[1]
    return own[lab]
def bbox(m):
    ys,xs=np.where(m);return xs.min(),ys.min(),xs.max()+1,ys.max()+1
def feet(m,h,right):
    """middle of the feet, and the foot that stays behind"""
    ys,xs=np.where(m);y1=ys.max()+1;b=xs[ys>=y1-.085*h];l,r=np.percentile(b,2),np.percentile(b,98);return (l+r)/2,(l if right else r),y1
def ref(unit):
    f=R+('real/'+unit+'.png' if unit!='hero' else 'real/hero_idle.png');a=load(f);m=a[...,3]>128;b=bbox(m);return b[3]-b[1],int(m.sum()),a
def shift(hm,gm):
    """how far the painted ghost lies beside its person"""
    k=2;a=cv2.GaussianBlur(hm[::k,::k].astype('float32'),(0,0),2);b=cv2.GaussianBlur(gm[::k,::k].astype('float32'),(0,0),2);M=18;t=b[M:-M,M:-M];q=cv2.matchTemplate(a,t,cv2.TM_CCORR);_,_,_,p=cv2.minMaxLoc(q);return (p[0]-M)*k,(p[1]-M)*k
def pack(rs,W):
    x=y=h=0;o=[]
    for w,hh in rs:
        if x+w>W and x:x=0;y+=h+3;h=0
        o.append((x,y));x+=w+3;h=max(h,hh)
    return o,max(a[0]+r[0] for a,r in zip(o,rs)),y+h
def build(clip,quiet=0):
    unit,mv=clip.rsplit('_',1);right=unit=='hero';d=dict(S.get(clip,P.get(mv,ONE)));N=d.pop('n',6);air=d.pop('air',{});mode=d.pop('m','bbbbbb');T=d.pop('t');um=U['hero_idle' if right else unit];hr,ar,_=ref(unit)
    a=tidy(load(R+f'anim/{clip}.png'),unit);own=split(a);solid=a[...,3]>128;B=[bbox((own==i)&solid) for i in range(N)];m0=(own==0)&solid;h0=B[0][3]-B[0][1]
    r=np.sqrt(m0.sum()/ar) if (right or mv in('die','run')) else h0/hr;r*=FIX.get(clip,1);b=um[1]/um[4]*r
    # the layers painted on the same drawings: g_ the machine, m_ the last boss with the look of the hero
    LAY={}
    for tag in 'gm':
        gf=R+f'anim/{clip}_{tag}.png'
        if not(unit in AI and mv!='die' and unit not in OWN and os.path.exists(gf)):continue
        G=load(gf);gs=G[...,3].astype('float32')/255;G[...,3]=np.where(gs<.04,0,G[...,3]);gown=split(G);O=np.zeros_like(G)
        for i in range(N):
            hm=(own==i)&solid;gm=(gown==i)&(G[...,3]>128);dx,dy=shift(hm,gm);M=np.float32([[1,0,dx],[0,1,dy]]);q=G.copy();q[gown!=i]=0;q=q.astype('float32');q[...,:3]*=q[...,3:]/255;q=cv2.warpAffine(q,M,(G.shape[1],G.shape[0]));w=q[...,3:]>O[...,3:];O=np.where(w,np.dstack([np.clip(q[...,:3]*255/np.maximum(q[...,3:],1),0,255),q[...,3]]).astype('uint8'),O)
            gm2=q[...,3]>40
            if gm2.any():bb=bbox(gm2);B[i]=(min(B[i][0],bb[0]),min(B[i][1],bb[1]),max(B[i][2],bb[2]),max(B[i][3],bb[3]))
        LAY[tag]=(O,split(O))
    gf=R+f'anim/{clip}_g.png'
    F=[];rects=[];a1,k1,_=feet(m0,b,right);x1=np.where(m0)[1].mean()
    for i in range(N):
        m=(own==i)&solid;c,k,y1=feet(m,b,right);w=mode[i] if i<len(mode) else 'b';ax=c if w=='c' else np.where(m)[1].mean()-(x1-a1) if w=='m' else k-(k1-a1);p=5;x0,y0,xx,yy=B[i];x0=max(0,x0-p);y0=max(0,y0-p);xx=min(a.shape[1],xx+p);yy=min(a.shape[0],yy+p);lift=air.get(i,0)*b;gy=y1+lift
        F.append([0,0,int(xx-x0),int(yy-y0),round(float(x0-ax)),round(float(yy-gy)),T[i]]+core(np.where(m,a[...,3]/255.,0)[y0:yy,x0:xx],ax-x0,gy-y0,b));rects.append((x0,y0,xx,yy))
    best=None
    for W in range(1100,2700,60):
        if W<max(f[2] for f in F):continue
        o,w,h=pack([(f[2],f[3]) for f in F],W)
        if h<=2700 and (best is None or w*h<best[0]):best=(w*h,o,w,h)
    _,o,W,Hh=best
    def sheet(src,ow,name):
        O=np.zeros((Hh,W,4),'uint8')
        for f,(x,y),(x0,y0,xx,yy),i in zip(F,o,rects,range(N)):
            q=src[y0:yy,x0:xx].copy();q[(ow[y0:yy,x0:xx]!=i)&(ow[y0:yy,x0:xx]>=0)]=0;O[y:y+f[3],x:x+f[2]]=q;f[0],f[1]=int(x),int(y)
        Image.fromarray(O).save(A+f'img/a/{name}.webp',quality=86,method=5,alpha_quality=90);return os.path.getsize(A+f'img/a/{name}.webp')//1024
    kb=[sheet(a,own,clip)];J=dict(sw=int(W),sh=int(Hh),b=round(float(b),1),f=F,k=1,**d)
    for tag,(G,gmask) in LAY.items():kb.append(sheet(G,gmask,f'{tag}_{clip}'));J[tag]=1
    if 'g' not in LAY and unit in OWN and mv!='die' and os.path.exists(gf):J['g']=other(clip,unit,um,N,T,air);kb.append('own')
    if not quiet:print(clip,'r',round(float(r),3),'b',J['b'],(W,Hh),kb)
    return J
def other(clip,unit,um,N,T,air):
    """a ghost with a body of its own: its own drawings, played at the same time as the person's"""
    g=load(R+f'ghost/{unit}.png');gm=g[...,3]>128;gb=bbox(gm);hs=Image.open(R+f'real/{unit}.png').size;ph=g.shape[1]/hs[0];Fk=OWN[unit]/ph
    a=tidy(load(R+f'anim/{clip}_g.png'),'en_rat');own=split(a);s=a[...,3]>128;B=[bbox((own==i)&(a[...,3]>40)) for i in range(N)];b0=bbox((own==0)&s);r=(b0[2]-b0[0])/(gb[2]-gb[0]);b=um[1]/um[4]*r/Fk;F=[];rc=[];gx=(b0[0]+b0[2])/2
    for i in range(N):
        m=(own==i)&s;q=bbox(m);p=5;x0,y0,xx,yy=B[i];x0=max(0,x0-p);y0=max(0,y0-p);xx=min(a.shape[1],xx+p);yy=min(a.shape[0],yy+p);ax=q[2]-(b0[2]-gx);gy=q[3]+air.get(i,0)*b;F.append([0,0,int(xx-x0),int(yy-y0),round(float(x0-ax)),round(float(yy-gy)),T[i]]);rc.append((x0,y0,xx,yy))
    best=None
    for W in range(1100,2700,60):
        if W<max(f[2] for f in F):continue
        o,w,h=pack([(f[2],f[3]) for f in F],W)
        if h<=2700 and (best is None or w*h<best[0]):best=(w*h,o,w,h)
    _,o,W,Hh=best;O=np.zeros((Hh,W,4),'uint8')
    for f,(x,y),(x0,y0,xx,yy),i in zip(F,o,rc,range(N)):
        q=a[y0:yy,x0:xx].copy();q[(own[y0:yy,x0:xx]!=i)&(own[y0:yy,x0:xx]>=0)]=0;O[y:y+f[3],x:x+f[2]]=q;f[0],f[1]=int(x),int(y)
    Image.fromarray(O).save(A+f'img/a/g_{clip}.webp',quality=86,method=5,alpha_quality=90);return dict(sw=int(W),sh=int(Hh),b=round(float(b),1),f=F)
if __name__=='__main__':
    L=sys.argv[1:] or sorted(f[:-4] for f in os.listdir(R+'anim') if f.endswith('.png') and not f.endswith('_g.png'));p=A+'data/anim.json';new='--new' in L;L=[x for x in L if x!='--new'] or sorted(f[:-4] for f in os.listdir(R+'anim') if f.endswith('.png') and not f.endswith('_g.png'))
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(2) as x:out=dict(zip(L,x.map(build,L)))
    J={} if new else json.load(open(p));J.update(out);json.dump(J,open(p,'w'),separators=(',',':'));print(len(J),'clips')

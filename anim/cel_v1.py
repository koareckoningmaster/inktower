# cel.py: turns a finished clip into drawn frames for the game.
#   python3 cel.py clip [clip ...]     (no names: every clip in v/ that is in clips.json)
# 1 takes the green away  2 chooses the frames that matter and how long each one stays  3 gives the figure its own color and the cut-paper edge, exactly like the stills
# 4 packs the frames into one picture  -> ../app/img/a/<clip>.webp and out/<clip>.json (joined by celjoin.py)
import sys,os,json,numpy as np
sys.path.insert(0,'/home/claude/g/anim');sys.path.insert(0,'/home/claude/g/gpt')
from PIL import Image
from scipy import ndimage as nd
import cv2
cv2.setNumThreads(1)
from cut import frames
import tint,wisp
G='/home/claude/g/';A=G+'app/img/a/';C={c['id']:c for c in json.load(open(G+'anim/clips.json'))};LAY=json.load(open(G+'anim/layout.json'))
MK=json.load(open(G+'anim/marks.json')) if os.path.exists(G+'anim/marks.json') else {}
UH={'en_wisp':215,'en_egg':318,'en_water':300,'en_post':392,'en_shoe':262,'en_scare':352,'el_dog':318,'el_wrestler':408,'boss_jangsanbeom':420,'boss_imugi':440,'en_bride':322,'en_noble':338,'en_sack':330,'en_dark':430,'en_tigerghost':342,'en_rat':306,'el_exec':408,'el_yeongno':372,'boss_jeongisu':436,'boss_gumiho':462,'en_soldier':334,'en_historian':352,'en_lady':342,'en_bell':396,'en_haetae':330,'en_painter':344,'el_bulgasari':410,'el_gangcheori':410,'boss_mukwang':500,'hero_idle':350}
def BD(u):
    """height of the standing body in the finished frames: as tall as it is ever shown on a full HD screen"""
    return min(372,max(224,UH[u]*.96))
FIRE={'el_gangcheori_atk','el_gangcheori_atk2','el_gangcheori_cast','el_gangcheori_die','boss_gumiho_atk2','en_lady_cast','en_lady_die','en_post_cast','en_wisp_atk','en_wisp_cast','en_wisp_die'}
def ss(x,a,b):
    t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
def key(a,fire):
    """green away. returns color, solid alpha, glow alpha"""
    a=a.astype('float32');r,g,b=a[...,0],a[...,1],a[...,2]
    e=np.concatenate([a[:14].reshape(-1,3),a[:,:10].reshape(-1,3),a[:,-10:].reshape(-1,3)]);gr=e[(e[:,1]>120)&(e[:,0]<60)];bg=np.median(gr if len(gr)>200 else e,0);ref=bg[1]-max(bg[0],bg[2])
    ex=g-np.maximum(r,b);al=1-np.clip((ex-ref*.07)/(ref*.74),0,1);glow=np.zeros_like(al)
    if fire:
        # light that shines over the green: warm, no blue in it, not white hot
        warm=(b<.66*g)&(r<238)&(g>.5*r);t=1-np.clip((g-.55*r)/bg[1],0,1);h=warm&(t<al);al2=np.where(h,t,al);glow=np.where(h&(al2<.97),al2,0);al=al2
    k=np.clip(al,.05,1)[...,None];c=np.clip((a-(1-al)[...,None]*bg)/k,0,255)
    lim=(np.maximum(c[...,0],c[...,2])*1.0+1) if not fire else np.where(c[...,0]>c[...,2]+25,c[...,0]*.97,np.maximum(c[...,0],c[...,2])+1);c[...,1]=np.minimum(c[...,1],lim)
    al=np.where(al<.07,0,al);return c,al,glow
def clean(al,keep):
    """dust, and what the video service left behind"""
    s=(al>.5).astype('uint8');n,lab,st,_=cv2.connectedComponentsWithStats(cv2.dilate(s,np.ones((5,5),'uint8')),connectivity=8)
    small=np.zeros(n,bool);small[1:]=st[1:,4]<46;al=np.where(small[lab],0,al)
    if keep=='body' and n>2: # only the figure itself, without what it throws: the game throws that
        big=1+int(np.argmax(st[1:,4]));al=np.where((lab==big)|(lab==0),al,0)
    return al
def finish(c,al,glow,unit,k,fire,fade):
    """same treatment as the stills: own accent color, lifted darks, bright cut edge. k: size of this frame against the still"""
    hero=unit.startswith('hero');col=tint.COL['red'] if hero else tint.COL[tint.FC[unit]];a=c
    if unit=='en_wisp':
        r,g,bl=a[...,0],a[...,1],a[...,2];mx=np.maximum(g,bl);m=nd.gaussian_filter(np.clip(((r-mx)/255-.05)/.15,0,1),.6)[...,None];cc=np.array(col,float)[None,None];a=a*(1-m)+np.clip(cc*r[...,None]*1.22+mx[...,None]*.42*(1-cc*.4),0,255)*m
    elif hero:m=tint.redmask(a)[...,None];a=np.clip(a*(1-m)+a*np.array([1.22,.95,.98])[None,None]*m,0,255)
    elif fire and unit=='boss_gumiho': # fox fire burns in her own color
        r,g,bl=a[...,0],a[...,1],a[...,2];w=(ss(r-bl,30,90)*ss(g-bl,8,50))[...,None];hot=ss(g,120,235)[...,None];cc=np.array(col,float)[None,None]*255;f=(cc*.95+20)*(1-hot)+np.array([255,232,240.])*hot;a=tint.recolor(a,col,1,1.18);a=a*(1-w)+f*(r[...,None]/255)*w
    elif fire:
        w=ss(a[...,1]-a[...,2],14,60)[...,None];b2=tint.recolor(a,col,1,1.18);a=b2*(1-w)+a*w
    else:a=tint.recolor(a,col,1,1.18)
    if unit=='en_wisp':a=wisp.ice(a)
    x=a/255;x=np.clip(x*1.10+.012,0,1);x=x+(x-.5)*.10*np.clip(x*4,0,1);a=np.clip(x*255,0,255)
    solid=np.where(glow>0,0,al);hard=solid>.45;W=max(1.5,(5.2 if unit.startswith(('boss_','el_')) else 4.8)*k)
    d=cv2.distanceTransform((~hard).astype('uint8'),cv2.DIST_L2,5);rng=np.random.default_rng(7);wob=cv2.GaussianBlur(rng.standard_normal(al.shape).astype('float32'),(0,0),5);wob=wob/(np.abs(wob).max()+1e-6)*.8
    ed=np.clip(W+wob-d+.5,0,1);din=cv2.distanceTransform(hard.astype('uint8'),cv2.DIST_L2,5);inn=np.clip(1-(din-.3)/1.0,0,1)*hard
    pap=np.array([236,226,208],float)*.80+np.array(col,float)*255*.20
    if fire:ed=ed*(1-ss(cv2.GaussianBlur(glow.astype('float32'),(0,0),2),.05,.3)) # no paper edge where it glows
    ed=ed*ss(fade,.86,1) # no paper edge along the border of the film
    # loose drops and flecks get only a hint of the paper edge, or they would look like bubbles
    nl,lb,st,_=cv2.connectedComponentsWithStats(hard.astype('uint8'),connectivity=8)
    if nl>2:
        big=st[1:,4].max();f=np.ones(nl,'float32');f[1:]=np.clip((st[1:,4]-90)/(1500*(k/.45)**2),.16,1);f[1:][st[1:,4]>big*.5]=1;f[0]=0;w=f[lb];r=int(np.ceil(W))+2
        w=cv2.dilate(w,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1)));ed=ed*w;inn=inn*np.maximum(w,.2)
    out=np.maximum(al,ed);kk=np.clip(al,0,1)[...,None]*(1-inn[...,None]*.5);kk=np.where(glow[...,None]>0,1,kk);rgb=a*kk+pap[None,None]*(1-kk);return np.clip(rgb,0,255),np.clip(out,0,1)
def lead(al,side):
    """how far the figure reaches toward its target"""
    col=(al>.5).sum(0);xs=np.where(col>3)[0]
    if not len(xs):return None
    return xs[0] if side<0 else xs[-1]
def spread(d,a,b,n):
    """n frames from a (included) to b (not included), the same amount of movement between them"""
    if b<=a:return []
    n=max(1,min(n,b-a));w=d[a:b]+d[a:b].mean()*.25+1e-6;c=np.concatenate([[0],np.cumsum(w)[:-1]]);t=np.linspace(0,c[-1],n+1)[:-1] if n>1 else [0]
    o=sorted({a+int(np.argmin(np.abs(c-x))) for x in t});return o
def beat(P,ms):
    """shares the time of one phase between its frames: more for frames that stand for more of the film"""
    return [ms/len(P)]*len(P)
def plan(F,n,m,hero):
    """which frames stay and how long. Every move is cut into phases with their own speed: gather, strike, hold, way back"""
    s=F[:,::4,::4].astype('int16');d=np.abs(np.diff(s,axis=0)).mean((1,2,3));d=np.concatenate([d,[d[-1]]]);boss=n.startswith('boss_');P=[];D=[];J={}
    def ph(a,b,k,ms):
        q=spread(d,a,b,k);P.extend(q);D.extend(beat(q,ms));return q
    if 'h' in m:
        a,s0,h,c,b=m['a'],m['s'],m['h'],m['c'],m['b'];r=m.get('r',[])
        T=dict(g=(3,95),k=(4,125),z=(2,120),o=(4,210)) if hero else dict(g=(4,210),k=(6,min(330,max(140,(h[0]-s0)*33/1.8))),z=(3,190),o=(6,350))
        if n=='hero_atk3':T=dict(g=(3,110),k=(7,300),z=(3,170),o=(4,230))
        if n=='hero_spin':T=dict(g=(3,90),k=(5,170),z=(4,230),o=(4,210))
        if n in('hero_throw','hero_ink'):T=dict(g=(2,50),k=(3,85),z=(2,90),o=(3,170))
        ph(a,s0,*T['g']);J['s']=len(P);ph(s0,h[0],*T['k']);J['hit']=[len(P)]
        J['re']=[]
        for i,x in enumerate(h[1:]):
            q=h[i];ra=r[i] if i<len(r) else (q+x)//2;J['re'].append(None);ph(q,ra,3,120);J['re'][-1]=len(P);ph(ra,x,4,130);J['hit'].append(len(P))
        if len(h)==1 and r:J['r1']=min(range(len(P)),key=lambda k:abs(P[k]-r[0]))
        ph(h[-1],c,*T['z']);J['c']=len(P);ph(c,b,*T['o'])
    elif n.endswith('_die') or n.endswith('_run'):
        long=boss or m['b']>62;q=ph(m['a'],m['b'],18 if long else 14,1650 if long else 900 if n.endswith('_run') else 1000)
        if n=='hero_die':D[-1]=400
    else:
        a,p,c,b=m['a'],m['p'],m['c'],m['b'];T={'hero_guard':((4,130),(2,190),(3,140)),'hero_focus':((5,260),(5,360),(4,240)),'hero_dodge':((4,110),(3,170),(3,150)),'hero_win':((5,330),(9,850),(5,330))}.get(n,((7,350),(4,260),(5,290)))
        if boss:T=((8,420),(5,340),(5,320))
        ph(a,p,*T[0]);J['p']=len(P);ph(p,c,*T[1]);J['c']=len(P);ph(c,b,*T[2])
    return P,[int(round(x)) for x in D],J
def pack(R,W=2048,pad=3):
    """shelves, tall ones first"""
    o=sorted(range(len(R)),key=lambda i:-R[i][1]);best=None
    for WW in (1024,1280,1536,1792,2048):
        if max(r[0] for r in R)+2*pad>WW:continue
        x=y=h=0;pos={}
        for i in o:
            w,hh=R[i][0]+2*pad,R[i][1]+2*pad
            if x+w>WW:x=0;y+=h;h=0
            pos[i]=(x+pad,y+pad);x+=w;h=max(h,hh)
        H=y+h;s=WW*H*(1 if H<=2048 else 1.6)
        if best is None or s<best[0]:best=(s,WW,H,pos)
    return best[1:]
def tone(F0,n):
    """the video service deepens the shadows and lifts the lights a little. The first frame is the picture that was sent, so the figure's own tones tell how to undo it"""
    f=G+f'anim/start/{n}_a.png'
    if not os.path.exists(f):return None
    H,W=F0.shape[:2];st=np.asarray(Image.open(f).convert('RGB').resize((W,H),Image.LANCZOS));ca,aa,_=key(F0,False);cb,ab,_=key(st,False);m=(cv2.erode(((aa>.98)&(ab>.98)).astype('uint8'),np.ones((5,5),'uint8'))>0)
    if m.sum()<4000:return None
    q=np.concatenate([np.linspace(1,9,17),np.linspace(10,98,89),[98.8,99.4,99.8]]);v=np.arange(256.);u,i=np.unique(np.round(np.percentile(ca[m],q),1),return_inverse=True);y=np.percentile(cb[m],q);y=np.maximum.accumulate(np.array([y[i==k].mean() for k in range(len(u))]))
    t=np.interp(v,u,y,left=y[0],right=y[-1]);t=np.convolve(np.pad(t,8,'edge'),np.ones(17)/17,'valid');return np.clip(t,v-26,v+26)
LV=np.array([12,28,48,76,108,144,184,222,250.])
def greys(rgb,al,w):
    """the shade of ink, grey and bone at nine steps of light: how much green and blue there is for each red. None where there is too little of it"""
    m=cv2.erode((al>.97).astype('uint8'),np.ones((2*w+1,2*w+1),'uint8'))>0;c=rgb[m].astype('float32');mx=c.max(1);sat=(mx-c.min(1))/(mx+4);k=(sat<.36)&(c[:,2]<=c[:,0]+10);c=c[k];mx=mx[k]
    if len(c)<max(900,.10*m.sum()):return None
    R=[]
    for a,b in zip(np.r_[4,(LV[1:]+LV[:-1])/2],np.r_[(LV[1:]+LV[:-1])/2,256]):
        q=c[(mx>=a)&(mx<b)];R.append((q[:,1].mean()/max(1,q[:,0].mean()),q[:,2].mean()/max(1,q[:,0].mean())) if len(q)>60 else (np.nan,np.nan))
    R=np.array(R)
    for z in range(2):
        g=np.isfinite(R[:,z]);R[:,z]=np.interp(LV,LV[g],R[g,z]) if g.sum()>1 else np.nan
    return R if np.isfinite(R).all() else None
_ST={}
def stillshade(unit):
    if unit not in _ST:im=np.asarray(Image.open(G+f'app/img/u/{unit}.webp').convert('RGBA')).astype('float32');_ST[unit]=greys(im[...,:3],im[...,3]/255,6)
    return _ST[unit]
def shade(rgb,K):
    """gives ink, grey and bone the shade they have in the still. Cloth and light in the accent color stay as they are"""
    mx=rgb.max(-1);w=1-ss((mx-rgb.min(-1))/(mx+4),.30,.46);o=rgb.copy()
    for z in (0,1):o[...,z+1]=rgb[...,z+1]*(1+(np.interp(mx,LV,K[:,z])-1)*w)
    return np.clip(o,0,255)
def do(n,q=66):
    c=C[n];L=LAY[n];unit=c['unit'] if not c['unit'].startswith('hero') else 'hero_idle';hero=unit.startswith('hero');f=G+f'anim/v/{n}.mp4'
    F=frames(f);N,H,W=F.shape[:3];TN=tone(F[0],n);kind='atk' if '_atk' in n or n in('hero_stab','hero_spin','hero_throw','hero_ink') else 'die' if n.endswith('_die') else 'run' if n.endswith('_run') else 'cast'
    mk=dict(MK.get(n,{}));kx,ky=W/L['W'],H/L['H'];foot=(L['x']*kx,L['y']*ky);h0=L['h']*ky;z=BD(unit)/h0;fire=n in FIRE;P,D,TM=plan(F,n,mk,hero)
    U=json.load(open(G+'app/img/units.json'))[unit];still=U[1]/U[4]*1.0 # full-size body in the still
    area=0
    for i in P:
        t4=F[i][::4,::4].astype('int16');k0=(t4[...,1]-np.maximum(t4[...,0],t4[...,2]))<45;k0[:2]=0;k0[:,:2]=0;k0[:,-2:]=0;yy,xx=np.where(k0)
        if len(yy):area+=(yy.max()-yy.min()+4)*(xx.max()-xx.min()+4)*16
    LIM=4.0e6 if hero else 5.0e6;body=BD(unit);fit=(LIM/max(1,area))**.5/z
    if fit<1:body=max(215,body*fit);z=body/h0
    out=[];rect=[]
    # soft borders, so nothing ends in a straight cut
    bx=np.minimum(np.arange(W),np.arange(W)[::-1])/20.;by=np.minimum(np.arange(H)/20.,(np.arange(H)[::-1])/14.);SOFT={'en_lady_atk':110,'boss_jeongisu_atk':130,'el_gangcheori_atk':120,'boss_gumiho_atk2':150,'en_painter_atk':70,'en_wisp_atk':60,'en_historian_atk':70,'en_bell_cast':170,'en_lady_cast':50,'boss_mukwang_cast':90,'en_dark_cast':50,'boss_gumiho_cast':40}.get(n,24);bx=np.minimum(np.arange(W)/SOFT,np.arange(W)[::-1]/(SOFT if n.endswith('_cast') else 24.));fade=np.clip(np.minimum(bx[None,:],by[:,None]),0,1);fade=fade*fade*(3-2*fade);fd=cv2.resize(fade.astype('float32'),(round(W*z),round(H*z)),interpolation=cv2.INTER_LINEAR) if z!=1 else fade
    KS=[];FR=[];a0=stillshade(unit)
    for i in P:
        co,al,gl=key(F[i],fire);co=co if TN is None else np.interp(co,np.arange(256.),TN).astype('float32');al=clean(al,c.get('keep') or mk.get('keep'));gl=np.where(al>0,gl,0);al=al*fade;gl=gl*fade
        if n=='en_bell_cast': # the sound is lighter than the bell
            _,lb,st,_c=cv2.connectedComponentsWithStats((al>.4).astype('uint8'),connectivity=8);big=1+int(np.argmax(st[1:,4]));al=np.where((lb==big)|(al<=.4),al,al*.5)
        if z!=1:
            sz=(round(W*z),round(H*z));pm=cv2.resize(np.dstack([co*al[...,None],al]).astype('float32'),sz,interpolation=cv2.INTER_AREA if z<1 else cv2.INTER_CUBIC);al2=np.clip(pm[...,3],0,1);co=pm[...,:3]/np.maximum(al2,.02)[...,None];gl=cv2.resize(gl.astype('float32'),sz,interpolation=cv2.INTER_LINEAR);al=al2
        rgb,o=finish(np.clip(co,0,255),al,np.where(gl>.02,al,0),unit,body/U[1],fire,fd)
        # the green shine is strong in the first frame and fades, so every frame is measured by itself
        a1=greys(rgb,al,4) if a0 is not None else None;FR.append((rgb.astype('float32'),o));KS.append(None if a1 is None else np.clip(a0/a1,.80,1.16))
    KK=[k for k in KS if k is not None]
    for i,(rgb,o) in enumerate(FR):
        if len(KK)>=3:
            w=[(1 if i==j else .12 if KS[i] is not None else 1,k) for j,k in enumerate(KS) if k is not None and abs(i-j)<=(1 if KS[i] is not None else 4)] or [(1,KK[0])];rgb=shade(rgb,sum(a*k for a,k in w)/sum(a for a,_ in w))
        FR[i]=None
        ys,xs=np.where(o>.05)
        if len(ys)<30:out.append(None);rect.append((2,2,0,0));continue
        x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1;out.append(np.dstack([rgb,o*255])[y0:y1,x0:x1].astype('uint8'));rect.append((x1-x0,y1-y0,x0-foot[0]*z,y1-foot[1]*z))
    WW,HH,pos=pack(rect);S=Image.new('RGBA',(WW,HH),(0,0,0,0))
    for i,o in enumerate(out):
        if o is not None:S.paste(Image.fromarray(o,'RGBA'),pos[i])
    os.makedirs(A,exist_ok=True);S.save(A+n+'.webp',quality=q,method=6,alpha_quality=70,exact=False)
    J={'sw':int(WW),'sh':int(HH),'b':int(round(body)),'f':[[int(round(float(v))) for v in (pos[i][0],pos[i][1],rect[i][0],rect[i][1],rect[i][2],rect[i][3],D[i])] for i in range(len(P))],'src':[int(p) for p in P],**{k:v for k,v in TM.items() if v not in (None,[])}}
    json.dump(J,open(G+f'anim/out/{n}.json','w'));_=0;print(n,len(P),'frames',sum(D),'ms body',int(body),(WW,HH),round(WW*HH*4/1e6,1),'MB on the card',os.path.getsize(A+n+'.webp')//1000,'KB',P,flush=True);return S
if __name__=='__main__':
    ids=sys.argv[1:] or [c for c in C if os.path.exists(G+f'anim/v/{c}.mp4')]
    if len(ids)>2:
        import concurrent.futures as cf
        with cf.ProcessPoolExecutor(2) as ex:list(ex.map(do,ids))
    else:
        for i in ids:do(i)

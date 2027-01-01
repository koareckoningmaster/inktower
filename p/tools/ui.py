# ui.py : the painted interface of the unlit city -> app/img/ui. Every part exists in several states that share one and the same cut, so they can be swapped without a jump:
#   0 clean | 1 2 3 its own metal turns into mouths | a the face of the rogue AI | h hollow, black with a red and a cyan edge
import sys,os,json,numpy as np,cv2
from PIL import Image,ImageFilter
from scipy import ndimage as ni
sys.path.insert(0,os.path.dirname(__file__))
from key import key,crop,hue,lonely
from hollow import hollow
from mosh import diff
R='/home/claude/g/p/raw/';A='/home/claude/g/app/img/ui/';C={}
USED={'wood_A','wood_S','metal_A','metal_S','metal_P','nacre_A','nacre_S','nacre_P','paper_N','paper_A','curse_X'} # the card frames the game really shows
def src(f,**k):
    if f not in C:C[f]=key(Image.open(R+f+'.png'),**k)
    return C[f]
def put(im,n,q=86,bg=None):
    if bg:b=Image.new('RGB',im.size,bg);b.paste(im,(0,0),im);im=b
    im.save(A+n+'.webp',quality=q,method=6,alpha_quality=92);return im
def size(im,w=None,h=None):
    if w and h:return im.resize((w,h),Image.LANCZOS)
    if w:return im.resize((w,round(im.height*w/im.width)),Image.LANCZOS)
    return im.resize((round(im.width*h/im.height),h),Image.LANCZOS)
def part(n,f,b,h,**k):return put(size(lonely(crop(src(f,**k),b),900),h=h),n)
# ---------- health bar: clamp, rails, clamp. cut 2290 x 400, the clean frame is 238 high ----------
def bar():
    for n,f,y in (('hb0','ui5/bar_w',260),('hb1','ui5/bar_w',606),('hb2','ui5/bar_w',964),('hb3','ui5/bar_w',1361),('hbh1','ui5/bar_o',None),('hbh2','ui5/bar_o',None),('hbh3','ui5/bar_o',None)):
        if y is None:y={'hbh1':613,'hbh2':972,'hbh3':1366}[n]
        part(n,f,(100,y-200,2390,y+200),170)
# ---------- energy cell ----------
def cell():
    for n,f,x,y in (('en0','ui5/cell_w',521.5,524.5),('enz','ui5/cell_w',1528,524.5),('en1','ui5/cell_w',519.5,1525.5),('en2','ui5/cell_w',1524,1528),('enh1','ui5/cell_o',None,0),('enh2','ui5/cell_o',None,1),('enh3','ui5/cell_o',None,2),('enh4','ui5/cell_o',None,3)):
        if x is None:x,y=[(521.5,524.5),(1528,524.5),(519.5,1525.5),(1524,1528)][y]
        part(n,f,(x-490,y-490,x+490,y+490),400)
# ---------- card backs: painted 1 : 1.72, squeezed above and below the ring to 2 : 3 ----------
def backs():
    def squeeze(im):
        a=np.asarray(im).astype('float32');h,w=a.shape[:2];need=int(round(h-(1248-1092)));e=150;r=250;m=h//2;cut=(h-need)/2;L=m-r-e
        y=np.arange(need,dtype='float32');t=np.zeros_like(y);k=L/(L-cut);a1=e;a2=e+(L-cut);a3=a2+2*r;a4=a3+(L-cut)
        t=np.where(y<a1,y,np.where(y<a2,a1+(y-a1)*k,np.where(y<a3,y-a2+(m-r),np.where(y<a4,(m+r)+(y-a3)*k,y-a4+(h-e)))))
        X,Y=np.meshgrid(np.arange(w,dtype='float32'),t.astype('float32'));p=a.copy();p[...,:3]*=p[...,3:]/255;q=cv2.remap(p,X,Y,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT);q[...,:3]=np.where(q[...,3:]>0,q[...,:3]/np.maximum(q[...,3:],1)*255,0);return Image.fromarray(np.clip(q,0,255).astype('uint8'),'RGBA')
    L=[('cb0','ui5/back_w',0),('cb1','ui5/back_w',1),('cb2','ui5/back_w',2),('cba1','ui5/back_a',1),('cba2','ui5/back_a',2),('cbh1','ui5/back_o',0),('cbh2','ui5/back_o',1),('cbh3','ui5/back_o',2)]
    for n,f,i in L:
        im=src(f);a=np.asarray(im)[...,3]>60
        if f=='ui5/back_o':
            l,m=ni.label(ni.binary_closing(a,iterations=6));s=ni.find_objects(l);s=sorted([q for q in s if (q[0].stop-q[0].start)>800],key=lambda q:q[1].start);q=s[i];x0,x1,y0,y1=q[1].start,q[1].stop,q[0].start,q[0].stop;cx,cy=(x0+x1)/2,(y0+y1)/2
            if x1-x0<700 or i==0:cx={0:cx,1:cx,2:cx}[i]
        else:
            x0=[71,872,1636][i];cx=x0+(363.5 if i<2 else 0);cy=832
            if i==2:cx=2004 if f.endswith('_w') else None
            if cx is None:
                ys=np.where(a[:,1640:2480].any(1))[0];cx=2004
        b=(cx-363.5*1.10,cy-624-36,cx+363.5*1.10,cy+624+36);q=squeeze(crop(im,b));put(size(q,w=440),n,84)
# ---------- arrow sign ----------
def arrow():
    for n,f,y in (('ar0','ui5/arrow_w',256),('ar1','ui5/arrow_w',630),('ar2','ui5/arrow_w',1000),('ar3','ui5/arrow_w',1392),('arh1','ui5/arrow_o',None),('arh2','ui5/arrow_o',None),('arh3','ui5/arrow_o',None)):
        if y is None:y={'arh1':632,'arh2':1003,'arh3':1385}[n]
        im=part(n,f,(470,y-195,2060,y+195),200)
        if n in('ar0','ar1','ar3','arh2'):put(im.transpose(Image.FLIP_LEFT_RIGHT),n.replace('ar','al',1))
# ---------- steel beam over the whole width: left end, right end, and a middle that repeats without a seam ----------
def top():
    for n,f,y in (('tp0','ui5/top_w',89),('tp1','ui5/top_w',603),('tp2','ui5/top_w',1117),('tph1','ui5/top_o',None),('tph2','ui5/top_o',None)):
        if y is None:y={'tph1':603,'tph2':1117}[n]
        im=src(f);H=210;y0,y1=y-24,y+450;k=H/(y1-y0);l=size(crop(im,(118,y0,118+560,y1)),h=H);r=size(crop(im,(2372-560,y0,2372,y1)),h=H)
        m=size(crop(im,(700,y0,1790,y1)),h=H);t=Image.new('RGBA',(m.width*2,H));t.paste(m,(0,0));t.paste(m.transpose(Image.FLIP_LEFT_RIGHT),(m.width,0));
        for q,left in ((l,1),(r,0)): # the inner edge fades into the part that repeats
            z=np.asarray(q).copy();w=z.shape[1];g=np.clip((w-1-np.arange(w) if left else np.arange(w))/70,0,1);z[...,3]=(z[...,3]*g[None,:]).astype('uint8');put(Image.fromarray(z,'RGBA'),n+('l' if left else 'r'))
        put(t,n+'m')
# ---------- buttons, list rows, banners ----------
def btn():
    for n,f,y in (('bt0','ui5/btn_w',226),('bt1','ui5/btn_w',531),('bt2','ui5/btn_w',826),('bt3','ui5/btn_w',1120),('btw','ui5/btn_w',1438),('bth1','ui5/btn_o',None),('bth2','ui5/btn_o',None)):
        if y is None:y={'bth1':531,'bth2':1438}[n]
        part(n,f,(690,y-160,1778,y+160),160)
def row():
    for n,f,y in (('rw0','ui5/row_w',254),('rw1','ui5/row_w',615.5),('rw2','ui5/row_w',979),('rww','ui5/row_w',1366),('rwh1','ui5/row_o',None),('rwh2','ui5/row_o',None)):
        if y is None:
            a=np.asarray(src(f))[...,3]>60;l,m=ni.label(ni.binary_closing(a,iterations=5));s=sorted([q for q in ni.find_objects(l) if q[1].stop-q[1].start>1500],key=lambda q:q[0].start);q=s[{'rwh1':0,'rwh2':1}[n]];xs=a[:,112:500];ys=np.where(a[q[0].start:q[0].stop,120:420].any(1))[0]+q[0].start;y=(ys.min()+ys.max())/2
        part(n,f,(80,y-180,2430,y+180),150);q=lonely(crop(src(f),(1240,y-180,2430,y+180)),900);o=Image.new('RGBA',(2380,360));o.paste(q,(1190,0));o.paste(q.transpose(Image.FLIP_LEFT_RIGHT),(0,0));put(size(o,h=150),n.replace('rw','rx',1))
def ban():
    B={'cloth':(325,210),'sign':(750,210),'tape':(1106,130),'line':(1396,130)}
    for n,(y,h) in B.items():
        for s,f in (('','ui5/ban'),('w','ui5/ban_w')):part('bn_'+n+s,f,(110,y-h,2410,y+h),{'cloth':200,'sign':200,'tape':130,'line':130}[n])
# ---------- panels ----------
def panels():
    for n,f in (('pn0','ui5/panel'),('pnw','ui5/panel_w'),('pna','ui5/panel_a'),('pnh','ui5/panel_o')):put(size(crop(src(f,paper=True),(10,0,2496,1664)),w=1240),n,84)
    for n,f in (('pd0','ui5/paneld'),('pdw','ui5/paneld_w'),('pda','ui5/paneld_a'),('pdh','ui5/paneld_o')):put(size(crop(src(f),(0,0,2496,1664)),w=1240),n,84)
# ---------- square parts and small things ----------
def tiles():
    T={'glass':(566,570),'bone':(1477,570),'slot':(561,1476),'lit':(1481,1476)}
    for n,(x,y) in T.items():
        for s,f in (('','ui5/tile'),('w','ui5/tile_w')):
            im=part('tl_'+n+s,f,(x-430,y-430,x+430,y+430),360,paper=True)
            if n=='bone' and not s: # the tape in the upper left corner would lie on the first word
                c=im.crop((180,0,360,180)).transpose(Image.FLIP_LEFT_RIGHT);im.paste((0,0,0,0),(0,0,180,180));im.paste(c,(0,0));put(im,'tl_bone')
N=['lens','lamp','off','ring','x','tape','sock','aim','fire','lant','port','cyan','batt','led','strip','hook']
def bits():
    for s,f in (('','ui5/bits'),('w','ui5/bits_w')):
        im0=src(f);C[f+'p']=C.get(f+'p') or key(Image.open(R+f+'.png'),paper=True)
        for i,n in enumerate(N):
            im=C[f+'p'] if n in('lamp','off','lant','cyan') else im0
            x,y=(i%4)*512,(i//4)*512;q=crop(im,(x+30,y+40 if i<12 else y-10,x+30+452,y+492 if i<12 else y+442));a=np.asarray(q).copy();bb=q.getbbox()
            # a pale halo that was painted around lamps
            c=a[...,:3].astype(float);al=a[...,3];halo=(c.min(-1)>150)&(c.max(-1)-c.min(-1)<110)&(c[...,0]>225)&(c[...,1]<225) if n in('lant','cyan') else None
            if n in('lant','cyan'):
                d=ni.distance_transform_edt(al>40);ed=ni.binary_propagation((al<40),mask=(al<40)|((c.max(-1)-c.min(-1)<125)&(c.min(-1)>118)|((c[...,0]>225)&(c[...,1]>110)&(c[...,1]<225)&(c[...,2]>100))));al[ed]=0;a[...,3]=al;q=lonely(Image.fromarray(a,'RGBA'),260);bb=q.getbbox()
            cx,cy=(bb[0]+bb[2])/2,(bb[1]+bb[3])/2;r=max(bb[2]-bb[0],bb[3]-bb[1])/2+6;put(size(crop(q,(cx-r,cy-r,cx+r,cy+r)),h=220),'b_'+n+s)
# ---------- the plan of the district ----------
def maps():
    b0=np.asarray(Image.open(R+'ui5/map.png').convert('RGB')).astype(int)
    for n,f in (('mp0','ui5/map'),('mpw','ui5/map_w'),('mpa','ui5/map_a')):
        a=np.asarray(Image.open(R+f+'.png').convert('RGB')).copy();w=ni.binary_dilation(a.min(-1)>225,iterations=5);a[w]=b0[w];im=Image.fromarray(a.astype('uint8'));put(size(im,w=1100),n,80)
# ---------- card frames ----------
FR={'wood':('scrap','AS'),'metal':('steel','ASP'),'nacre':('nacre','ASP'),'paper':('paper','NA'),'curse':('curse','X')}
def plate(im):
    """the thin name plate of the steel frame becomes as high as on the other cards"""
    w,h=im.size;b=(232,944,1018,1040);p=crop(im,b);a=np.asarray(p).astype('float32').copy();o=im.copy();q=p.resize((860,136),Image.LANCZOS);o.paste(q,(round(625-430),round(958-68)),q);return o
def frames():
    for t,(f,hs) in FR.items():
        base=src('fr/'+f);S={'':base,'_w':src('fr/'+('curse_w' if t=='curse' else f+'_w'))}
        if t!='curse':S['_a']=src('fr/'+f+'_a')
        S['_o']=src('fr/'+('curse' if t=='curse' else f)+'_o')
        for s,im in S.items():
            if t=='metal' and s!='_w':im=plate(im)
            for h in hs:
                g=im if t=='curse' and s else hue(im,h);f'{t}_{h}' in USED and put(size(g,480,720),f'frame_{t}_{h}{s}',86)
    # the four faces of the rogue AI: they only come through the curse cards when he is weak
    for i,f in ((1,'curse_v'),(2,'curse_a2'),(3,'curse_a3'),(4,'curse_a4')):put(size(src('fr/'+f),480,720),f'frame_curse_X{i}',86)
# ---------- the last small pieces: neon fillings of the bars, aim arrow, tubes, chalk, light beams, hud icons ----------
def small():
    t=crop(src('ui5/arrow_w'),(812,699,1484,733)).convert('RGBA');t=size(t,720,38);a=np.asarray(t).astype('float32')[...,:3]/255
    def col(c,w=.9):
        l=a.max(-1,keepdims=True);m=np.clip(a.min(-1,keepdims=True)*1.25,0,1)*w;o=l*(np.array(c)*(1-m)+m);return Image.fromarray((np.clip(o,0,1)*255).astype('uint8'))
    Image.fromarray((np.clip(a*np.array([1,.94,.94]),0,1)*255).astype('uint8')).save(A+'hp_r.webp',quality=90);col((.93,.88,.78)).save(A+'hp_l.webp',quality=90);col((.30,.66,.98)).save(A+'hp_b.webp',quality=90)
    g=np.asarray(col((.42,.86,.20))).astype('float32');rng=np.random.default_rng(4);n=cv2.resize(rng.random((7,120)).astype('float32'),(720,38),interpolation=cv2.INTER_NEAREST);g*=(.72+.5*n)[...,None];Image.fromarray(np.clip(g,0,255).astype('uint8')).save(A+'hp_i.webp',quality=90)
    e=src('ui5/ext');ep=key(Image.open(R+'ui5/ext.png'),paper=True)
    for b,n,w,h,g in (((345,143,1155,733),'aimr',300,219,e),((1364,145,2167,733),'aimw',300,219,ep),((421,850,1030,935),'dabr',300,42,e),((1449,850,2055,935),'dabo',300,42,ep),((426,1200,1125,1372),'dabw',200,50,ep),((1615,1190,2046,1528),'brk',200,157,e)):
        c=crop(g,(b[0]-4,b[1]-4,b[2]+4,b[3]+4))
        if g is ep: # the white paper around the white tube and the chalk: only what hangs on the see-through part goes
            a=np.asarray(c).copy();
            if n=='aimw':
                k=(a[...,:3].min(-1)>150)&(a[...,:3].max(-1).astype(int)-a[...,:3].min(-1)<30);o=ni.binary_propagation(a[...,3]<30,mask=(a[...,3]<30)|k);a[...,3][ni.binary_dilation(o,iterations=1)]=0
            c=Image.fromarray(a,'RGBA')
        put(size(c,w,h),n,90)
    r=np.asarray(Image.open(R+'ui5/rays.png').convert('RGB')).astype('float32');m=r.max(-1);al=np.clip((m-14)/226,0,1);c=r/np.maximum(m[...,None],1)*255;put(size(Image.fromarray(np.dstack([np.clip(c,0,255),al*255]).astype('uint8'),'RGBA'),900,900),'rays',80)
    for s,f in (('','icon/icons_hud'),('w','icon/icons_hud_v')):
        im=src(f)
        for i,n in enumerate(('deck','gear','gold','heart','map','stair')):
            x,y=(i%3)*832,(i//3)*832;q=lonely(crop(im,(x,y,x+832,y+832)),300);b=q.getbbox();r=max(b[2]-b[0],b[3]-b[1])/2+6;cx,cy=(b[0]+b[2])/2,(b[1]+b[3])/2;put(size(crop(q,(cx-r,cy-r,cx+r,cy+r)),h=150),'i_'+n+('_h' if s else ''),88)
def masks():
    # a picture on a failing screen: its rows are shoved sideways, above and below it runs out in thin strips, and nothing of it is square
    rng=np.random.default_rng(23);N=900;M=34;m=np.zeros((N,N),'float32');y=M
    while y<N-M:
        h=int(rng.choice([2,4,7,12,22,40,66],p=[.16,.17,.17,.16,.14,.12,.08]));s=rng.normal(0,3.2) if rng.random()<.80 else rng.uniform(-30,30);a=M+s+abs(rng.normal(0,2));b=N-M+s-abs(rng.normal(0,2))
        if rng.random()<.07:a+=rng.uniform(12,64)
        if rng.random()<.07:b-=rng.uniform(12,64)
        m[y:y+h,int(max(4,a)):int(min(N-4,b))]=1;y+=h
    for top in (1,0):                                                    # strips that came loose, and strips that are missing
        for k in range(15):
            h=int(rng.choice([2,3,5,8]));w=int(rng.uniform(30,300)*(1-k/22));x=int(rng.uniform(M,N-M-w));q=int(rng.uniform(4,M-h)) if k<9 else int(rng.uniform(M,M+26));r=slice(q,q+h) if top else slice(N-q-h,N-q);m[r,x:x+w]=1 if k<9 else 0
    for k in range(26):                                                  # slits that run in from the sides
        h=int(rng.choice([1,2,2,3,5]));w=int(rng.exponential(54)+10);q=int(rng.uniform(M,N-M));m[q:q+h,:M+w]=0 if k%2 else m[q:q+h,:M+w]
        if k%2==0:m[q:q+h,N-M-w:]=0
    o=np.zeros((N,N,4),'uint8');o[...,3]=m*255;Image.fromarray(o,'RGBA').save(A+'torn.webp',quality=80,method=6,alpha_quality=80)
    # the same failing screen, filling its part of the window up to the edges: only the side towards the words is torn (r), on an upright phone the lower side (b)
    rng=np.random.default_rng(41);m=np.ones((N,N),'float32');y=0;E=836
    while y<N:
        h=int(rng.choice([2,4,7,12,22,40,66],p=[.16,.17,.17,.16,.14,.12,.08]));e=E+(rng.normal(0,7) if rng.random()<.78 else rng.uniform(-58,46));m[y:y+h,int(min(N-3,e)):]=0;y+=h
    for k in range(34):                                                  # slits that run in, strips that hang out
        h=int(rng.choice([1,2,2,3,5]));w=int(rng.exponential(70)+14);q=int(rng.uniform(4,N-8))
        if k%3:m[q:q+h,E-w:]=0
        else:x=int(rng.uniform(E-10,E+30));m[q:q+h,x:min(N-2,x+int(rng.uniform(14,64)))]=1
    o=np.zeros((N,N,4),'uint8');o[...,3]=m*255;Image.fromarray(o,'RGBA').save(A+'torn_r.webp',quality=80,method=6,alpha_quality=80)
    rng=np.random.default_rng(57);m=np.ones((N,N),'float32');E=824;m[E:]=0
    for k in range(46):
        h=int(rng.choice([3,4,6,9,14]));w=int(rng.uniform(60,420)*(1-k/70));x=int(rng.uniform(-60,N-40));a,b=max(0,x),min(N,x+w)
        if k%2:q=int(E+rng.exponential(18));m[min(N-4,q):min(N-3,q+h),a:b]=1
        else:q=int(E-rng.exponential(20)-h);m[q:q+h,a:b]=0
    o=np.zeros((N,N,4),'uint8');o[...,3]=m*255;Image.fromarray(o,'RGBA').save(A+'torn_b.webp',quality=80,method=6,alpha_quality=80)
    # a card that is deleted: 14 steps, the loss climbs from below in blocks, its edge is red on one side and cyan on the other
    W,H,K=170,255,14;rng=np.random.default_rng(5);n=lambda s:np.kron(rng.random((H//s+1,W//s+1)),np.ones((s,s)))[:H,:W];f=.56*n(34)+.36*n(17)+.08*n(5);y=np.linspace(0,1,H)[:,None];t=.60*(1-y)+.40*f;t=(t-t.min())/(t.max()-t.min());M=np.zeros((H,W*K,4),'uint8');G=np.zeros((H,W*K,4),'uint8')
    for k in range(K):
        q=k/(K-1)*1.04-.02;v=t>=q;sh=rng.random(H//5+1);r=np.repeat(np.where(sh>.80,rng.integers(-9,10,sh.size),0),5)[:H]
        if 0<k<K-1:v=np.stack([np.roll(v[i],r[i]) for i in range(H)])
        M[:,k*W:(k+1)*W,3]=v*255
        if 0<k<K-1:
            e=2;red=v&~np.roll(v,e,1);cy=v&~np.roll(v,-e,1);hot=(t<q+.035)&v&(n(5)>.72);c=np.zeros((H,W,4));c[hot]=(235,240,245,255);c[red]=(255,52,44,255);c[cy]=(40,226,240,255);G[:,k*W:(k+1)*W]=c
    Image.fromarray(M,'RGBA').save(A+'burn.webp',lossless=True);Image.fromarray(G,'RGBA').save(A+'burng.webp',lossless=True)
ALL=dict(small=small,masks=masks,bar=bar,cell=cell,backs=backs,arrow=arrow,top=top,btn=btn,row=row,ban=ban,panels=panels,tiles=tiles,bits=bits,maps=maps,frames=frames)
if __name__=='__main__':
    import time
    for k in (sys.argv[1:] or ALL):t=time.time();ALL[k]();print(k,round(time.time()-t,1),'s',flush=True)

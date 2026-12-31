# p3fx.py: picture pack 3 -> game: effect sheets, loose pieces, front layers, interface. Needs p3/ (unzipped pack). Safe to run again.
import glob,os,json,sys,numpy as np
sys.path.insert(0,'/home/claude/g/gpt')
from PIL import Image,ImageFilter
from scipy import ndimage as nd
import tint
P='/home/claude/g/gpt/p3/';U='/home/claude/g/app/img/ui/';ART='/home/claude/g/app/data/art.json'
def F(n):return glob.glob(P+'*/'+n+'.png')[0]
def art(names):
    A=json.load(open(ART));A['ui']=sorted(set(A['ui'])|set(names));json.dump(A,open(ART,'w'),ensure_ascii=False,separators=(',',':'))
def fx():
    L=[os.path.basename(f)[:-4] for f in glob.glob(P+'[45] */*.png')]
    for n in L:Image.open(F(n)).convert('RGB').resize((1152,768),Image.LANCZOS).save(U+n+'.webp',quality=80,method=6)
    art(L);print(len(L),'effect sheets',sum(os.path.getsize(U+n+'.webp') for n in L)//1000,'KB')
# ---- loose pieces: one sheet of 16 x 16 cells, every piece cut out clean. Flying pieces lie along their long side, thick end to the right
CELL=96
def cell(im,i,c=8,r=5):
    W,H=im.size;x,y=i%c,i//c;return np.asarray(im.crop((x*W//c+4,y*H//r+4,(x+1)*W//c-4,(y+1)*H//r-4))).astype('float32')/255
def cut(a,solid):
    l=a.max(-1)
    if l.max()<.12:return None
    if solid:m=nd.binary_fill_holes(nd.binary_closing(np.pad(l>.07,8),iterations=2))[8:-8,8:-8];al=np.clip(nd.gaussian_filter(m.astype('float32'),.8)*1.3-.15,0,1)
    else:t=np.clip((l-.035)/.33,0,1);al=t*t*(3-2*t)
    return np.dstack([np.clip(a*1.1,0,1),al])
def fit(q,turn,pad=5):
    al=q[...,3];ys,xs=np.nonzero(al>.08)
    if len(xs)<20:return None
    im=Image.fromarray((q*255).astype('uint8'),'RGBA')
    if turn:
        w=al[ys,xs];cx,cy=(xs*w).sum()/w.sum(),(ys*w).sum()/w.sum();dx,dy=xs-cx,ys-cy;C=np.array([[(w*dx*dx).sum(),(w*dx*dy).sum()],[(w*dx*dy).sum(),(w*dy*dy).sum()]])/w.sum();ev,v=np.linalg.eigh(C);v=v[:,1];d=int(np.hypot(*im.size))+8;sq=Image.new('RGBA',(d,d),(0,0,0,0));sq.paste(im,((d-im.width)//2,(d-im.height)//2));im=sq.rotate(np.degrees(np.arctan2(v[1],v[0])),Image.BICUBIC)
    b=np.asarray(im).astype('float32')/255;ys,xs=np.nonzero(b[...,3]>.06);b=b[ys.min():ys.max()+1,xs.min():xs.max()+1]
    if turn and b[:,:b.shape[1]//2,3].sum()>b[:,b.shape[1]//2:,3].sum():b=b[:,::-1]
    im=Image.fromarray((b*255).astype('uint8'),'RGBA');k=(CELL-2*pad)/max(im.size);im=im.resize((max(2,round(im.width*k)),max(2,round(im.height*k))),Image.LANCZOS);o=Image.new('RGBA',(CELL,CELL),(0,0,0,0));o.paste(im,((CELL-im.width)//2,(CELL-im.height)//2));return o
def bits():
    old=Image.open('/home/claude/g/gpt/bits0.webp') if os.path.exists('/home/claude/g/gpt/bits0.webp') else Image.open(U+'bits.webp').convert('RGBA')
    if not os.path.exists('/home/claude/g/gpt/bits0.webp'):old.save('/home/claude/g/gpt/bits0.webp',lossless=True)
    PL=[('drop','pt_ink',1,1,[i for i in range(40) if i not in(8,9)],32),('fleck','pt_flecks',0,1,range(40),36),('shard','pt_paper',1,0,range(40),36),('ember','pt_ember',0,1,range(40),28),('wisp','pt_smoke',0,0,range(40),20),('petal','pt_petal',1,0,range(24),20),('leaf','pt_petal',1,0,range(24,40),14),('strip','pt_strip',1,0,range(40),20),('water','pt_water',0,1,list(range(2,24)),16),('wood','pt_wood',1,1,range(24),18),('stone','pt_wood',1,0,range(24,40),8),('red','old',0,0,range(64,72),8)]
    S=Image.new('RGBA',(CELL*16,CELL*16),(0,0,0,0));G={};k=0
    for g,f,solid,turn,ids,n in PL:
        L=[]
        if f=='old':L=[old.convert('RGBA').crop(((i%16)*96,(i//16)*96,(i%16)*96+96,(i//16)*96+96)) for i in ids]
        else:
            im=Image.open(F(f)).convert('RGB')
            for i in ids:
                a=cell(im,i);q=cut(a,solid)
                if q is None:continue
                o=fit(q,turn)
                if o is not None:L.append(o)
        L=L[:n];G[g]=[k,len(L)]
        for o in L:S.paste(o,((k%16)*CELL,(k//16)*CELL));k+=1
    S=S.crop((0,0,CELL*16,CELL*-(-k//16)));S.save(U+'bits.webp',quality=86,method=6,alpha_quality=92)
    A=json.load(open(ART));A['bits']={'cols':16,'rows':-(-k//16),'g':G};json.dump(A,open(ART,'w'),ensure_ascii=False,separators=(',',':'));print('pieces',k,G,S.size,os.path.getsize(U+'bits.webp')//1000,'KB')
    bg=Image.new('RGBA',S.size,(60,52,62,255));bg.alpha_composite(S);bg.convert('RGB').save('/tmp/bits.jpg',quality=85)
# ---- interface
def rgb(n):return np.asarray(Image.open(F(n)).convert('RGB')).astype('float32')
def solid(a,thr=.055,grow=0):
    """a plate on black: everything the black reaches from outside is air, the inside stays, however dark it is"""
    l=a.max(-1)/255;air=l<thr;lab,n=nd.label(air);edge=set(np.unique(np.concatenate([lab[0],lab[-1],lab[:,0],lab[:,-1]])))-{0};out=np.isin(lab,list(edge));al=nd.gaussian_filter((~out).astype('float32'),.9);return np.dstack([a,np.clip((al-.35)/.45,0,1)*255])
def light(a,lo=.03,hi=.42):
    l=a.max(-1)/255;t=np.clip((l-lo)/(hi-lo),0,1);t=t*t*(3-2*t);k=np.clip(t,.05,1)[...,None];return np.dstack([np.clip(a/np.maximum(k,.35),0,255),t*255])
def box(q,thr=40):
    ys,xs=np.where(q[...,3]>thr);return xs.min(),ys.min(),xs.max()+1,ys.max()+1
def put(q,n,w=None,h=None,ql=88):
    im=Image.fromarray(np.clip(q,0,255).astype('uint8'),'RGBA')
    if w or h:
        k=(w/im.width) if w else (h/im.height);im=im.resize((max(1,round(im.width*k)),max(1,round(im.height*k))),Image.LANCZOS)
    im.save(U+n+'.webp',quality=ql,method=6,alpha_quality=95);return im.size
def ui():
    rep={}
    # option plates: left cap with the round slot, middle, right cap
    a=rgb('ui2_options');H=a.shape[0]//4
    for i,nm in enumerate(['0','1','3']): # calm, hot, off
        q=solid(a[i*H:(i+1)*H]);x0,y0,x1,y1=box(q);q=q[y0:y1,x0:x1];h=q.shape[0];L=round(h*1.62);R=round(h*.62);rep['opt'+nm]=(q.shape,L,R)
        n=230;r=q[:,-R:];m=q[:,L:-R].copy();far=q[:,-R-n:-R][:,::-1];t=np.linspace(0,1,n)[None,:,None];t=t*t*(3-2*t);m[:,:n]=far*(1-t)+m[:,:n]*t;put(np.concatenate([r[:,::-1],m,r],1),'row'+nm,h=132,ql=84)
        if i<2: # the round slot with its two blossoms, without the plate behind it
            yy,xx=np.mgrid[0:h,0:320];c=q[:,:320].copy();d=lambda x,y:np.hypot(xx-x,yy-y);lum=c[...,:3].max(-1)/255
            k=(d(128,106)<88.5)*1.;fl=np.minimum(d(195,36),d(78,186))<27.5;k=np.maximum(k,fl*np.clip((lum-.30)/.2,0,1));k=nd.grey_closing(k.astype('float32'),size=(3,3))
            z=np.zeros((232,232,4),'float32');ox,oy=128-116,106-116;c[...,3]=nd.gaussian_filter(k,.7)*255;z[-oy:h-oy,:]=c[:,ox:ox+232];put(z,'slot'+nm,w=200)
    # arrow plates
    a=rgb('ui2_arrows');HH,WW=a.shape[0]//2,a.shape[1]//2
    for n,(r,c) in {'ar0':(0,0),'al0':(0,1),'ar1':(1,0),'al1':(1,1)}.items():
        q=solid(a[r*HH:(r+1)*HH,c*WW:(c+1)*WW]);x0,y0,x1,y1=box(q);rep[n]=put(q[y0:y1,x0:x1],n,w=420)
    # aiming: head and dab, red and white
    a=rgb('ui2_arrow_parts');h3=[(0,330),(400,620),(740,960)]
    q=light(a[0:340,0:768]);x0,y0,x1,y1=box(q);rep['aimr']=put(q[y0:y1,x0:x1],'aimr',w=300)
    q=light(a[0:340,768:]);x0,y0,x1,y1=box(q);rep['aimw']=put(q[y0:y1,x0:x1],'aimw',w=300)
    for n,(y,z) in {'dabr':(400,640),'dabw':(740,1000)}.items():
        q=light(a[y:z,0:320]);x0,y0,x1,y1=box(q);im=Image.fromarray(np.clip(q[y0:y1,x0:x1],0,255).astype('uint8'),'RGBA').rotate(-20,Image.BICUBIC,expand=True);q=np.asarray(im).astype('float32');x0,y0,x1,y1=box(q);rep[n]=put(q[y0:y1,x0:x1],n,w=150)
    # health bars
    a=rgb('ui2_hp');rows=[]
    l=a.max(-1);on=(l>40).sum(1)>60;lab,n=nd.label(on);S=[s[0] for s in nd.find_objects(lab) if s[0].stop-s[0].start>40];rep['hp']=[(s.start,s.stop) for s in S]
    for s,n in zip(S[-4:],['r','b','w','k']):
        q=solid(a[s.start-3:s.stop+3]);x0,y0,x1,y1=box(q);q=q[y0:y1,x0:x1];h=q.shape[0];cap=round(h*1.18)
        if n=='k':
            rep['cap']=(cap,h,q.shape);put(q,'hpk',h=72)
        t=round(h*.20);inn=q[t:h-t,round(h*1.0):-round(h*1.0)].copy();inn[...,3]=255
        # the same strength from end to end, so the bar reads well at any length
        lum=inn[...,:3].max(-1);col=nd.gaussian_filter1d(lum.mean(0),70,mode='nearest');inn[...,:3]*=(np.median(col)/np.maximum(col,1))[None,:,None]
        def tone(mul,add,gam=1.0):z=inn.copy();v=np.clip(z[...,:3]/255,0,1)**gam;z[...,:3]=np.clip(v*np.array(mul)+np.array(add)/255*(v.max(-1,keepdims=True)*.6+.4),0,1)*255;return z
        if n=='r':put(tone([1.55,1.35,1.3],[46,4,6],.86),'hp_r',w=720)
        if n=='b':put(tone([1.55,1.7,1.75],[14,34,50],.9),'hp_b',w=720)
        if n=='w':put(tone([1.5,.98,.42],[30,8,0],.9),'hp_l',w=720);put(tone([.82,.5,1.35],[20,4,44],.95),'hp_i',w=720)
    # tip frame, top bar, ribbon, brush plates
    for n,o,w in [('ui2_tip','tipf',560),('ui2_ribbon','ribb',1200),('ui2_swash1','sw1',1100),('ui2_swash2','sw2',1100),('ui2_swash3','sw3',1100)]:
        im=np.asarray(Image.open(F(n)).convert('RGBA')).astype('float32');x0,y0,x1,y1=box(im,24);rep[o]=(put(im[y0:y1,x0:x1],o,w=w,ql=84),(int(x1-x0),int(y1-y0)))
    # the bar at the top: made long enough for wide screens, and without rags on the left, where the relics hang
    im=np.asarray(Image.open(F('ui2_topbar')).convert('RGBA')).astype('float32');x0,y0,x1,y1=box(im,24);im=im[y0:y1,x0:x1].copy();H,W=im.shape[:2];yy,xx=np.mgrid[0:H,0:W];cut=np.clip((126-yy)/9,0,1)*(xx<W*.5)+(xx>=W*.5);im[...,3]*=cut
    a,b=430,W-430;m=im[:,a:b];n=60;t=np.linspace(0,1,n)[None,:,None];mm=np.concatenate([m,m[:,::-1],m],1);L,R=im[:,:a].copy(),im[:,b:].copy();put(np.concatenate([L,mm,R],1),'topb',h=190,ql=84);rep['topb']=(L.shape,mm.shape,R.shape,H)
    q=light(rgb('ui2_rays'),.02,.5);rep['rays']=put(q,'rays',w=900,ql=80)
    # marks for the map
    a=rgb('ui2_nodes');h,w=a.shape[0]//2,a.shape[1]//4
    for i,n in enumerate(['n_ring','n_red','','n_x','n_boat','n_fire','','']):
        if not n:continue
        c=a[(i//4)*h:(i//4+1)*h,(i%4)*w:(i%4+1)*w];q=solid(c) if n in('n_boat','n_seal') else light(c);x0,y0,x1,y1=box(q);put(q[y0:y1,x0:x1],n,w=230)
    # the map: the painted scroll, cut in a head, a tile that repeats and a foot
    im=Image.open(F('ui2_map')).convert('RGBA');im=im.resize((1536,2304),Image.LANCZOS);a=np.asarray(im).astype('float32')
    def fade(p,q,n): # two strips blended over n rows
        t=np.linspace(0,1,n)[:,None,None];return p[-n:]*(1-t)+q[:n]*t
    y0,y1,y2,y3=52,780,1500,2304;top=a[y0:y1];tile=a[y1:y1+300];foot=a[1760:2254]
    m=np.concatenate([tile,tile[::-1]],0) # mirrored, so it repeats without a seam
    # the head ends and the foot begins on the tile's own colors
    n=170;t=np.linspace(0,1,n)[:,None,None]**1.2;top=top.copy();top[-n:]=top[-n:]*(1-t)+tile[::-1][-n:]*t;foot=foot.copy();foot[:n]=tile[:n]*(1-t)+foot[:n]*t
    rep['mapcut']=[put(top,'map_top',w=1536,ql=84),put(m,'map_mid',w=1536,ql=82),put(foot,'map_bot',w=1536,ql=84)]
    # a torn edge for the pictures of stories: the picture shows only where this is opaque
    rng=np.random.default_rng(5);W=H=900
    def noise(sig,amp):z=nd.gaussian_filter(rng.standard_normal((H,W)),sig,mode='wrap');return z/z.std()*amp
    yy,xx=np.mgrid[0:H,0:W];e=np.minimum(np.minimum(xx,W-1-xx),np.minimum(yy,H-1-yy)).astype('float32')
    strokes=nd.gaussian_filter(rng.standard_normal((H,W)),(2.2,16));strokes=nd.rotate(np.tile(strokes,(2,2)),-24,reshape=False,order=1)[H//2:H//2+H,W//2:W//2+W];strokes=strokes/strokes.std()
    v=e-34+noise(46,11)+noise(12,6)+strokes*9;al=np.clip(v/5,0,1);z=np.zeros((H,W,4),'float32');z[...,3]=al*255;put(z,'torn',w=900,ql=60)
    # icons of the top bar
    a=rgb('icons_top');h,w=a.shape[0]//2,a.shape[1]//4
    for i,n in enumerate(['i_map','i_deck','i_gear','i_gold','i_heart','','','i_stair']):
        if not n:continue
        q=solid(a[(i//4)*h:(i//4+1)*h,(i%4)*w:(i%4+1)*w],.06);x0,y0,x1,y1=box(q);c=q[y0:y1,x0:x1];m=max(c.shape[:2]);z=np.zeros((m,m,4),'float32');z[(m-c.shape[0])//2:(m-c.shape[0])//2+c.shape[0],(m-c.shape[1])//2:(m-c.shape[1])//2+c.shape[1]]=c;put(z,n,w=128)
    for k,v in rep.items():print(k,v)
# ---- front layers: dark, a little out of focus, the red cloth in the color of the act
FG={'fg_act1':(.20,.62,.66),'fg_act1b':(.20,.62,.66),'fg_act2':(.92,.62,.16),'fg_act2b':(.92,.62,.16),'fg_act3':(.48,.30,.92),'fg_act3b':(.48,.30,.92),'fg_forest':(.86,.22,.44),'fg_throne':(.48,.30,.92)}
def fg():
    import os
    for n,c in FG.items():
        a=np.asarray(Image.open(F(n)).convert('RGBA')).astype('float32')/255;r,g,b,al=[a[...,i] for i in range(4)]
        hot=np.clip((r-np.maximum(g,b))/np.maximum(r,.02)*2.4-.55,0,1);v=np.maximum(np.maximum(r,g),b);col=np.stack([v*c[0],v*c[1],v*c[2]],-1)*1.15;rgb=a[...,:3]*(1-hot[...,None])+col*hot[...,None]
        gray=rgb.mean(-1,keepdims=True);rgb=gray+(rgb-gray)*np.where(hot[...,None]>.3,1.,.5)
        rgb=np.clip(rgb,0,1)**1.15*.36;pm=rgb*al[...,None];sg=1.7;pm=nd.gaussian_filter(pm,(sg,sg,0));al=nd.gaussian_filter(al,sg);out=np.dstack([pm/np.maximum(al[...,None],.004),al]);put(out*255,n,w=1280,ql=72)
        print(n,os.path.getsize(U+n+'.webp')//1024,'KB')
if __name__=='__main__':
    for k in sys.argv[1:]:globals()[k]()

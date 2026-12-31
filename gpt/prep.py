# prep.py [names]: turns the ChatGPT art into game files
import sys,os,json,io,base64,numpy as np
from PIL import Image,ImageFilter
from scipy import ndimage as nd
A='/home/claude/g/app/img/';S='/home/claude/g/gpt/src/';only=set(sys.argv[1:])
META=json.load(open(A+'units.json')) if os.path.exists(A+'units.json') else {}
MASK=json.load(open(A+'masks.json')) if os.path.exists(A+'masks.json') else {}
H=lambda n:1000 if n.startswith('boss_') else 860 if n.startswith('el_') else 820
def unit(f):
    n=f[:-4];im=Image.open(S+f).convert('RGBA');a=np.asarray(im)[...,3].astype('float32')/255
    big=nd.binary_dilation(a>.5,iterations=2);lab,k=nd.label(big)
    if k>1: # drop stray specks far from the figure
        sz=nd.sum(np.ones_like(lab),lab,range(1,k+1));keep=np.isin(lab,[i+1 for i,s in enumerate(sz) if s>sz.max()*.0006]);a=np.where(keep|(nd.uniform_filter(a,9)>.4),a,0)
    ys,xs=np.where(a>.12);x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1
    q=np.asarray(im).copy();q[...,3]=(a*255).astype('uint8');im=Image.fromarray(q)
    # feet: the middle of the lowest solid band
    band=a[int(y1-(y1-y0)*.07):y1]>.5;bx=np.where(band.any(0))[0];foot=(bx.min()+bx.max())/2 if len(bx) else (x0+x1)/2
    p=14;x0=max(0,x0-p);y0=max(0,y0-p);x1=min(im.width,x1+p);y1=min(im.height,y1+p);im=im.crop((x0,y0,x1,y1));w,h=im.size
    target=H(n);sc=min(1,target/h) if not (w>h*1.25) else min(1,1180/w);W2,H2=round(w*sc),round(h*sc);im2=im.resize((W2,H2),Image.LANCZOS);im2.save(A+f'u/{n}.webp',quality=88,method=6,alpha_quality=92)
    # what flutters: thin parts that disappear when the shape is eroded and grown back
    m=im.resize((max(8,round(w*200/max(w,h))),max(8,round(h*200/max(w,h)))),Image.LANCZOS);al=np.asarray(m)[...,3]/255.>.45;hh,ww=al.shape;r=max(3,round(min(hh,ww)*.052));yy,xx=np.mgrid[-r:r+1,-r:r+1];disc=(xx*xx+yy*yy)<=r*r
    core=nd.binary_opening(np.pad(al,r+2),disc)[r+2:-r-2,r+2:-r-2];d=nd.distance_transform_edt(~core)/(r*3.2);fl=np.clip(d,0,1)*al
    # red ribbons move most; feet never move
    rgb=np.asarray(m.convert('RGBA')).astype('float32');red=np.clip((rgb[...,0]-np.maximum(rgb[...,1],rgb[...,2])*1.55)/90,0,1)*al;red=nd.gaussian_filter(red.astype('float32'),1.2)
    yn=np.linspace(0,1,hh)[:,None];gd={'el_dog':.62,'el_gangcheori':.55,'en_haetae':.5,'boss_jangsanbeom':.3,'el_bulgasari':.4,'el_yeongno':.36,'el_wrestler':.3,'en_post':.3}.get(n.replace('_attack','').replace('_cast','').replace('_rage',''),.16);ground=np.clip((1-yn)/gd,0,1)**(1.2 if gd<.2 else 2.2);fl=np.clip(fl*.85+red*.35,0,1)*ground
    fl=nd.maximum_filter(fl,3);fl=nd.gaussian_filter(fl,2.0);b=io.BytesIO();Image.fromarray((np.clip(fl,0,1)*255).astype('uint8')).save(b,'PNG',optimize=True)
    MASK[n]=base64.b64encode(b.getvalue()).decode();META[n]=[W2,H2,round((foot-x0)*sc),round((y1-(ys.max()+1))*sc),round(sc*1000)/1000]
def scene(f,sub,w=1536,q=82):
    im=Image.open(S+f).convert('RGB');im.thumbnail((w,w),Image.LANCZOS);im.save(A+f'{sub}/{f[:-4]}.webp',quality=q,method=6)
def panels(f,c,r,trim=5):
    im=Image.open(S+f).convert('RGB');g=np.asarray(im).max(-1).astype(int);H0,W0=g.shape
    # find the black gaps between the panels
    def cutx(v,n,L):
        out=[0]
        for i in range(1,n):
            m=round(L*i/n);lo,hi=m-26,m+27;s=v[lo:hi];dark=np.where(s<=s.min()+3)[0];out.append((lo+dark.min(),lo+dark.max()+1))
        return out+[L]
    cx=cutx(g.mean(0),c,W0);cy=cutx(g.mean(1),r,H0)
    def rng(e,i,n):
        a=0 if i==0 else e[i][1];b=e[i+1][0] if i<n-1 else e[n];return a,b
    out=[]
    for y in range(r):
        for x in range(c):
            a,b=rng(cx,x,c);t,u=rng(cy,y,r);q=g[t:u,a:b];ys=np.where(q.mean(1)>9)[0];xs=np.where(q.mean(0)>9)[0]
            if len(ys) and len(xs):a,b,t,u=a+xs.min(),a+xs.max()+1,t+ys.min(),t+ys.max()+1
            out.append(im.crop((a+trim,t+trim,b-trim,u-trim)))
    return out
ART='slash guard carve smear stab chain spread press ruin ambush riposte shock offer chase shield ready swap grind build warn rest watch yield store bleed repeat increase rubbing print burst sever venture dare speed review analyze deal save refill calm quit remove copy change comfort unite habit cloud curious confident order tradition revenge influence overcome complete climax shower miracle leeway memory hush predict grow passion sure endure hope perfect free slip charm widefoot bighand thinear grit wall handsoff heat dust barn porridge ankle star burn worry regret debt type forget tightlip higheyes sweat ripoff ricepic kindwords frozen leap snap falter oneafter surge dodge trap shadow trick smoke hidden edit proof draft hurry reverse infiltrate'.split()
EV='well goblin robe gourd tiger tray magpie mirror train fortune sewing wall'.split()
import subprocess
_o=json.loads(subprocess.run(['node','-e',"const s=require('fs').readFileSync('/home/claude/g/art2/art2.js','utf8');const m=s.match(/const GR=(\\[\\[[\\s\\S]*?\\]\\]);/);const G=eval(m[1]).map(x=>x[0]);const W=require('/home/claude/g/art2/words2.js');const L=(Array.isArray(W)?W.map(x=>x[0]):W.trim().split('\\n').map(l=>l.split('|')[0]));console.log(JSON.stringify([G,L]))"],capture_output=True,text=True).stdout)
GR,WL=_o
def cover(im,w,h,fy=.42):
    s=max(w/im.width,h/im.height);im=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS);x=(im.width-w)//2;y=round((im.height-h)*fy);return im.crop((x,y,x+w,y+h))
def atlas(f,c,r,cell=128,thr=16):
    im=Image.open(S+f).convert('RGB');W0,H0=im.size;out=Image.new('RGBA',(c*cell,r*cell))
    a=np.asarray(im).astype('float32');m=a.max(-1);solid=nd.binary_closing(np.pad(m>thr,12),iterations=5)[12:-12,12:-12];solid=nd.binary_fill_holes(solid)
    lab,k=nd.label(nd.binary_dilation(solid,iterations=3));sz=nd.sum(solid,lab,range(1,k+1));al=np.clip(nd.gaussian_filter(solid.astype('float32'),1.1)*1.5-.25,0,1)
    cw,ch=W0/c,H0/r
    for y in range(r):
        for x in range(c):
            X0,X1,Y0,Y1=int(x*cw),int((x+1)*cw),int(y*ch),int((y+1)*ch);A2=al[Y0:Y1,X0:X1].copy()
            ys,xs=np.where(A2>.3)
            if not len(ys):continue
            x0,x1,y0,y1=max(0,xs.min()-3),xs.max()+4,max(0,ys.min()-3),ys.max()+4;q=np.dstack([a[Y0:Y1,X0:X1],A2*255])[y0:y1,x0:x1].astype('uint8');ic=Image.fromarray(q,'RGBA');s=min((cell-8)/ic.width,(cell-8)/ic.height);ic=ic.resize((max(1,round(ic.width*s)),max(1,round(ic.height*s))),Image.LANCZOS);out.paste(ic,(x*cell+(cell-ic.width)//2,y*cell+(cell-ic.height)//2),ic)
    out.save(A+f'ui/{f[:-4]}.webp',quality=90,method=6,alpha_quality=95)
def frame(f):
    im=Image.open(S+f).convert('RGB').resize((640,960),Image.LANCZOS);a=np.asarray(im).astype('float32');m=nd.gaussian_filter(a.max(-1),1.2);H0,W0=m.shape
    dark=m<13;lab,k=nd.label(dark);c=lab[int(H0*.25),W0//2];win=lab==c;win=nd.binary_fill_holes(nd.binary_opening(win,iterations=3));al=1-np.clip(nd.gaussian_filter(nd.binary_dilation(win,iterations=1).astype('float32'),1.4),0,1)
    # round the outer corners
    yy,xx=np.mgrid[0:H0,0:W0];R=34;dx=np.maximum(np.maximum(R-xx,xx-(W0-1-R)),0);dy=np.maximum(np.maximum(R-yy,yy-(H0-1-R)),0);al*=np.clip(R-np.hypot(dx,dy)+.5,0,1)
    ys,xs=np.where(win);print(f,'window',[round(v,4) for v in (xs.min()/W0,xs.max()/W0,ys.min()/H0,ys.max()/H0)])
    Image.fromarray(np.dstack([a,al*255]).astype('uint8'),'RGBA').save(A+f'ui/{f[:-4]}.webp',quality=90,method=6,alpha_quality=95)
def lum(f,w=1152):
    im=Image.open(S+f).convert('RGB');im.thumbnail((w,w),Image.LANCZOS);a=np.asarray(im).astype('float32');a=np.clip((a-9)*1.04,0,255);Image.fromarray(a.astype('uint8')).save(A+f'ui/{f[:-4]}.webp',quality=88,method=6)
for f in sorted(os.listdir(S)):
    n=f[:-4]
    if only and n not in only:continue
    if (n.startswith(('en_','el_','boss_','hero_')) and n!='hero_portrait') or n in('hero_idle','hero_attack','hero_guard','hero_windup','hero_throw','hero_spin','hero_ink','hero_dodge','hero_hurt','hero_focus','hero_down'):unit(f)
    elif n.startswith(('bg_','sc_','sp_','style_key','hero_portrait')):scene(f,'bg')
    elif n.startswith('cards_'):
        k=int(n[6:])-1
        for i,p in enumerate(panels(f,3,2)):
            if k*6+i<len(ART):cover(p,460,338).save(A+f'c/{ART[k*6+i]}.webp',quality=84,method=6)
    elif n.startswith('events_'):
        k=int(n[7:])-1
        for i,p in enumerate(panels(f,2,2)):p.resize((960,round(960*p.height/p.width)),Image.LANCZOS).save(A+f'ev/{EV[k*4+i]}.webp',quality=84,method=6)
    elif n.startswith('ev_'):scene(f,'bg',1400,80)
    elif n.startswith('grammar_'):
        os.makedirs(A+'g',exist_ok=True);k=int(n[8:])-1
        for i,p in enumerate(panels(f,2,2)):
            if k*4+i<len(GR):cover(p,640,426).save(A+f'g/{GR[k*4+i]}.webp',quality=80,method=6)
    elif n.startswith('words_'):
        os.makedirs(A+'w',exist_ok=True);k=int(n[6:])-1
        for i,p in enumerate(panels(f,4,3,4)):
            if k*12+i<len(WL):cover(p,360,300).save(A+f'w/{k*12+i}.webp',quality=78,method=6)
    elif n.startswith('ui_') or n=='app_icon':pass
    elif n.startswith('story_'):
        k=int(n[6:])-1
        for i,p in enumerate(panels(f,2,2)):p.resize((960,round(960*p.height/p.width)),Image.LANCZOS).save(A+f'ev/story_{k*4+i+1}.webp',quality=84,method=6)
    elif n in('relics_1','relics_2','icons_status','icons_status_2'):atlas(f,6,4)
    elif n=='potions':atlas(f,4,4,144)
    elif n in('icons_map','icons_map_2'):atlas(f,4,2,160)
    elif n.startswith('frame_'):frame(f)
    elif n=='card_back':Image.open(S+f).convert('RGB').resize((480,720),Image.LANCZOS).save(A+'ui/card_back.webp',quality=84,method=6)
    elif n.startswith('fx_'):lum(f)
    else:print('?',f)
json.dump(META,open(A+'units.json','w'),separators=(',',':'));json.dump(MASK,open(A+'masks.json','w'),separators=(',',':'))
print(len(META),'figures')

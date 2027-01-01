# scenes.py [bg ev story card icon] : the paintings -> game files. x.webp the place, x_h1/x_h2 the same place as the implant shows it, x_tall for phones
import sys,os,json,numpy as np
from PIL import Image
from scipy import ndimage as nd
from concurrent.futures import ProcessPoolExecutor
R='/home/claude/g/p/raw/';A='/home/claude/g/app/img/';what=set(sys.argv[1:]) or {'bg','ev','story','card','icon'}
BEST={'bg_act1c':'bg_act1c_b','bg_act2b':'bg_act2b_c','bg_act3d':'bg_act3d_b','ev_well':'ev_well_b','ev_gourd':'ev_gourd_b','ev_train':'ev_train_b','ev_wall':'ev_wall_b','ev_mirror':'ev_mirror_b','ev_tray':'ev_tray_c','ev_goblin':'ev_goblin_b'}
def put(a):
    f,t,w,q=a;im=Image.open(f).convert('RGB');im.thumbnail((w,w),Image.LANCZOS);im.save(t,quality=q,method=5);return os.path.basename(t),os.path.getsize(t)//1024
J=[]
if 'bg' in what:
    N=[f[:-4] for f in sorted(os.listdir(R+'tall'))]+['sc_map']
    for n in N:
        J.append((R+f'bg/{BEST.get(n,n)}.png',A+f'bg/{n}.webp',1536,82))
        for d,s in ((R+f'tw/{n}.png','_h1'),(R+f'tw/{n}_2.png','_h2')):
            if os.path.exists(d):J.append((d,A+f'bg/{n}{s}.webp',1152,78))
        if os.path.exists(R+f'tall/{n}.png'):J.append((R+f'tall/{n}.png',A+f'bg/{n}_tall.webp',1872 if n in('sp_mountain','sp_samsin','sp_dragonking','sc_shop') else 1440,80))
        if os.path.exists(R+f'twt/{n}.png'):J.append((R+f'twt/{n}.png',A+f'bg/{n}_tall_h1.webp',1080,76))
if 'ev' in what:
    for n in 'well goblin robe gourd tiger tray magpie mirror train fortune sewing wall generator garden karaoke drones library pharmacy'.split():
        J.append((R+f"ev/{BEST.get('ev_'+n,'ev_'+n)}.png",A+f'bg/ev_{n}.webp',1536,82))
        for d,s in (('','_h1'),('_2','_h2')):J.append((R+f'tw/ev_{n}{d}.png',A+f'bg/ev_{n}{s}.webp',1152,78))
        o=A+f'ev/{n}.webp'
        if os.path.exists(o):os.remove(o)
def cells(f,c,r,trim=4):
    """pictures of a sheet: the dark gaps between them are found, not guessed"""
    im=Image.open(f).convert('RGB');g=np.asarray(im).max(-1).astype(int);H,W=g.shape
    def cut(v,n,L):
        o=[0]
        for i in range(1,n):
            m=round(L*i/n);lo,hi=m-40,m+41;s=v[lo:hi];d=np.where(s<=s.min()+4)[0];o.append((lo+d.min(),lo+d.max()+1))
        return o+[L]
    cx=cut(g.mean(0),c,W);cy=cut(g.mean(1),r,H);rg=lambda e,i,n:(0 if i==0 else e[i][1],e[i+1][0] if i<n-1 else e[n]);out=[]
    for y in range(r):
        for x in range(c):
            a,b=rg(cx,x,c);t,u=rg(cy,y,r);q=g[t:u,a:b];ys=np.where(q.mean(1)>7)[0];xs=np.where(q.mean(0)>7)[0]
            if len(ys) and len(xs):a,b,t,u=a+xs.min(),a+xs.max()+1,t+ys.min(),t+ys.max()+1
            out.append(im.crop((a+trim,t+trim,b-trim,u-trim)))
    return out
def cover(im,w,h,fy=.42):
    s=max(w/im.width,h/im.height);im=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS);x=(im.width-w)//2;y=round((im.height-h)*fy);return im.crop((x,y,x+w,y+h))
CARD='slash guard carve smear stab chain|spread press ruin ambush riposte shock|offer chase shield ready swap grind|build warn rest watch yield store|bleed repeat increase rubbing print burst|sever venture dare speed review analyze|deal save refill calm quit remove|copy change comfort unite habit cloud|curious confident order tradition revenge influence|overcome complete climax shower miracle leeway|memory hush predict grow passion sure|endure hope perfect free slip charm|widefoot bighand thinear grit wall handsoff|heat dust barn porridge ankle star|burn worry regret debt type forget|tightlip higheyes sweat ripoff ricepic kindwords|frozen leap snap falter oneafter surge|dodge trap shadow trick smoke hidden|edit proof draft hurry reverse infiltrate'.split('|')
def card(k):
    P=cells(R+f'card/cards_{k+1:02d}.png',*((2,3) if k==16 else (3,2)));S=[]
    for n,p in zip(CARD[k].split(),P):
        if n in('porridge','rest'):p=Image.open(R+f'card/{n}.png').convert('RGB')
        if n=='repeat':p=p.crop((0,0,p.width,round(p.width*338/460))) # keep his head
        cover(p,460,338).save(A+f'c/{n}.webp',quality=84,method=6);S.append((n,p.size))
    return S
def atlas(a):
    src,dst,c,r,cell,hot=a;im=Image.open(src).convert('RGBA');W,H=im.size;q=np.asarray(im).copy();al=q[...,3].astype('float32')/255;al[al<.06]=0;out=Image.new('RGBA',(c*cell,r*cell));cw,ch=W/c,H/r;B=[]
    s=nd.binary_dilation(al>.35,iterations=4);lab,k=nd.label(s);ce=nd.center_of_mass(s,lab,range(1,k+1)) if k else [];own=np.zeros(k+1,int)-1
    for i,(y,x) in enumerate(ce):own[i+1]=min(r-1,int(y/ch))*c+min(c-1,int(x/cw))
    ow=own[lab];ow[(~s)&(al>0)]=-2;q[...,3]=(al*255).astype('uint8')
    for i in range(c*r):
        y,x=divmod(i,c);X0,X1,Y0,Y1=int(max(0,(x-.2)*cw)),int(min(W,(x+1.2)*cw)),int(max(0,(y-.2)*ch)),int(min(H,(y+1.2)*ch));m=ow[Y0:Y1,X0:X1]==i;ys,xs=np.where(m)
        if not len(ys):B.append(None);continue
        x0,x1,y0,y1=max(0,xs.min()-2),xs.max()+3,max(0,ys.min()-2),ys.max()+3;g=q[Y0:Y1,X0:X1].copy();g[(ow[Y0:Y1,X0:X1]>=0)&~m]=0;B.append((X0+x0,Y0+y0,X0+x1,Y0+y1));ic=Image.fromarray(g[y0:y1,x0:x1],'RGBA')
        if hot:# the horror twin keeps the measure of the plain icon, and may reach a little further out
            b=hot[i];k_=min((cell-8)/(b[2]-b[0]),(cell-8)/(b[3]-b[1]));cx=(b[0]+b[2])/2;cy=(b[1]+b[3])/2;ox=(X0+x0-cx)*k_+cell/2;oy=(Y0+y0-cy)*k_+cell/2;w_,h_=max(1,round(ic.width*k_)),max(1,round(ic.height*k_));f=min(1,cell/max(w_,1),cell/max(h_,1));w_,h_=max(1,round(w_*f)),max(1,round(h_*f));ox=min(max(ox,0),cell-w_);oy=min(max(oy,0),cell-h_);ic=ic.resize((w_,h_),Image.LANCZOS);t=Image.new('RGBA',(cell,cell));t.paste(ic,(round(ox),round(oy)));out.paste(t,(x*cell,y*cell),t)
        else:
            k_=min((cell-8)/ic.width,(cell-8)/ic.height);ic=ic.resize((max(1,round(ic.width*k_)),max(1,round(ic.height*k_))),Image.LANCZOS);out.paste(ic,(x*cell+(cell-ic.width)//2,y*cell+(cell-ic.height)//2),ic)
    out.save(dst,quality=90,method=6,alpha_quality=95);return B
ICON=[('relics_1b','relics_1',6,4,128),('relics_2b','relics_2',6,4,128),('potions','potions',4,4,144),('relics_3','relics_3',6,4,128),('potions_2','potions_2',4,4,144),('icons_status','icons_status',6,4,128),('icons_status_2b','icons_status_2',6,4,128),('icons_map','icons_map',4,2,160),('icons_map_2','icons_map_2',4,2,160),('icons_hud','icons_hud',3,2,160)]
if __name__=='__main__':
    with ProcessPoolExecutor(2) as x:
        if J:print(sum(k for _,k in x.map(put,J)),'KB in',len(J),'scenes')
        if 'card' in what:
            for s in x.map(card,range(19)):print(' '.join(f'{n}{z}' for n,z in s))
        if 'icon' in what:
            for s,d,c,r,cell in ICON:B=atlas((R+f'icon/{s}.png',A+f'ui/{d}.webp',c,r,cell,None));T=atlas((R+f'icon/{d}_v.png',A+f'ui/{d}_h.webp',c,r,cell,B));print(d,sum(b is not None for b in B),sum(b is not None for b in T))
    if 'story' in what:
        P=cells(R+'bg/story_1.png',2,2)+cells(R+'bg/story_2.png',2,2);P[6]=Image.open(R+'bg/story_7_b.png').convert('RGB')
        for i in (0,1,2,3,4,5,7):P[i]=Image.open(R+f'bg/story_{i+1}n.png').convert('RGB')
        for i,p in enumerate(P):p.resize((min(1440,p.width),round(min(1440,p.width)*p.height/p.width)),Image.LANCZOS).save(A+f'ev/story_{i+1}.webp',quality=84,method=6);print(i+1,p.size)
    if 'mem' in what: # the eight pages of the book of memories
        for i in range(1,9):p=Image.open(R+f'bg/mem_{i}.png').convert('RGB');p.resize((1200,800),Image.LANCZOS).save(A+f'ev/mem_{i}.webp',quality=84,method=6)
        print('memories')

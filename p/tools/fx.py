# fx.py : painted effects -> ui/fx_*.webp, ui/ex_*.webp (six phases, 3 x 2 cells of 384), loose pieces -> ui/bits.webp, blade trails -> ui/stroke.webp
import os,json,numpy as np,cv2
from PIL import Image
R='/home/claude/g/p/raw/fx/';A='/home/claude/g/app/img/ui/';D='/home/claude/g/app/data/art.json'
ROW={'A':'fx_cut fx_cut2 fx_cut3 fx_cross','B':'fx_thrust fx_claw fx_heavy fx_quake','C':'fx_guard fx_break fx_burst fx_blocks','D':'fx_fire fx_heal fx_soak fx_curse','E':'fx_up fx_down fx_right fx_stamp','F':'fx_death fx_smoke fx_inkspike fx_paper','G':'ex_bell ex_bite ex_breath ex_fan','H':'ex_foxfire ex_fur ex_ink ex_iron','I':'ex_pages ex_shadow ex_sleeve ex_spear','J':'ex_thread ex_water ex_hole fx_hollow'}
def ss(x,a,b):t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
def lev(a):
    """the painted black is not quite black: take it away, per cell"""
    m=a.max(-1);b=np.percentile(m,35)+3;k=np.clip((m-b)/np.maximum(m,1),0,1)[...,None];return np.clip(a*k*1.06,0,255)
def soft(q,n):
    """some paintings reach the border of their cell and end there in a straight cut (a floor, a beam, vines). Such a side fades out, so no box shows in the game"""
    f=SOFT.get(n);m=q.max(-1);h,w=m.shape;ys,xs=np.where(m>20)
    if not f or len(ys)<80:return q
    x0,x1,y0,y1=np.percentile(xs,.3),np.percentile(xs,99.7),np.percentile(ys,.3),np.percentile(ys,99.7);yy,xx=np.mgrid[0:h,0:w].astype('float32');bw,bh=x1-x0,y1-y0;k=np.ones_like(m);hit=[]
    for s,a,l,c in (('L',m[:,int(x0)+1:int(x0)+5],bh,(xx-x0)/(bw*f)),('R',m[:,int(x1)-5:int(x1)-1],bh,(x1-xx)/(bw*f)),('T',m[int(y0)+1:int(y0)+5].T,bw,(yy-y0)/(bh*f)),('B',m[int(y1)-5:int(y1)-1].T,bw,(y1-yy)/(bh*f))):
        if (a.mean(-1)>(20 if n=='ex_shadow' else 34)).sum()>l*.11 and not(n in('fx_cut2','fx_thrust') and s in 'TB'):k*=ss(c,0,1);hit.append(s)
    if hit:CUTS.setdefault(n,[]).append(''.join(hit))
    return q*k[...,None]
CUTS={};SOFT={'fx_quake':.46,'fx_heavy':.46,'fx_up':.3,'fx_heal':.24,'fx_fire':.2,'fx_curse':.2,'fx_cut2':.2,'fx_thrust':.2,'ex_shadow':.24,'ex_breath':.16};TOP={'fx_down':.145,'fx_heal':.1} # pieces of the row above
def sheets():
    for k,names in ROW.items():
        im=np.asarray(Image.open(R+k+'.png').convert('RGB')).astype('float32');H,W=im.shape[:2];cw,ch=W/6,H/4
        for r,n in enumerate(names.split()):
            out=np.zeros((768,1152,3),'float32')
            for c in range(6):
                q=lev(im[round(r*ch):round((r+1)*ch),round(c*cw):round((c+1)*cw)]);h,w=q.shape[:2];yy,xx=np.mgrid[0:h,0:w];d=np.minimum(np.minimum(xx,w-1-xx)/w,np.minimum(yy,h-1-yy)/h);q*=ss(d,.0,.07)[...,None];t=TOP.get(n);q=q*ss(yy/h,t-.02,t+.03)[...,None] if t else q;q=soft(q,n) # soft towards the border of the cell
                q=cv2.resize(q,(384,384),interpolation=cv2.INTER_AREA);y,x=(c//3)*384,(c%3)*384;out[y:y+384,x:x+384]=q
            Image.fromarray(np.clip(out,0,255).astype('uint8')).save(A+n+'.webp',quality=86,method=6)
    print('softened',CUTS)
    # single stills for older names: one good phase of several effects
    pick={'fx_ink':[('fx_burst',2),('fx_stamp',2),('fx_soak',2),('fx_break',3),('fx_fire',2),('fx_guard',2)],'fx_slash':[('fx_cut',2),('fx_cut2',2),('fx_claw',2),('fx_cut3',2),('fx_thrust',2),('fx_curse',2)]}
    for n,L in pick.items():
        o=Image.new('RGB',(1152,768))
        for i,(s,c) in enumerate(L):
            q=Image.open(A+s+'.webp').convert('RGB');o.paste(q.crop(((c%3)*384,(c//3)*384,(c%3)*384+384,(c//3)*384+384)),((i%3)*384,(i//3)*384))
        o.save(A+n+'.webp',quality=86,method=6)
G=[('bits1',['glass','spark','ember','stone','metal']),('bits2',['oil','paper','tape','smoke','neon']),('bits3',['hollow','water','leaf','rust','block'])]
def bits():
    S=96;cols=16;cells=[];names=[]
    for f,L in G:
        im=Image.open(R+f+'.png').convert('RGBA');a=np.asarray(im).astype('float32').copy();H,W=a.shape[:2];al=a[...,3]/255;al[al<.05]=0
        lab_n,lab,st,ce=cv2.connectedComponentsWithStats(cv2.dilate((al>.3).astype('uint8'),np.ones((9,9),'uint8')));cw,ch=W/8,H/5;own=np.full(lab_n,-1)
        for i in range(1,lab_n):own[i]=min(4,int(ce[i][1]/ch))*8+min(7,int(ce[i][0]/cw))
        ow=own[lab]
        for r,n in enumerate(L):
            names.append(n)
            for c in range(8):
                m=(ow==r*8+c)&(al>.05);ys,xs=np.where(m)
                if len(ys)<20:cells.append(None);continue
                y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1;q=a[y0:y1,x0:x1].copy();q[...,3]*=m[y0:y1,x0:x1]
                if n in('spark','neon','glass','smoke'): # these take the color of the one who loses them
                    l=(q[...,:3].max(-1)*.8+q[...,:3].mean(-1)*.2);l=np.clip(l/np.percentile(l[q[...,3]>100],97)*250,0,255);q[...,:3]=l[...,None]
                if n=='smoke':q[...,3]*=.8
                p=Image.fromarray(np.clip(q,0,255).astype('uint8'),'RGBA');k=(S-8)/max(p.size);p=p.resize((max(1,round(p.width*k)),max(1,round(p.height*k))),Image.LANCZOS);o=Image.new('RGBA',(S,S));o.paste(p,((S-p.width)//2,(S-p.height)//2),p);cells.append(o)
    rows=-(-len(cells)//cols);O=Image.new('RGBA',(cols*S,rows*S));g={}
    for i,c in enumerate(cells):
        if c is None:c=next(x for x in cells[i//8*8:i//8*8+8] if x is not None)
        O.paste(c,((i%cols)*S,(i//cols)*S))
    for i,n in enumerate(names):g[n]=[i*8,8]
    # names the code already uses
    g.update(drop=g['oil'],fleck=g['spark'],shard=g['paper'],wisp=g['smoke'],petal=g['glass'],strip=g['tape'],wood=g['metal'],red=g['neon']);O.save(A+'bits.webp',quality=90,method=6,alpha_quality=95)
    d=json.load(open(D));d['bits']={'cols':cols,'rows':rows,'g':g};json.dump(d,open(D,'w'),ensure_ascii=False,separators=(',',':'));print('bits',O.size,rows,names)
def stroke():
    a=np.asarray(Image.open(R+'streak.png').convert('RGB')).astype('float32');H=a.shape[0];o=[]
    for p in (a[:H//2],a[H//2:]):
        m=p.max(-1);ys,xs=np.where(m>60);y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1;q=cv2.resize(lev(p[y0:y1,x0:x1]),(1700,206),interpolation=cv2.INTER_AREA);o.append(np.pad(q,((2,2),(0,0),(0,0))))
    q=np.concatenate(o);al=q.max(-1);c=q/np.maximum(al[...,None],1)*255;Image.fromarray(np.dstack([np.clip(c,0,255),al]).astype('uint8'),'RGBA').save(A+'stroke.webp',quality=90,method=6,alpha_quality=95);print('stroke',q.shape)
if __name__=='__main__':sheets();bits();stroke();print(len([f for f in os.listdir(A) if f.startswith(('fx_','ex_'))]),'effects')

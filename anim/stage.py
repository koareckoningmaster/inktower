# stage.py: builds the first and last pictures of every clip in clips.json on flat green, all bodies at one size, feet on one line.
#   python3 stage.py [names]   ->  start/<clip>_a.png, start/<clip>_b.png and layout.json (where the feet are, how big the body is)
import json,sys,os,glob
import numpy as np
from PIL import Image
G='/home/claude/g/';U=json.load(open(G+'app/img/units.json'));P=json.load(open(G+'gpt/pose1.json'));GREEN=(0,177,64)
C=json.load(open(G+'anim/clips.json'));LF=G+'anim/layout.json';LAY=json.load(open(LF)) if os.path.exists(LF) else {}
SZ={'4:3':(1104,832),'16:9':(1280,720),'1:1':(960,960),'3:4':(832,1104)}
def src(n):
    f=G+f'gpt/src/{n}.png'
    if not os.path.exists(f):raise SystemExit('no '+n)
    return f
def body(n):
    """the cut-out figure and its body height factor: same body, same size in every pose"""
    im=Image.open(src(n)).convert('RGBA');a=np.asarray(im)[...,3];ys,xs=np.where(a>30);im=im.crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1));return im
def frame(n,base,W,H,h,x,y):
    """h: height of the standing body in pixels"""
    im=body(n);b=body(base);k=h/b.height   # source pixels of the base to canvas
    # units.json: [w,h,foot x,gap,scale]; POSE brings another drawing to the same body size
    ub,un=U[base],U[n];s=k*(1 if n==base else P.get(n,1))
    im=im.resize((max(1,round(im.width*s)),max(1,round(im.height*s))),Image.LANCZOS)
    band=np.asarray(im)[...,3][int(im.height*.93):]>120;bx=np.where(band.any(0))[0];foot=(bx.min()+bx.max())/2 if len(bx) else im.width/2
    bg=Image.new('RGBA',(W,H),GREEN+(255,));ox,oy=round(W*x-foot),round(H*y-im.height)
    if ox<4 or oy<4 or ox+im.width>W-4 or oy+im.height>H-2:print('   tight',n,(ox,oy,ox+im.width,oy+im.height),(W,H))
    bg.alpha_composite(im,(max(0,ox),max(0,oy)),(max(0,-ox),max(0,-oy)));return bg.convert('RGB')
if __name__=='__main__':
    os.makedirs(G+'anim/start',exist_ok=True);only=sys.argv[1:]
    for c in C:
        n=c['id']
        if c.get('lay') or (only and n not in only):continue
        W,H=SZ[c.get('ar','4:3')];h=round(H*c.get('h',.6));x=c.get('x',.62);y=c.get('y',.93);b=c['unit']
        frame(c.get('a',b),b,W,H,h,x,y).save(G+f'anim/start/{n}_a.png');(Image.new('RGB',(W,H),GREEN) if c.get('b')=='-' else frame(c.get('b',b),b,W,H,h,c.get('x2',x),y)).save(G+f'anim/start/{n}_b.png')
        LAY[n]={'W':W,'H':H,'h':h,'x':x*W,'y':y*H,'unit':b}
    LAY['hero_atk']={'W':1024,'H':1024,'h':614,'x':368.5,'y':957,'unit':'hero_idle'}
    json.dump(LAY,open(LF,'w'),indent=0);print(len(LAY),'clips laid out')

# look.py out.jpg [n=10] clip clip ...: one row per clip, n frames spread by how much moves, numbered. Cropped to what the clip uses.
import sys,numpy as np
from PIL import Image,ImageDraw
sys.path.insert(0,'/home/claude/g/anim')
from cut import frames
def energy(F):
    s=F[:,::6,::6].astype('int16');d=np.abs(np.diff(s,axis=0)).mean((1,2,3));return d
def pick(F,n):
    d=energy(F);d=np.minimum(d,np.percentile(d,92))+d.mean()*.12;c=np.concatenate([[0],np.cumsum(d)]);t=np.linspace(0,c[-1],n);return [int(np.argmin(abs(c-x))) for x in t]
if __name__=='__main__':
    a=sys.argv[2:];n=10
    if a[0].isdigit():n=int(a[0]);a=a[1:]
    cw=1960//n;rows=[]
    for c in a:
        F=frames(f'/home/claude/g/anim/v/{c}.mp4');ids=pick(F,n);H,W=F.shape[1:3];ch=round(cw*H/W);r=Image.new('RGB',(cw*n,ch));d=ImageDraw.Draw(r)
        for i,k in enumerate(ids):r.paste(Image.fromarray(F[k]).resize((cw,ch),Image.LANCZOS),(i*cw,0));d.text((i*cw+3,2),str(k),fill=(255,255,255))
        d.text((3,ch-12),c,fill=(255,255,120));rows.append(r)
    O=Image.new('RGB',(cw*n,sum(r.height+3 for r in rows)));y=0
    for r in rows:O.paste(r,(0,y));y+=r.height+3
    O.save(sys.argv[1],quality=86);print(O.size)

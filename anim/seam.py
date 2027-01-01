# seam.py: how well the first and last frame of every drawn move match the standing picture (shape and color)
import json,sys,numpy as np
from PIL import Image
G='/home/claude/g/app/';A=json.load(open(G+'data/anim.json'));R=json.load(open(G+'data/art.json'));U=json.load(open(G+'img/units.json'));P=R.get('pose',{})
S=300;W,H=900,560;FX,FY=450,480
def put(im,x,y,w,h):
    c=Image.new('RGBA',(W,H));w,h=max(1,round(w)),max(1,round(h));c.alpha_composite(im.resize((w,h),Image.LANCZOS),(0,0)) if False else c.paste(im.resize((w,h),Image.LANCZOS),(round(x),round(y)));return np.asarray(c).astype(float)
def still(n):
    m=U[n];k=S/(m[1]/m[4]);w,h=m[0]/m[4]*k,m[1]/m[4]*k;fx=m[2]/m[0];pb=max(0,(m[3] or 0)-1)/m[4]*k;return put(Image.open(G+f'img/u/{n}.webp').convert('RGBA'),FX-fx*w,FY+pb-h,w,h)
def frame(n,i,sh):
    d=A[n];f=d['f'][i];k=S/d['b'];return put(sh.crop((f[0],f[1],f[0]+f[2],f[1]+f[3])),FX+f[4]*k,FY+f[5]*k-f[3]*k,f[2]*k,f[3]*k)
def cmp(a,b):
    x,y=a[...,3]>110,b[...,3]>110;i=(x&y).sum();u=(x|y).sum();m=x&y;d=np.abs(a[...,:3]-b[...,:3])[m].mean();l=(b[...,:3].mean(2)-a[...,:3].mean(2))[m].mean()
    ya,yb=np.where(x.any(1))[0],np.where(y.any(1))[0];xa,xb=np.where(x.any(0))[0],np.where(y.any(0))[0];return i/u,d,l,yb[0]-ya[0],yb[-1]-ya[-1],xb[0]-xa[0],xb[-1]-xa[-1]
if __name__=='__main__':
    L=[]
    for n in A:
        b=n.rsplit('_',1)[0];b='hero_idle' if b=='hero' else b;s=still(b);sh=Image.open(G+f'img/a/{n}.webp').convert('RGBA');L.append((n,'first',*cmp(s,frame(n,0,sh))))
        if not n.endswith(('_die','_run')):L.append((n,'last',*cmp(s,frame(n,len(A[n]['f'])-1,sh))))
    L.sort(key=lambda q:q[2]);print('name when IoU colordiff lightdiff top bottom left right')
    for q in L[:int(sys.argv[1]) if len(sys.argv)>1 else 60]:print(q[0].ljust(24),q[1].ljust(5),*[f'{v:6.2f}' if isinstance(v,float) else f'{v:4d}' for v in q[2:]])
    v=np.array([q[2] for q in L]);print('median IoU',np.median(v),'colordiff',np.median([q[3] for q in L]))

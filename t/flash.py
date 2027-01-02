# flash.py name: how often large parts of the picture flash (after the rule of three: changes of 10% of the light and more over a quarter of the picture)
import sys,glob,numpy as np
from PIL import Image
F=sorted(glob.glob(f'/home/claude/mov/{sys.argv[1]}/*.jpg'));L=[]
for f in F:
    a=np.asarray(Image.open(f).convert('RGB').resize((64,36),Image.BOX)).astype('float32')/255;a=np.where(a<=.04045,a/12.92,((a+.055)/1.055)**2.4);L.append(a@np.array([.2126,.7152,.0722]))
L=np.stack(L);n=len(L);ext=L[0].copy();dr=np.zeros(L[0].shape,int);ev=[]
for i in range(1,n):
    d=L[i]-ext;up=(d>=.1)&(np.minimum(L[i],ext)<.8);dn=(d<=-.1)&(np.minimum(L[i],ext)<.8)
    # the extreme follows the light in its own direction
    nu=up&(dr<=0);nd=dn&(dr>=0);ev.append((nu.mean(),nd.mean()));dr[nu]=1;dr[nd]=-1;ext=np.where(nu|nd,L[i],np.where((dr>0)&(L[i]>ext)|(dr<0)&(L[i]<ext)|(dr==0)&(np.abs(d)<.02),L[i],ext))
ev=np.array(ev);print('largest area changing at once: up %.2f down %.2f'%(ev[:,0].max(),ev[:,1].max()))
# add up what changes within 3 pictures
k=np.ones(3);U=np.convolve(ev[:,0],k,'same');D=np.convolve(ev[:,1],k,'same');T=[];last=0;t0=-9
for i in range(len(U)):
    s=1 if U[i]>=.25 and U[i]>=D[i] else -1 if D[i]>=.25 else 0
    if s and (s!=last or i-t0>8):T.append((i/30,s));last=s;t0=i
    elif s:t0=i
T=np.array([t for t,s in T]);print('changes over a quarter of the picture:',len(T),np.round(T,1).tolist()[:80])
w=[(t,int(((T>=t)&(T<t+1)).sum())) for t in T];w.sort(key=lambda x:-x[1]);print('most in one second:',w[:6],'= flashes',(w[0][1] if w else 0)/2)

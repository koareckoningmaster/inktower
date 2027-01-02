# reg.py : throws out what the old world left behind and writes the lists the game reads (data/art.json): which pictures exist, the color of every figure, where its body is
import os,json,sys,colorsys,numpy as np
from PIL import Image
sys.path.insert(0,'/home/claude/g/anim')
from core import core
A='/home/claude/g/app/';R=json.load(open(A+'data/art.json'));U=json.load(open(A+'img/units.json'));M=json.load(open(A+'img/masks.json'));N=json.load(open(A+'data/anim.json'))
for n in [k for k in N if k.endswith('_die')]: # the first drawing of the fall is also how a figure takes a blow
    d=N[n];f=list(d['f'][0]);f[6]=200;N[n[:-4]+'_hurt']={'sw':d['sw'],'sh':d['sh'],'b':d['b'],'f':[f],'k':1,'u':n}
json.dump(N,open(A+'data/anim.json','w'),separators=(',',':'))
base=[f[:-4] for f in os.listdir('/home/claude/g/p/raw/real')]
keep=set(base)|{f'g{k}_{b}' for b in base for k in (1,2)}|{n for n in U if n[0]=='m' and n[1:2].isdigit() or n.startswith('boss_last')}
U={k:v for k,v in U.items() if k in keep};M={k:v for k,v in M.items() if k in U}
gone=0
for f in os.listdir(A+'img/u'):
    if f[:-5] not in U:os.remove(A+'img/u/'+f);gone+=1
for f in os.listdir(A+'img/a'):
    n=f[:-5]
    if n.endswith('_hurt'):continue
    if n not in N and not(n[:2] in('g_','m_') and N.get(n[2:],{}).get(n[0])):os.remove(A+'img/a/'+f);gone+=1
json.dump(U,open(A+'img/units.json','w'),separators=(',',':'));json.dump(M,open(A+'img/masks.json','w'),separators=(',',':'))
def lst(d):return sorted(f[:-5] for f in os.listdir(A+'img/'+d) if f.endswith('.webp'))
for k in ('ui','c','bg','ev'):R[k]=lst(k)
# the color that belongs to a figure: its strongest one, not the skin
def tone(n):
    a=np.asarray(Image.open(A+f'img/u/{n}.webp').convert('RGBA').resize((160,240))).astype(float);m=a[...,3]>200;c=a[m][:,:3]/255;mx=c.max(1);mn=c.min(1);s=(mx-mn);w=np.clip(s-.16,0,1)**1.5*np.clip(mx,.2,1)
    h=np.array([colorsys.rgb_to_hsv(*q)[0] for q in c[::3]]);w3=w[::3].copy();skin=(h>.015)&(h<.095)&(s[::3]<.42);w3[skin]*=.12;H=np.bincount((h*24).astype(int)%24,weights=w3,minlength=24);H=H+.5*np.roll(H,1)+.5*np.roll(H,-1);k=int(H.argmax());q=np.abs(((h*24-k-.5+12)%24)-12)<1.4;W=(w3*q)
    if W.sum()<1e-3:return [.6,.62,.7]
    r=(c[::3]*W[:,None]).sum(0)/W.sum();r=r/r.max();g=r.mean();r=np.clip(g+(r-g)*1.35,0.06,1);return [round(float(v),2) for v in r]
OWN=json.load(open('/home/claude/g/p/tools/tone.json')) if os.path.exists('/home/claude/g/p/tools/tone.json') else {}
R['tone']={n:OWN.get(n) or tone(n) for n in sorted(base)};R['tone']['boss_last']=R['tone']['boss_mukwang'];R['pose']={};B={}
for n,m in U.items():
    if n.startswith('g') or n[0]=='m':continue
    im=np.asarray(Image.open(A+f'img/u/{n}.webp').convert('RGBA'))[...,3]/255.;H,W=im.shape;pb=max(0,(m[3] or 0)-1);B[n]=core(im,m[2],H-pb,m[1])
R['box']=B;json.dump(R,open(A+'data/art.json','w'),ensure_ascii=False,separators=(',',':'))
print(len(U),'figures',gone,'old files gone',{k:len(R[k]) for k in ('ui','c','bg','ev')});print(R['tone']);print(B)

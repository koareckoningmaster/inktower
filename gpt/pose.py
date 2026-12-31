# how big is the same body in each drawing? first guess from the area of ink, then checked by eye
import json,numpy as np,sys
from PIL import Image
A='/home/claude/g/app/img/';U=json.load(open(A+'units.json'))
def area(n):
    w,h,fx,gap,sc=U[n];a=np.asarray(Image.open(A+f'u/{n}.webp').convert('RGBA'))[...,3]>110;return a.sum()/sc/sc
out={}
for n in sorted(U):
    base=n.rsplit('_',1)[0]
    b='hero_idle' if n.startswith('hero_') else base
    if n==b or b not in U:continue
    out[n]=round((area(b)/area(n))**.5,3)
json.dump(out,open('pose0.json','w'))
print(' '.join(f'{k}:{v}' for k,v in out.items()))

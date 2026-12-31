# wisp.py: a goblin fire is all flame. Grey ribbons in its pictures take the blue of the flame; only the white hot parts stay white.
# reads the finished stills from wisp0/ (made by tint.py) and writes them into the game. anim/cel.py uses ice() for the clips.
import numpy as np,glob,os
from PIL import Image
def ss(x,a,b):
    t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
def ice(a):
    a=a.astype('float32');mx=a.max(-1);s=(mx-a.min(-1))/(mx+4);l=a@np.array([.3,.59,.11],'float32');w=((1-ss(s,.24,.48))*(1-.6*ss(l,185,245))*.88)[...,None]
    return a*(1-w)+np.clip(l[...,None]*np.array([.60,.94,1.18],'float32')+np.array([0,8,20.],'float32'),0,255)*w
if __name__=='__main__':
    for f in glob.glob('/home/claude/g/gpt/wisp0/*.webp'):
        q=np.asarray(Image.open(f).convert('RGBA'));o=np.dstack([ice(q[...,:3]),q[...,3]]).clip(0,255).astype('uint8');Image.fromarray(o,'RGBA').save('/home/claude/g/app/img/u/'+os.path.basename(f),quality=88,method=6,alpha_quality=92);print(os.path.basename(f))

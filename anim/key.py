# key.py: puts a cut-out figure on flat green, the first picture of a clip. key.py name out [height share] [x share] [canvas]
import sys
from PIL import Image
import numpy as np
S='/home/claude/g/gpt/src/';P3='/home/claude/g/gpt/p3/'
GREEN=(0,177,64)
def find(n):
    import glob,os
    for f in [S+n+'.png']+glob.glob(P3+'*/'+n+'.png'):
        if os.path.exists(f):return f
    raise SystemExit('no '+n)
def start(n,out,hs=.78,xs=.5,C=1024,ref=None):
    im=Image.open(find(n)).convert('RGBA');a=np.asarray(im)[...,3];ys,xs_=np.where(a>30);box=(xs_.min(),ys.min(),xs_.max()+1,ys.max()+1);im=im.crop(box)
    s=hs*C/im.height
    if ref:s=ref
    im=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS)
    band=np.asarray(im)[...,3][int(im.height*.93):]>120;bx=np.where(band.any(0))[0];foot=(bx.min()+bx.max())/2 if len(bx) else im.width/2
    bg=Image.new('RGBA',(C,C),GREEN+(255,));bg.alpha_composite(im,(round(C*xs-foot),round(C*.935-im.height)));bg.convert('RGB').save(out);print(n,im.size,'scale',round(s,4),'foot',round(foot))
    return s
if __name__=='__main__':
    a=sys.argv;start(a[1],a[2],float(a[3]) if len(a)>3 else .78,float(a[4]) if len(a)>4 else .5)

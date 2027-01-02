# faces.py : the last boss with the look of the hero: m1 he wears him, m2 a choir of him in the robe, m3 his burned coat, m4 his face on every phone.
# They are painted over the boss's own picture, so they get his measure; each one is moved by the few pixels that make the outlines meet.
import sys,json,numpy as np
from PIL import Image
sys.path.insert(0,'/home/claude/g/p/tools')
import units as U
R='/home/claude/g/p/raw/'
def best(a,b):
    k=4;A=a[::k,::k].astype('float32');B=b[::k,::k].astype('float32');r=None
    for dy in range(-5,6):
        for dx in range(-5,6):
            q=np.roll(np.roll(A,dy,0),dx,1);v=(q*B).sum()/np.maximum(q,B).sum()
            if r is None or v>r[0]:r=(v,dx*k,dy*k)
    return r
def go(base,src,out):
    im0,a0=U.clean(Image.open(R+'real/'+base+'.png').convert('RGBA'));foot,bl=U.feet(a0);sc=U.META[base][4]
    im,a=U.clean(Image.open(R+src).convert('RGBA'));assert im.size==im0.size,(im.size,im0.size);v,dx,dy=best(a>.5,a0>.5);U.save(im,a,U.box(a),sc,out,foot-dx,bl-dy);print('   overlap %.3f moved'%v,dx,dy)
if __name__=='__main__':
    for n,f in enumerate(['b1c','b3','b4','b5'],1):go('boss_mukwang',f'mirror/{f}.png',f'm{n}_boss_mukwang')
    json.dump(U.META,open(U.A+'units.json','w'),separators=(',',':'));json.dump(U.MASK,open(U.A+'masks.json','w'),separators=(',',':'))

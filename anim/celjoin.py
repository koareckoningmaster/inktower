# celjoin.py: all frame lists into one file for the game (with the place of the body in every frame, see core.py), and the pose sizes into art.json
import json,glob,os,numpy as np
from PIL import Image
from concurrent.futures import ProcessPoolExecutor
from core import core
G='/home/claude/g/'
def one(f):
    n=os.path.basename(f)[:-5];w=G+f'app/img/a/{n}.webp'
    if not os.path.exists(w):return None
    j=json.load(open(f));src=j.pop('src',None);c=G+f'anim/out/{n}.core';C=None
    if os.path.exists(c) and os.path.getmtime(c)>os.path.getmtime(w):C=json.load(open(c))
    if not C or len(C)!=len(j['f']):
        a=np.asarray(Image.open(w).convert('RGBA'))[...,3]/255.;C=[core(a[q[1]:q[1]+q[3],q[0]:q[0]+q[2]],-q[4],q[3]-q[5],j['b']) if q[2]>4 and q[3]>4 else [1000,0,0,200] for q in j['f']];json.dump(C,open(c,'w'))
    j['f']=[q[:7]+k for q,k in zip(j['f'],C)];return n.replace('hero_idle','hero'),j
if __name__=='__main__':
    with ProcessPoolExecutor(2) as ex:O=dict(x for x in ex.map(one,sorted(glob.glob(G+'anim/out/*.json'))) if x)
    json.dump(O,open(G+'app/data/anim.json','w'),separators=(',',':'));print(len(O),'moves',os.path.getsize(G+'app/data/anim.json')//1000,'KB')
    A=json.load(open(G+'app/data/art.json'));P=json.load(open(G+'gpt/pose1.json'));A['pose']=P;json.dump(A,open(G+'app/data/art.json','w'),ensure_ascii=False,separators=(',',':'))

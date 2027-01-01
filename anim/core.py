# core.py: where the body of a picture is, without cloth, smoke and weapons: how high the head is, where head and feet stand sideways, how broad the body is.
# All numbers in thousandths of the standing height, measured from the point on the ground. Used to blend one picture into the next.
import numpy as np,cv2
def core(al,fx,fy,h):
    """al: alpha 0..1, (fx,fy): the ground point in it, h: standing height in its pixels"""
    k=min(1,150/h);a=cv2.resize(al.astype('float32'),None,fx=k,fy=k,interpolation=cv2.INTER_AREA) if k<1 else al.astype('float32');fx,fy,h=fx*k,fy*k,h*k
    s=(a>.5).astype('uint8');r=max(1,int(round(h*.016)));e=cv2.erode(cv2.copyMakeBorder(s,r,r,r,r,cv2.BORDER_CONSTANT),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1)))[r:-r,r:-r]
    if e.sum()<.02*h*h:e=s
    if e.sum()<12:return [1000,0,0,200]
    ys,xs=np.nonzero(e);o=np.argsort(ys);c=int(len(ys)*.02);top=ys[o[c]];H=max(1,fy-top);hd=ys<=top+.2*H;ft=ys>=fy-.24*H
    if ft.sum()<5:ft=ys>=np.percentile(ys,80)
    a_,b_=xs[hd].mean(),xs[ft].mean();t=np.clip((fy-ys)/H,0,1);w=2*(xs-(b_+(a_-b_)*t)).std() # breadth across the axis of the body, so leaning over does not count as growing fat
    f=1000/h;return [int(round(H*f)),int(round((a_-fx)*f)),int(round((b_-fx)*f)),int(round(max(20*h/1000,w)*f))]
if __name__=='__main__':
    # the standing pictures and poses -> app/data/art.json "box"
    import json
    from PIL import Image
    G='/home/claude/g/app/';U=json.load(open(G+'img/units.json'));R=json.load(open(G+'data/art.json'));P=R['pose'];B={}
    for n,m in U.items():
        base=n
        if n not in('hero_idle',) and '_' in n:
            q=n.rsplit('_',1)[0]
            if n.startswith('hero_'):base='hero_idle'
            elif q in U:base=q
        b=U[base];im=np.asarray(Image.open(G+f'img/u/{n}.webp').convert('RGBA'))[...,3]/255.;H,W=im.shape;k=1/(b[1]/b[4])*float(P.get(n,1));hh=m[1]/m[4]*k;pb=max(0,(m[3] or 0)-1)/m[4]*k
        px=H/hh;B[n]=core(im,m[2]/m[0]*W,H-pb*px,px)
    R['box']=B;json.dump(R,open(G+'data/art.json','w'),ensure_ascii=False,separators=(',',':'));print(len(B),{k:B[k] for k in list(B)[:6]},B['hero_idle'])

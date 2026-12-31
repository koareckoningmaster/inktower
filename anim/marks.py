# marks.py: finds the moments of every clip: a start, s the blow begins, h it lands (one per blow), c the way back begins, b end. Writes auto.json; marks.json holds corrections made by eye.
import sys,json,os,numpy as np
sys.path.insert(0,'/home/claude/g/anim')
from cut import frames
G='/home/claude/g/anim/';C=json.load(open(G+'clips.json'));LAY=json.load(open(G+'layout.json'))
def curves(n):
    F=frames(G+f'v/{n}.mp4')[:,::3,::3].astype('int16');r,g,b=F[...,0],F[...,1],F[...,2];al=(g-np.maximum(r,b))<45
    al[:,:,:3]=0;al[:,:,-3:]=0
    d=np.abs(np.diff(F,axis=0)).mean((1,2,3));d=np.concatenate([d,[d[-1]]])
    H,W=al.shape[1:];L=[];R=[];T=[];A=[]
    for m in al:
        c=m.sum(0);xs=np.where(c>1)[0];ys=np.where(m.sum(1)>1)[0]
        L.append(xs[0]/W if len(xs) else np.nan);R.append(xs[-1]/W if len(xs) else np.nan);T.append(ys[0]/H if len(ys) else np.nan);A.append(m.mean())
    return d,np.array(L),np.array(R),np.array(T),np.array(A),al
def smooth(x,k=3):
    return np.convolve(np.pad(x,k//2,'edge'),np.ones(k)/k,'valid')
def find(n,hero):
    d,L,R,T,A,al=curves(n);N=len(d);ds=smooth(d,3);pk=ds[2:].max();act=np.where(ds>max(.10,pk*.10))[0];act=act[act>1];a=max(0,int(act[0])-1);b=min(N-1,int(act[-1])+2)
    x=(R if hero else 1-L);x=np.nan_to_num(x,nan=np.nanmin(x));x0=np.median(x[:3]);top=x[a:b+1].max();rg=top-x0
    hs=[]
    if rg>.02:
        up=x>=x0+rg*.9;i=a
        while i<=b:
            if up[i]:
                hs.append(i)
                j=i
                while j<=b and x[j]>x0+rg*.62:j+=1
                i=j
            else:i+=1
    h=hs[0] if hs else int(np.argmax(ds))
    lo=pk*.28;s=h
    while s>a and (ds[s-1]>lo or h-s<3):s-=1
    s=min(s,max(a,h-2))
    # way back: after the last blow, the first moment the figure starts to move again
    last=hs[-1] if hs else h;c=last+1;q=ds[last:b+1]
    while c<b-3 and x[c]>x0+rg*.8:c+=1
    return dict(a=a,s=int(s),h=[int(v) for v in hs] or [int(h)],c=int(min(c,b-2)),b=b,rg=round(float(rg),2))
if __name__=='__main__':
    O={}
    for c in C:
        n=c['id']
        if not os.path.exists(G+f'v/{n}.mp4'):continue
        if '_atk' in n or n in('hero_stab','hero_spin','hero_throw','hero_ink'):O[n]=find(n,n.startswith('hero'))
        else:
            d,L,R,T,A,al=curves(n);ds=smooth(d,3);pk=ds[2:].max();act=np.where(ds>max(.10,pk*.10))[0];act=act[act>1];a=max(0,int(act[0])-1);b=min(len(d)-1,int(act[-1])+2)
            df=(al!=al[0]).mean((1,2));p=int(np.argmax(smooth(df,3)[a:b+1]))+a;q=a
            while q<p and df[q]<df[p]*.86:q+=1
            z=p
            while z<b and df[z]>df[p]*.72:z+=1
            O[n]=dict(a=a,p=int(q),c=int(z),b=b)
    json.dump(O,open(G+'auto.json','w'),indent=0)
    for n,o in O.items():print(n,o)

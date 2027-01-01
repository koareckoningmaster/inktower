# vary.py: how different are the songs of the playlist from each other? sound (colour, density, loudness range) and tune (the order of notes), apart
import json,numpy as np,librosa,warnings,os;warnings.filterwarnings('ignore')
P=json.load(open('pick.json'));K=list(P);D={}
for k in K:
    f=f'cmp/v_{k}.npz'
    if not os.path.exists(f):
        y,sr=librosa.load(f'fin/{k}.mp3',sr=22050);m=librosa.feature.mfcc(y=y,sr=sr,n_mfcc=20,hop_length=1024);c=librosa.feature.chroma_cqt(y=librosa.effects.harmonic(y,margin=2),sr=sr,hop_length=2048);np.savez(f,m=m,c=c)
    z=np.load(f);D[k]=(z['m'],z['c'])
V=[];
for k in K:
    m=D[k][0];j=json.load(open(f"cmp/{P[k]['id']}.json"));V.append(np.r_[m[1:14].mean(1),m[1:14].std(1),j['ons']*3,j['lra'],j['harm'],j['pulse']*4,json.load(open(f'fin/{k}.json'))['r']['bpm']/15])
V=np.array(V);V=(V-V.mean(0))/(V.std(0)+1e-9);S=np.sqrt(((V[:,None]-V[None])**2).mean(2))
def tune(a,b):
    # best match of 30 s of notes of a anywhere in b, over small tempo changes and all keys
    A=D[a][1];B=D[b][1];best=0
    for st in (0.0,.25,.5):
        i=int(A.shape[1]*st);x=A[:,i:i+320]
        if x.shape[1]<200:continue
        for r in (.9,.95,1,1.05,1.1):
            n=int(x.shape[1]*r);xr=np.array([np.interp(np.linspace(0,x.shape[1]-1,n),np.arange(x.shape[1]),q) for q in x]);xr=(xr-xr.mean(0))/(xr.std(0)+1e-6)
            if n>=B.shape[1]:continue
            Bn=(B-B.mean(0))/(B.std(0)+1e-6)
            for t in range(12):
                q=np.roll(xr,t,0);s=[(q*Bn[:,o:o+n]).mean() for o in range(0,B.shape[1]-n,4)];best=max(best,max(s))
    return best
if __name__=='__main__':
    lead=[k for k in K if 'alt' not in P[k]];ix=[K.index(k) for k in lead];s=S[np.ix_(ix,ix)]+np.eye(len(ix))*99
    print('sound distance between songs of the playlist: median',round(float(np.median(s[s<50])),2));o=np.dstack(np.unravel_index(np.argsort(s,axis=None),s.shape))[0];seen=set();n=0
    for a,b in o:
        if (b,a) in seen:continue
        seen.add((a,b));print('  closest',lead[a],'-',lead[b],round(float(s[a,b]),2));n+=1
        if n>=14:break
    print('the tune of the title song in the others:')
    print({k:round(float(tune('signal',k)),2) for k in K if k!='signal'})

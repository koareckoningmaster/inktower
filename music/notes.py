# notes.py folder id8...: compares songs by their notes only (the .mid files of the two reference songs and of the candidates lie in the folder, from Suno's own transcription).
# It says where the No Signal theme and the original End of Silence are heard, how many chord steps are shared, and how hard the drums run. Only for comparing, nothing is built from it.
import mido,numpy as np,collections,sys
D=sys.argv[1];I=sys.argv[2:];TH,OR,TW='5d85f137','8bcdb446','dc96df64';N='C Db D Eb E F Gb G Ab A Bb B'.split();FPS=10
def load(s):
    m=mido.MidiFile(f'{D}/{s}.mid');o=[];dr=[];tp=[(0,500000)]
    for t in m.tracks:
        a=0
        for x in t:
            a+=x.time
            if x.type=='set_tempo':tp.append((a,x.tempo))
    tp=sorted(set(tp))
    def sec(tk):
        s=0;last=0;te=tp[0][1]
        for a,q in tp[1:]:
            if a>=tk:break
            s+=(a-last)*te/1e6/m.ticks_per_beat;last=a;te=q
        return s+(tk-last)*te/1e6/m.ticks_per_beat
    for t in m.tracks:
        a=0;on={};pr=0
        for x in t:
            a+=x.time
            if x.type=='program_change':pr=x.program
            if getattr(x,'channel',0)==9:
                if x.type=='note_on' and x.velocity>0:dr.append((sec(a),x.note))
                continue
            if x.type=='note_on' and x.velocity>0:on[x.note]=(sec(a),x.velocity)
            elif x.type in('note_on','note_off') and x.note in on:b,v=on.pop(x.note);o.append((pr,b,sec(a),x.note,v))
    return o,m.length,dr
def chroma(o,d):
    C=np.zeros((12,int(d*FPS)+2))
    for p,a,b,n,v in o:
        if n>=36:C[n%12,int(a*FPS):int(b*FPS)+1]+=v*(1.6 if n>=60 else 1)
    return C
def nz(x):return (x-x.mean(0))/(x.std(0)+1e-6)
def sm(x,n=5):return np.array([np.convolve(q,np.ones(n)/n,'same') for q in x])
def places(X,Y,L=160,keys=(0,)):
    Yn=nz(sm(Y));R=[]
    for i in range(0,max(1,X.shape[1]-L),40):
        x=X[:,i:i+L]
        if (x.sum(0)>0).mean()<.8:continue
        for r in(.85,.9,.95,1,1.05):
            n=int(L*r)
            if n>=Y.shape[1]:continue
            xr=nz(sm(np.array([np.interp(np.linspace(0,L-1,n),np.arange(L),q) for q in x])))
            for t in keys:
                q=np.roll(xr,t,0)
                for o in range(0,Y.shape[1]-n,3):R.append((float((q*Yn[:,o:o+n]).mean()),o/FPS,t))
    R.sort(reverse=True);out=[]
    for s,o,t in R:
        if all(abs(o-p[1])>9 for p in out):out.append((round(s,2),o,t))
        if len(out)>=6:break
    return out
def roots(o,d):
    r=[]
    for t in np.arange(0,d,.5):
        z=np.zeros(12)
        for p,a,b,n,v in o:
            if n<52 and b>t and a<t+.5:z[n%12]+=(min(b,t+.5)-max(a,t))*v
        r.append(int(z.argmax()) if z.max()>0 else -1)
    out=[]
    for x in r:
        if out and out[-1][0]==x:out[-1][1]+=.5
        else:out.append([x,.5])
    q=[]
    for x,l in out:
        if l>=1.5 and x>=0 and (not q or q[-1]!=x):q.append(x)
    return q
def grams(s,n=3):return collections.Counter(tuple((s[i+j+1]-s[i+j])%12 for j in range(n-1)) for i in range(len(s)-n+1))
def over(a,b):return sum(min(a[k]/sum(a.values()),b[k]/sum(b.values())) for k in a) if a and b else 0
R={k:load(k) for k in(TH,OR,TW)};CR={k:chroma(*R[k][:2]) for k in R};RR={k:roots(*R[k][:2]) for k in R};f=lambda z:' '.join(f'{s:.2f}@{int(o)//60}:{int(o)%60:02d}' for s,o,t in z[:5])
for k in I:
    o,d,dr=load(k);C=chroma(o,d);a=places(CR[TH],C);b=places(CR[OR],C);ro=roots(o,d);best=max(places(CR[TH],C,keys=range(12))[:1]);w=places(CR[TW],C)
    h=sum(1 for s,_,_ in a if s>=.72);dens=[round(sum(1 for x in dr if t<=x[0]<t+20)/20,1) for t in range(0,int(d)+1,20)]
    print(f"{k} {d:.0f}s | theme {a[0][0]:.2f}, heard clearly {h}x: {f(a)} | original {b[0][0]:.2f}: {f(b)} | like number 2 {w[0][0]:.2f} ({sum(1 for s,_,_ in w if s>=.72)}x): {f(w)} | best in any key {best[0]:.2f} (+{best[2]}) | chord steps: theme {over(grams(ro),grams(RR[TH])):.2f} original {over(grams(ro),grams(RR[OR])):.2f} number 2 {over(grams(ro),grams(RR[TW])):.2f} | drum hits/s {dens}")
    hh=np.zeros(12)
    for p,x,y,n,v in o:hh[n%12]+=(y-x)*v
    mi=np.array([6.33,2.68,3.52,5.38,2.6,3.53,2.54,4.75,3.98,2.69,3.34,3.17]);ma=np.array([6.35,2.23,3.48,2.33,4.38,4.09,2.52,5.19,2.39,3.66,2.29,2.88]);ks=sorted([(float(np.corrcoef(np.roll(q,t),hh)[0,1]),N[t]+nm) for t in range(12) for q,nm in((ma,''),(mi,'m'))],reverse=True)
    print('    key',ks[0][1],f'{ks[0][0]:.2f}','C minor',f'{dict((b,a) for a,b in ks)["Cm"]:.2f}')
    print('    chords',' '.join(N[x] for x in ro))

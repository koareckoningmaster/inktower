# glitch.py folder id8...: counts glitches in the notes of a song (Suno's own .mid): dead stops, machine-gun repeats (faster than a hand plays), stuck loops.
# Yardstick: number 2 (dc96df64) 10.8 places a minute, number 3 14.8, the original 9.7. Versions the user found too clean: 3.5 to 7. Noise glitches are not seen. Only for comparing takes.
import mido,sys,collections,numpy as np
D=sys.argv[1]
def load(s):
    m=mido.MidiFile(f'{D}/{s}.mid');tp=[(0,500000)]
    for t in m.tracks:
        a=0
        for x in t:
            a+=x.time
            if x.type=='set_tempo':tp.append((a,x.tempo))
    tp=sorted(set(tp))
    def sec(tk):
        s_=0;last=0;te=tp[0][1]
        for a,q in tp[1:]:
            if a>=tk:break
            s_+=(a-last)*te/1e6/m.ticks_per_beat;last=a;te=q
        return s_+(tk-last)*te/1e6/m.ticks_per_beat
    N=[];
    for ti,t in enumerate(m.tracks):
        a=0;pr=0;on={}
        for x in t:
            a+=x.time
            if x.type=='program_change':pr=x.program
            if x.type=='note_on' and x.velocity>0:on[(x.channel,x.note)]=(sec(a),x.velocity)
            elif x.type in('note_on','note_off') and (x.channel,x.note) in on:
                b,v=on.pop((x.channel,x.note));N.append((b,sec(a),x.note,v,'d' if x.channel==9 else pr))
    N.sort();return N,m.length
def stops(N,L):
    # places where nothing sounds and nothing starts for .22 to 2.5 s although the two seconds before and after are busy
    g=np.zeros(int(L*100)+5,bool)
    for b,e,n,v,p in N:
        e2=min(e,b+.12) if p=='d' else e
        g[int(b*100):int(e2*100)+1]=True
    on=np.array([x[0] for x in N]);R=[];i=0
    while i<len(g):
        if not g[i]:
            j=i
            while j<len(g) and not g[j]:j+=1
            a,b=i/100,j/100
            if .18<=b-a<=2.5 and a>6 and b<L-6:
                p=((on>a-2)&(on<=a)).sum();q=((on>=b)&(on<b+2)).sum()
                if p>=8 and q>=8:R.append((round(a,1),round(b-a,2),int(p),int(q)))
            i=j
        else:i+=1
    return R
def onsetstops(N,L):
    # weaker: no new note anywhere for .45 to 2.5 s in the middle of busy music (rings may go on)
    on=np.array(sorted(x[0] for x in N));R=[]
    for a,b in zip(on[:-1],on[1:]):
        if .42<=b-a<=2.5 and a>6 and b<L-6:
            p=((on>a-2)&(on<=a)).sum();q=((on>=b)&(on<b+2)).sum()
            if p>=14 and q>=14:R.append((round(float(a),1),round(float(b-a),2)))
    return R
def gun(N,th=.085,k=4):
    # the same note again and again faster than a hand plays: k or more times, closer than th seconds
    by=collections.defaultdict(list)
    for b,e,n,v,p in N:by[(p,n)].append(b)
    R=[]
    for key,t in by.items():
        r=[t[0]]
        for x in t[1:]+[1e9]:
            if x-r[-1]<th and x-r[-1]>.012:r.append(x)
            else:
                if len(r)>=k:R.append((round(r[0],1),len(r),round((r[-1]-r[0])/(len(r)-1)*1000),key[0],key[1]))
                r=[x]
    return sorted(R,key=lambda x:(x[0],str(x[3]),x[4]))
def loops(N,L):
    # a stuck record: the whole picture (all instruments) repeats exactly after .1 to .7 s, at least 4 times in a row, and is not a plain single note
    fps=50;F=int(L*fps)+2;X=np.zeros((140,F))
    for b,e,n,v,p in N:
        r=(n%64)+64 if p=='d' else n
        i=int(round(b*fps));
        if r<140 and i<F:X[r,i]=1;
    # soften one frame
    S=X.copy();S[:,1:]+=.6*X[:,:-1];S[:,:-1]+=.6*X[:,1:]
    R=[]
    for lag in range(5,36):
        A=S[:,lag:];B=S[:,:-lag]
        num=(A*B).sum(0);den=np.sqrt((A*A).sum(0)*(B*B).sum(0))
        W=lag*3
        k=np.ones(W)
        n2=np.convolve(num,k,'valid');a2=np.convolve((A*A).sum(0),k,'valid');b2=np.convolve((B*B).sum(0),k,'valid')
        c=n2/np.sqrt(a2*b2+1e-9);ev=np.convolve(X.sum(0)[lag:],k,'valid')
        for t in np.where((c>.86)&(ev>=12))[0]:
            # distinct pitches in the loop
            dp=(X[:,t:t+lag].sum(1)>0).sum()
            if dp>=3:R.append((t/fps,lag/fps,float(c[t]),int(dp)))
    R.sort();out=[]
    for r in R:
        if not out or r[0]-out[-1][1]>.6:out.append([r[0],r[0]+r[1]*4,r[1],r[2],r[3]])
        else:
            out[-1][1]=max(out[-1][1],r[0]+r[1]*4)
            if r[2]>out[-1][3]:out[-1][2:]=[r[1],r[2],r[3]]
    return [(round(a,1),round(b-a,1),l,round(c,2),d) for a,b,l,c,d in out]
if __name__=='__main__':
    for s in sys.argv[2:]:
        N,L=load(s);a=stops(N,L);l=loops(N,L);g=[x for x in gun(N,.09) if not(x[3]=='d' and x[4] in(42,44,46))]
        st,pl,lp=({int(x[0]//2)*2 for x in q} for q in(a,g,l));al=sorted(st|pl|lp)
        z=[20]+[x for x in al if 20<x<L-15]+[L-15];gap=max(b-c for c,b in zip(z,z[1:]))
        print(f"{s} {L:4.0f}s | {len(al)/L*60:4.1f} glitch places a minute, longest clean stretch {gap:3.0f}s | stops {len(st)} repeats {len(pl)} loops {len(lp)}")

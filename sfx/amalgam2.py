# amalgam2.py: the voice of the last form, second version. No clean voice stands in front any more: everybody roars the same words in the same breath, in one throat.
# 25 new recordings (build/act2, all of them shouted, roared or screamed) and the first round (build/act). Every take is laid onto one common timing, syllable by syllable
# (dynamic time warping against one clean shout), and only then pitched, torn, cut into each other and melted together.
import os,sys,json,subprocess
from amalgam import *
import amalgam as A1
_act=A1._act;D2=B+'act2/';C2='/tmp/am2';os.makedirs(C2,exist_ok=True)
# where each line stands in each recording: [line 1, line 2, line 3]
SPAN=dict(B1=((3.35,4.87),(11.32,12.33),(8.20,9.59)),B2=((2.85,4.39),(10.67,11.71),(7.45,8.95)),B3=((1.75,3.61),(8.59,9.77),(5.46,6.96)),
 A1=((2.92,4.29),(7.07,8.22),(5.12,6.39)),A2=((2.95,4.27),(7.28,8.79),(5.27,6.63)),A3=((3.50,4.81),(7.74,8.86),(5.63,7.0)),
 R1=((1.34,2.73),(6.18,7.11),(3.87,5.36)),R2=((1.35,2.69),(6.24,7.21),(3.81,5.26)),R3=((1.44,2.90),(5.88,6.92),(3.66,5.08)),
 I1=((2.13,4.01),(8.78,9.98),(4.57,6.87)),I2=((2.21,4.07),(8.35,9.50),(4.61,6.48)),G1=((2.89,4.42),(9.39,10.48),(6.37,7.75)),G2=((2.86,4.31),(9.42,10.48),(6.51,7.91)),
 W3=((2.28,3.69),(6.02,7.01),(4.20,5.54)),W4=((1.62,3.21),(6.13,7.21),(4.20,5.54)),M1=((.13,1.47),(4.03,5.20),(2.11,3.51)),M2=((.13,1.91),(4.51,5.63),(2.59,3.98)),
 O1=((3.05,4.35),(7.18,8.16),(5.01,6.65)),O2=((2.66,4.03),(7.54,8.60),(5.35,6.98)),U1=((.27,2.16),(5.29,6.62),(2.65,4.05)),U2=((.18,2.26),(6.07,7.26),(3.0,4.40)),
 L1=((.21,1.60),(5.0,6.11),(2.66,4.40)),Z1=((.95,2.58),(8.22,9.17),(5.09,6.80)),Z2=((.75,2.31),(7.55,8.84),(4.3,6.09)),Z3=((.14,1.83),(7.07,8.18),(3.95,5.59)))
# the syllables of the clean shout R3, measured by eye in its sound picture
RS={1:[1.42,1.60,1.74,1.87,1.99,2.28,2.41,2.53,2.86],2:[5.90,6.10,6.31,6.42,6.53,6.90],3:[3.67,3.77,3.87,4.13,4.26,4.40,4.55,4.68,5.05]}
# and when they are said by the giant: slower, with the weight on the last word. The last number is the end
TS={1:[.12,.37,.64,.84,1.04,1.42,1.66,1.89,2.52],2:[.12,.44,.80,1.02,1.24,1.92],3:[.10,.27,.45,.74,.94,1.16,1.40,1.66,2.42]}
T_={1:3.6,2:3.0,3:3.5} # room behind it
WW={1:[(.12,.62),(.64,1.34),(1.42,2.52)],2:[(.12,.74),(.80,1.92)],3:[(.10,.68),(.74,1.12),(1.16,1.62),(1.66,2.42)]}
def raw2(n):
    x=_act.get('2'+n)
    if x is None:x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',D2+n+'.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,'float32').astype('float64').copy();_act['2'+n]=x
    return x
def seg2(n,i,pad=.16):
    a,b=SPAN[n][i-1];x=raw2(n);s=max(0,a-pad);return x[int(s*SR):int((b+pad)*SR)],s
def al(n,i):
    """the line i of a take on the timing of the giant. Works for both rounds"""
    f=f'{C2}/{n}_{i}.npy';key=repr((TS[i],RS[i],SPAN.get(n),5));fk=f+'.key'
    if os.path.exists(f) and os.path.exists(fk) and open(fk).read()==key:return np.load(f)
    T=int(T_[i]*SR);to=np.array(TS[i]);rs=np.array(RS[i])
    if n in SPAN:
        y,s0=seg2(n,i);r,r0=seg2('R3',i,.10)
        if n=='R3':ti=rs-s0
        else:
            X,Y=feat(r),feat(y);N,M=X.shape[1],Y.shape[1];C=((X[:,:,None]-Y[:,None,:])**2).mean(0);d=np.abs(np.arange(N)[:,None]/N-np.arange(M)[None,:]/M);C=C+2.5*np.maximum(0,d-.10)
            _,Z=librosa.sequence.dtw(C=C,subseq=False,step_sizes_sigma=np.array([[1,1],[1,2],[2,1],[1,3],[3,1]]),weights_mul=np.array([1.,1.1,1.1,1.3,1.3]));Z=Z[::-1];m=np.interp(np.arange(N),Z[:,0],Z[:,1]);m=np.convolve(np.pad(m,(4,4),'edge'),np.hanning(9)/np.hanning(9).sum(),'valid');m=np.maximum.accumulate(m);ti=np.interp((rs-r0)*100,np.arange(N),m)/100
        # a dense map: between the syllables straight lines, before and after it at its own speed
        to2=np.concatenate([[to[0]-.5],to,[to[-1]+.9]]);ti2=np.concatenate([[ti[0]-.5],ti,[ti[-1]+.9]]);o=wsola(y,to2,ti2,T)
        t=np.interp(np.arange(T)/SR,to2,ti2);e=len(y)/SR;o*=np.interp(t,[0,.02,e-.05,e],[0,1,1,0])
    else:
        a,b=IX[i];w=W[n]['w'][a:b];x=act(n);o=np.zeros(T)
        for j,((p,q),(_,s,u)) in enumerate(zip(WW[i],w)):
            c0,c1=cuts(n)[a+j];t2=np.array([p-.5,p,q,q+.5]);ti=np.array([s-.5,s,u,u+.5]);y=wsola(x,t2,ti,T);t=np.interp(np.arange(T)/SR,t2,ti);k=np.interp(t,[c0-.012,c0+.004,c1-.01,c1+.02],[0,1,1,0]);k[(np.arange(T)/SR<p-.3)|(np.arange(T)/SR>q+.35)]=0;o+=y*k
    np.save(f,o);open(fk,'w').write(key);return o
# ---------- one throat ----------
_sh={}
def sh(n,i,p=1.,q=None,d=1.):
    """a take with its pitch times p and its throat times q (q below 1: a larger animal)"""
    q=p if q is None else q;k=(n,i,round(p,3),round(q,3))
    if k not in _sh:
        f=f'{C2}/s_{n}_{i}_{p:.3f}_{q:.3f}.npy';x=al(n,i)
        if os.path.exists(f) and os.path.getmtime(f)>os.path.getmtime(f'{C2}/{n}_{i}.npy'):y=np.load(f)
        else:
            y=x
            if abs(q-1)>.004:y=band(y,q)
            if abs(p/q-1)>.004:y=band(y,p/q,form='preserved')
            y=np.pad(y,(0,max(0,len(x)-len(y))))[:len(x)];np.save(f,y)
        _sh[k]=rms(y,.12)
    return _sh[k]*d
def carrier(name,a,b,r=1.,n=None):
    """a recording without words that will have to say some: cut, slowed down, and made endless"""
    x=raw2(name) if name in('S1','S2','T1','T2','X1','X2') else load(name);x=x[int(a*SR):int(b*SR)];x=pitch(x,r) if r!=1 else x;k=int(.08*SR);y=x.copy()
    while len(y)<(n or len(y)):z=x.copy();z[:k]*=np.linspace(0,1,k);y[-k:]*=np.linspace(1,0,k);y=np.concatenate([y[:-k],y[-k:]+z[:k],z[k:]])
    e=env(y,40);e=np.interp(np.arange(len(y)),np.arange(len(e))*.04*SR+.02*SR,e);return (y/(e+e.max()*.08))[:n]*.1
def pulse(x,d=.6,div=2):
    """the rattle of the large throat as a curve of loudness, so that all the others can be shaken by the same throat"""
    s16=sg.resample_poly(filt(x,None,900),160,441);f0,t=pw.harvest(s16,16000,f0_floor=42,f0_ceil=420,frame_period=5);v=f0>0;f=np.interp(np.arange(len(f0)),np.where(v)[0],f0[v]) if v.any() else np.full(len(f0),90.)
    F=np.interp(np.arange(len(x))/SR,t,f);F=np.where(F>150,F/2,F);r=np.random.default_rng(5);z=np.arange(0,len(x)+900,900);j=np.cumsum(np.interp(np.arange(len(x)),z,r.standard_normal(len(z))))*.00009;p=2*np.pi*np.cumsum(F)/SR/div+j;m=(.5+.5*np.cos(p))**1.5;m3=(.5+.5*np.cos(p*2/3+1));return 1-d+d*(.72*m+.28*m3)*1.9
_ir2={}
def skull(x,wet=.5,seed=1,f=(96,143,211,317,463,701,1180,1730),t=.055):
    """a body of bone and metal around the voice: very short, no room"""
    k=(seed,f,t)
    if k not in _ir2:
        q=np.arange(int(.16*SR))/SR;r=np.random.default_rng(seed);h=sum(np.sin(2*np.pi*g*(1+.01*r.standard_normal())*q+r.random()*6)*np.exp(-q/(t*(1.3-.1*j)))*(.9**j) for j,g in enumerate(f));h+=r.standard_normal(len(q))*np.exp(-q/.006)*1.2;_ir2[k]=h/np.sqrt((h**2).sum())
    return x*(1-wet*.5)+sg.fftconvolve(x,_ir2[k])[:len(x)]*wet
def ring(x,f,d=1.):return x*(1-d+d*np.sin(2*np.pi*f*np.arange(len(x))/SR)*1.4)
def fold(x,g=2.2):
    """overdriven until it folds over"""
    return np.sin(np.clip(x*g,-2.6,2.6))*.9
def body(i,deep=0,g=.75):
    """the animal underneath: five of them as one throat"""
    k=(.9,1.)[deep==0]
    a=mix((sh('B1',i,.43*k,.64),0,0),(sh('G1',i,.50*k,.68),-1.5,0),(sh('U1',i,.455*k,.66),-2.5,0),(sh('A3',i,.57*k,.72),-3,0),(sh('Z1',i,.61*k,.78),-4,0))[:int(T_[i]*SR)];p=pulse(sh('B1',i,.43*k,.64),g);return rms(a*p,.12),p
DEM=dict(B3=(.80,.86),I1=(.78,.82),Z3=(.76,.88),R1=(.71,.84),A2=(.80,.88),G2=(.84,.92))
HUM=dict(W3=(1.,1.),W4=(.89,.96),M1=(1.06,1.03),M2=(.84,.95),L1=(.94,.97),O1=(1.,1.),O2=(.89,.94),I2=(1.,1.))
PAN2=dict(W3=-.7,W4=.55,M1=.9,M2=-.35,L1=-.95,O1=.35,O2=-.55,I2=.1,B3=-.2,I1=.25,Z3=-.4,R1=.45,A2=.15,G2=-.1)
def demons(i):return [(n,sh(n,i,*DEM[n])) for n in DEM]
def humans(i):return [(n,sh(n,i,*HUM[n])) for n in HUM]
def tot(L):return sum(x for _,x in L)/len(L)**.5
def says(c,i,src=None,hiss=.35,f=19):
    """a carrier says the line"""
    s=src if src is not None else tot(humans(i)[:4]+demons(i)[:3]);return rms(speak(c[:len(s)],s,f=f,hiss=hiss),.12)
def mob(i):return says(carrier('S1',.4,4.8,.84,int(T_[i]*SR))*.8+carrier('S2',.5,4.6,1.02,int(T_[i]*SR)),i)
def gurgle(i,src):return says(carrier('T1',1.,4.2,.9,int(T_[i]*SR))+carrier('T2',.8,7.,1.15,int(T_[i]*SR))*.8,i,src,.2,23)
def zoo(i):
    n=int(T_[i]*SR);c=carrier('raw4/v_boar.mp3',.5,3.0,.72,n)+carrier('raw4/v_king.mp3',0,4.3,.8,n)+carrier('raw4/l_scream1.mp3',.2,3.2,.78,n)+carrier('raw4/h_maw.mp3',1.6,2.9,.6,n)*.6;return says(c,i,None,.25,21)
def steel(i,src=None):
    """the machine: the same words out of dry metal, a half tone apart from itself"""
    x=says(saws(T_[i],(G1*2,G1*2*2**(1/12),G1*4*2**(6/12)),3),i,src,.5,15);return rms(ring(x,57.,.45),.12)
def eq(x,*P):
    """[(Hz, dB, width)]"""
    for f,g,q in P:
        A=10**(g/40);w=2*np.pi*f/SR;a=np.sin(w)/(2*q);b0,b1,b2,a0,a1,a2=1+a*A,-2*np.cos(w),1-a*A,1+a/A,-2*np.cos(w),1-a/A;x=sg.lfilter([b0/a0,b1/a0,b2/a0],[1,a1/a0,a2/a0],x,axis=0)
    return x
def squash(y,th=-17,ratio=4.,at=.003,rl=.07):
    """both channels held down by the louder one"""
    m=np.abs(y).max(1);k=16;q=m[:len(m)//k*k].reshape(-1,k).max(1);a=np.exp(-k/(at*SR));r=np.exp(-k/(rl*SR));v=0.;o=np.empty(len(q))
    for j,z in enumerate(q):v=(a if z>v else r)*v+(1-(a if z>v else r))*z;o[j]=v
    d=20*np.log10(np.repeat(o,k)+1e-6);d=np.pad(d,(0,len(y)-len(d)),'edge');return y*(10**(-np.maximum(0,d-th)*(1-1/ratio)/20))[:,None]
def mouth(y,i,al_=.85,lo=.5,lim=20,src=None,t=3):
    """However many speak at once, they have one mouth: the movement of a clear voice (which register is loud when) is pressed onto the whole sound. Its tone stays what it is"""
    c=src if src is not None else tot(humans(i)+demons(i));n=min(len(y),len(c));m=y[:n].mean(1)+1e-7*np.random.default_rng(1).standard_normal(n);C,M=np.abs(spec(c[:n])),np.abs(spec(m));Ec,Em=smooth(C,13,t)+C.max()*1e-4,smooth(M,13,t)+M.max()*1e-4
    av=lambda E:np.exp(np.log(E[:,(E.sum(0)>E.sum(0).max()*.15)]).mean(1,keepdims=True));G=20*np.log10((Ec/av(Ec))/(Em/av(Em)));h=np.arange(G.shape[0])*SR/2048;w=np.interp(h,[0,120,300,600],[lo*.6,lo,al_*.9,al_])[:,None];G=np.clip(G*w,-lim*1.6,lim*.6);G=10**(G/20);o=[]
    for k in(0,1):Y=spec(y[:n,k]);o.append(librosa.istft(Y*G[:,:Y.shape[1]],hop_length=256,length=n).astype('float64'))
    return np.pad(np.stack(o,1),((0,len(y)-n),(0,0)))
# ---------- cutting ----------
def slices(a,b,seed,lo=.045,hi=.12):
    """short pieces between a and b, never two of the same length"""
    r=np.random.default_rng(seed);t=a;L=[]
    while t<b-.02:d=min(b-t,r.uniform(lo,hi) if r.random()<.8 else r.uniform(hi,hi*1.7));L.append((t,t+d));t+=d
    return L
def cutup(V,L,seed,f=.0016):
    """from piece to piece somebody else speaks, without any pause: V is a list of (name, two channels)"""
    r=np.random.default_rng(seed);o=np.zeros_like(V[0][1]);last=-1;N=[];k=int(f*SR)
    for a,b in L:
        j=int(r.integers(len(V)));j=(j+1)%len(V) if j==last else j;last=j;s,e=int(a*SR),min(len(o),int(b*SR));y=V[j][1][s:e].copy();m=min(k,len(y)//2)
        if m:y[:m]*=np.linspace(0,1,m)[:,None];y[-m:]*=np.linspace(1,0,m)[:,None]
        o[s:e]+=y;N.append((round(a,3),V[j][0]))
    return o,N
def st(x,p=0.,w=0.):
    """one channel becomes two: p where it stands, w how much later the other ear hears it (ms)"""
    a=(p+1)*np.pi/4;k=int(w*SR/1000);y=np.stack([x*np.cos(a)*1.414,np.concatenate([np.zeros(k),x])[:len(x)]*np.sin(a)*1.414],1);return y
def again(y,t,d,n,step=1.,g=0.):
    """the buffer is stuck: the piece at t of the length d, n times, over what would have come"""
    i=int(t*SR);k=int(d*SR);p=y[i:i+k].copy();m=int(.0015*SR);z=y.copy()
    for j in range(n):
        q=p if step==1 else np.stack([pitch(p[:,c],step**j) for c in(0,1)],1)[:k];q=np.pad(q,((0,max(0,k-len(q))),(0,0)))*10**(g*j/20);q[:m]*=np.linspace(0,1,m)[:,None];q[-m:]*=np.linspace(1,0,m)[:,None];s=i+j*k;e=min(len(z),s+k);z[s:e]=q[:e-s]
    return z
def put_in(y,t,D):
    """it stumbles: the sound from t on begins again and again (D: how long each try lasts) before it goes on. Everything after it comes later"""
    i=int(t*SR);m=int(.0015*SR);P=[y[:i]]
    for d in D:q=y[i:i+int(d*SR)].copy();q[:m]*=np.linspace(0,1,m)[:,None];q[-m:]*=np.linspace(1,0,m)[:,None];P.append(q)
    P.append(y[i:]);return np.concatenate(P)
def turned(y,a,b):
    """this piece runs backwards"""
    z=y.copy();i,j=int(a*SR),int(b*SR);z[i:j]=y[i:j][::-1];m=int(.0015*SR);w=np.ones(j-i);w[:m]=np.linspace(0,1,m);w[-m:]=np.linspace(1,0,m);z[i:j]*=w[:,None];return z
def holes(y,T):
    k=int(.0012*SR);z=y.copy()
    for a,b in T:
        i,j=int(a*SR),int(b*SR);z[i:j]=0;z[max(0,i-k):i]*=np.linspace(1,0,k)[:,None];z[j:j+k]*=np.linspace(0,1,len(z[j:j+k]))[:,None]
    return z
def broken(y,a,b,h=14,q=5):
    z=y.copy();i,j=int(a*SR),int(b*SR)
    for c in(0,1):p=np.abs(y[i:j,c]).max()+1e-9;z[i:j,c]=crush(y[i:j,c]/p,h,q)*p
    return z
def fall(y,t,d,end=.0):
    """the tape stands still"""
    return np.stack([stop(y[:,c],t,d,end) for c in(0,1)],1)
def sink(y,t0,t1,a=1.,b=.7):
    """between t0 and t1 everything gets lower and slower"""
    n=len(y);t=np.arange(n)/SR;v=np.interp(t,[t0,t1],[a,b]);p=np.cumsum(v);p=p[p<n-1];return np.stack([np.interp(p,np.arange(n),y[:,c]) for c in(0,1)],1)
def hall2(y,wet=.10,t=1.1,dark=2600,pre=14):
    n=int(t*SR);o=y.copy()
    for c in(0,1):h=np.random.default_rng(31+c).standard_normal(n)*np.exp(-np.arange(n)/SR*6.9/t);h=filt(h,120,dark);h/=np.sqrt((h**2).sum());w=sg.fftconvolve(np.concatenate([np.zeros(int(pre*SR/1000)),y[:,c]]),h)[:len(y)];o[:,c]+=w*wet
    return o
def done(y,level=-12.5,pk=.95):
    """the last step: tone, glue, loudness"""
    y=np.stack([filt(y[:,c],42) for c in(0,1)],1);y=squash(y/np.abs(y).max(),-13,2.3,.006,.09);y=eq(y,(95,2.5,.8),(340,-2.,.9),(2700,3.,.8),(6500,-1.5,.8));m=np.abs(y).max(1);e=np.sqrt(np.convolve(m**2,np.ones(2205)/2205,'same'));L=20*np.log10(np.sqrt((y[e>e.max()*.18]**2).mean()));y=y*10**((level-L)/20);return np.tanh(y/pk*1.02)*pk
# ---------- the parts of the giant, once for every line ----------
_pt={}
def parts(i):
    if i in _pt:return _pt[i]
    n=int(T_[i]*SR);b,p=body(i);pu=p/max(1e-6,np.percentile(p,90));S={}
    S['body']=st(b,0,0);S['gurgle']=st(gurgle(i,b),.1,9);z=zoo(i);S['zoo']=st(z,-.1,13);S['mob']=st(mob(i),.05,17);S['steel']=st(steel(i),-.15,5)
    H=humans(i);D=demons(i);S['hum']=sum(st(rms(sat(x*3.2,1),.12),PAN2[m],0) for m,x in H)/len(H)**.5;S['dem']=sum(st(rms(sat(x*3.,1),.12),PAN2[m]*.7,0) for m,x in D)/len(D)**.5
    S['pulse']=pu[:n];S['one']={m:x for m,x in H+D};_pt[i]={k:(v[:n] if not isinstance(v,dict) else v) for k,v in S.items()};return _pt[i]
def lay(n,*L):
    """[(two channels, dB), ...]"""
    o=np.zeros((n,2))
    for y,g in L:m=min(n,len(y));o[:m]+=y[:m]*10**(g/20)
    return o
def shake(y,p,d):
    """everybody is shaken by the same throat"""
    q=p[:len(y)];q=np.pad(q,(0,len(y)-len(q)),'edge');return y*(1-d+d*q)[:,None]
def both(y,f):return np.stack([f(y[:,c]) for c in(0,1)],1)
def one(i,m,g=3.,p=0.):return st(rms(sat(parts(i)['one'][m]*g,1),.12),p,0)
def low_end(i,t,g=-4):
    """a blow under the word that counts"""
    return [(np.concatenate([np.zeros((int(t*SR),2)),st(sub(.55,1.1),0,0)]),g),(np.concatenate([np.zeros((int(t*SR),2)),st(boomy(1,.55,1.),0,11)]),g-6)]
KEY={1:5,2:2,3:7} # the syllable on which they are all one
TRY={1:None,2:(.105,),3:None}
def tries(i,D):
    """where the line stumbles: at the syllable that counts"""
    return [(TS[i][KEY[i]]-.012,D if i!=2 else D[:2])]
def timing(i,ins):
    """when each sign of the line is to be seen, after the sound has stumbled. ins: [(second in the old time, [lengths of the tries])]"""
    at=list(TS[i][:-1]);e=TS[i][-1]+0.;be=[]
    for t,D in sorted(ins,reverse=True):
        k=sum(D);at=[a+(k if a>t+.02 else 0) for a in at];be=[b+(k if b>t else 0) for b in be]+[t+sum(D[:j]) for j in range(len(D)+1)];e+=k if e>t else 0
    return at,sorted(round(b,3) for b in be),e
def chips(i,seed=3,hi=1400):
    """the machine in them: everybody again, only the upper registers, in splinters of too little data, hard left and right"""
    P=parts(i);n=int(T_[i]*SR);r=np.random.default_rng(seed+i);o=np.zeros((n,2));src=[filt(x,hi) for x in (P['hum'].mean(1),P['dem'].mean(1),P['steel'].mean(1)*1.5)];t=TS[i][0]-.02
    while t<TS[i][-1]:
        d=r.uniform(.018,.05);m=int(r.integers(2,5));x=src[int(r.integers(3))];a=int(t*SR);k=int(d*SR);q=norm(crush(x[a:a+k]/(np.abs(x[a:a+k]).max()+1e-6),int(r.integers(6,20)),int(r.integers(2,6))),.25);f=r.uniform(600,2600)
        if r.random()<.45:q=q*np.sign(np.sin(2*np.pi*f*np.arange(len(q))/SR))
        q=fade(q,.001,.002);w=r.choice([-1,1])*r.uniform(.5,1);z=st(q,w,0)
        for j in range(m):c=a+j*k;e=min(n,c+len(z));o[c:e]+=z[:max(0,e-c)]
        t+=d*m+r.uniform(0,.09)
    return o
HOWL=dict(w=('W3',.11,1.0),o=('O1',.14,1.17),r=('R1',.10,.72),b=('B1',.09,1.56),g=('G1',.08,1.26),s=('W4',.10,1.23),o2=('O2',.11,1.04),z=('Z1',2.99,3.88))
def howl(i,L,t=.0):
    """screams without words, as they were recorded: people in pain behind it all"""
    n=int(T_[i]*SR);o=np.zeros((n,2));N=TS[i][-1]-t
    for k,(m,p,r) in enumerate(L):
        q,a,b=HOWL[m];x=norm(filt(raw2(q)[int(a*SR):int(b*SR)],180),.5);x=band(x,r,(b-a)/max(.5,N)) if abs(r-1)>.01 or abs((b-a)/N-1)>.02 else x;x=fade(x[:int(N*SR)],.03,.12);c=int(t*SR);e=min(n,c+len(x));o[c:e]+=st(x,p,0)[:e-c]
    return o
def expose(y,V,T,g=0.):
    """for a few hundredths of a second all the others are gone and only one of them is left, dry and close. T: [(from, to, name)]"""
    z=y.copy();m=int(.0016*SR);R=np.sqrt((y[np.abs(y).max(1)>.02]**2).mean())
    for a,b,k in T:
        i,j=int(a*SR),min(len(y),int(b*SR));q=V[k][i:j].copy()
        if len(q)<2*m:continue
        q*=R/np.sqrt((q**2).mean()+1e-9)*10**(g/20);q=np.tanh(q*1.1);q[:m]*=np.linspace(0,1,m)[:,None];q[-m:]*=np.linspace(1,0,m)[:,None];z[i:j]=q
    return z
def lower(i):
    """the demons once more, much larger"""
    return sum(st(rms(sat(sh(m,i,q,f)*3,1),.12),PAN2[m]*.5,0) for m,q,f in (('B3',.62,.74),('Z3',.55,.74),('R1',.50,.72),('A2',.58,.76),('O1',.56,.74),('G2',.52,.72)))/6**.5
SOLO={1:[(.19,.29,'woman'),(.47,.55,'robot'),(.72,.82,'grandma'),(1.10,1.20,'old'),(1.60,1.69,'growl'),(1.80,1.91,'woman'),(2.14,2.24,'crushed')],2:[(.18,.28,'old'),(.52,.62,'woman'),(.93,1.01,'growl'),(1.14,1.22,'robot'),(1.44,1.55,'grandma')],3:[(.16,.25,'grandma'),(.50,.60,'woman'),(.82,.91,'old'),(1.02,1.10,'robot'),(1.24,1.33,'girl'),(1.84,1.94,'growl'),(2.08,2.18,'woman')]}
SOL4={1:[(.47,.54,'robot'),(.92,1.0,'woman'),(1.76,1.85,'grandma'),(2.06,2.14,'growl')],2:[(.28,.35,'robot'),(.55,.64,'woman'),(1.40,1.49,'old')],3:[(.34,.41,'robot'),(.58,.66,'grandma'),(1.24,1.32,'woman'),(1.88,1.97,'growl')]}
SOL1={1:[(.47,.54,'robot'),(.92,1.01,'woman'),(1.78,1.87,'grandma')],2:[(.55,.63,'old'),(1.33,1.42,'woman')],3:[(.58,.66,'grandma'),(1.24,1.31,'robot'),(1.86,1.95,'woman')]}
SOL3={1:[(.93,1.01,'growl'),(1.76,1.84,'girl')],2:[(.53,.61,'growl'),(1.34,1.42,'old')],3:[(.57,.65,'girl'),(1.85,1.94,'growl')]}
GAP={1:[(.575,.60)],2:[],3:[(.69,.71)]}
def solos(i):
    f=lambda m,g,p:st(filt(rms(sat(parts(i)['one'][m]*g,1),.12),160),p,0);P=parts(i);return dict(woman=f('W3',4,-.5),girl=f('M1',4,.6),grandma=f('L1',4,-.7),old=f('O1',4,.5),growl=st(rms(sat(parts(i)['one']['B3']*5,1),.12),0,0),alien=f('I1',5,.3),robot=broken(P['steel'],0,T_[i]-.01,9,4),crushed=broken(f('R1',4,0),0,T_[i]-.01,20,3),pig=P['zoo'],crowd=P['mob'],beast=P['body'])
def poss(m,i,q=.8,f=.92,g=.5):
    """a human being with something else inside: its own voice, shaken, and the same voice an octave below"""
    k=('poss',m,i,q,f,g)
    if k not in _sh:a=sh(m,i,q,f);l=sh(m,i,q*.5,f*.74);p=pulse(l,.7);_sh[k]=rms(a*(1-g+g*p/max(1e-6,np.percentile(p,90)))+l*1.1*p,.12)
    return _sh[k]
def legion(i,hum=0,ps=-6,mob_=-6,bd=0,lo=1,de=2,lead=None):
    """the unison: everybody in the same breath, from the smallest throat to the largest. Every throat has its own register: what is enormous stays below, so that the upper ones can say the words.
    One of the demons is a little in front. Hardly any effect lies on it, because every further effect only makes noise of it"""
    P=parts(i);n=int(T_[i]*SR);W=('W3','W4','M1','L1','M2','O1');pos=sum(st(poss(m,i),PAN2[m],0) for m in W)/6**.5;f=lambda y:both(y,lambda x:filt(x,None,1300))
    if i==2:lead,mob_,ps,lo,bd=8,mob_-4,ps-3,lo-1,bd-1 # the short line is the hardest to understand
    return lay(n,(st(rms(sat(sh('B1',i,.8,.88)*3,1),.12),0,0),3 if lead is None else lead),(f(lower(i)),lo),(f(P['body']),bd),(eq(P['mob'],(2200,-6.,.6)),mob_),(P['dem'],de),(P['hum'],hum),(pos,ps))
def heads(i):
    """those who take the word from each other: only such as are already monsters"""
    P=parts(i);f=lambda x,p:st(x,p,0);return dict(giant=lower(i),crowd=P['mob'],woman=f(poss('W3',i),-.6),pig=P['zoo'],growl=f(sh('B3',i,.62,.74),.3),steel=P['steel'],grandma=f(poss('L1',i,.7,.86),.6),beast=P['body']*1.2,alien=f(sh('I1',i,.6,.74),0),girl=f(poss('M1',i,.72,.88),.5),old=f(poss('O1',i,.7,.86),-.4),demon=f(sh('Z3',i,.55,.74),-.3))
def relay(i,seed,lo=.05,hi=.12,who=None):
    H=heads(i);V=[(k,rms2(v)) for k,v in H.items() if who is None or k in who];return cutup(V,slices(.06,TS[i][-1]+.1,seed,lo,hi),seed+5)[0]
def rms2(y,t=.12):
    e=env(y.mean(1),20);e=e[e>e.max()*.12];return y*(t/np.sqrt((e**2).mean()+1e-9))
def limit(y,pk=.93,look=.004,rel=.09):
    """holds the peaks down without bending anything"""
    m=np.abs(y).max(1);k=int(look*SR);from_=np.minimum(1,pk/np.maximum(m,1e-9));import scipy.ndimage as nd;g=nd.minimum_filter1d(from_,2*k+1);a=np.exp(-1/(rel*SR));o=np.empty(len(g));v=1.
    c=16;q=g[:len(g)//c*c].reshape(-1,c).min(1);w=np.empty(len(q));ac=a**c
    for j,z in enumerate(q):v=z if z<v else 1-(1-v)*ac if 1-(1-v)*ac<z else z;w[j]=v
    o=np.interp(np.arange(len(g)),np.arange(len(w))*c+c/2,w);o=np.minimum(o,1);o=np.convolve(o,np.ones(k)/k,'same');return np.clip(y*o[:,None],-.985,.985)
def out(y,level=-13.,low=0.,pres=1.5):
    """tone and loudness, nothing else"""
    y=np.stack([filt(y[:,c],36) for c in(0,1)],1);y=eq(y,(75,low,.8),(300,-2.,.9),(2800,pres,.8));m=np.abs(y).max(1);e=np.sqrt(np.convolve(m**2,np.ones(2205)/2205,'same'));L=20*np.log10(np.sqrt((y[e>e.max()*.18]**2).mean()));return limit(y*10**((level-L)/20))
def slow(y,f):return y if abs(f-1)<.01 else np.stack([band(y[:,c],1.,1/f) for c in(0,1)],1)
def later(d,f):return dict(at=[a*f for a in d['at']],beat=[a*f for a in d['beat']],cut=[(a*f,b*f) for a,b in d['cut']],end=d['end']*f)
def choir3(i):
    """the people in pain, each on his own height and in his own place"""
    return lay(int(T_[i]*SR),*[(st(filt(rms(sat(sh(m,i,q,f)*4,1),.12),150),p,0),-9+g) for m,q,f,p,g in (('W3',1.0,1.0,-.9,1),('M1',1.12,1.02,.9,0),('W4',.94,.95,.6,1),('L1',.9,.94,-.6,2),('O1',.9,.94,.3,1),('R1',.84,.9,-.2,2),('I2',1.,1.,.1,0),('Z2',.84,.9,.4,1),('G1',.79,.86,-.4,1))])
def opt1(i,f=1.2):
    """ONE THROAT: the unison of everybody, slower and heavier, shaken by one single throat that is far too large"""
    P=parts(i);k=TS[i][KEY[i]];y=legion(i,-2,-4,-6,1.5,2,2,4);y=y*.72+shake(y,P['pulse'],.75)*.42;ins=tries(i,[.085,.065]);H=[(k-.05,k-.012)];y=holes(y,H);y=put_in(y,*ins[0]);at,be,e=timing(i,ins);y=slow(y,f);d=later(dict(at=at,beat=be,cut=H,end=e),f);e=d['end']
    y=y+lay(len(y),*low_end(i,d['at'][KEY[i]],-9));y=sink(y,e-.5,e+.05,1.,.72);e2=e+.08;y=fall(y,e2-.05,.16);y=np.concatenate([y,np.zeros((int(.45*SR),2))]);y=hall2(y,.05,.45,2400);d['end']=e2;return out(y,low=1.5),d
def opt2(i,f=1.1):
    """CUT APART: ten times a second somebody else goes on with the word, hard on hard, and under it all of them together"""
    P=parts(i);k=TS[i][KEY[i]];n=int(T_[i]*SR);y=lay(n,(relay(i,40+i,*Q2['sl'],Q2['who']),Q2['cut']-(3.5 if i==2 else 0)),(legion(i,0,-6,-6,-1,0,2,5),Q2['base']));y=holes(y,[(a,a+.022) for a in RIFT[i]]);ins=tries(i,[.085,.07,.05])+([(TS[i][-2]-.005,[.06,.045])] if i!=2 else []);H=[(k-.05,k-.010)]
    y=holes(y,H)
    for t,D in sorted(ins,reverse=True):y=put_in(y,t,D)
    at,be,e=timing(i,ins);y=slow(y,1.);y=again(y,e-.24,.050,6,.95,-.5);e2=e+.06;y=y[:int((e2+.35)*SR)].copy();y[int(e2*SR):]=0;y=hall2(y,.04,.3,3000);return out(y),dict(at=at,beat=sorted(be+[round(e-.24+.05*j,3) for j in range(6)]),cut=H,end=e2)
Q2=dict(sl=(.045,.11),who=('giant','woman','beast','grandma','steel','crowd'),cut=4,base=-1.5)
RIFT={1:[.575,1.98],2:[1.36],3:[.69,1.92]}
def opt3(i,f=1.12):
    """EVERYBODY SCREAMS: the same unison, but the people in it are in front: hundreds in agony, one word, one breath"""
    P=parts(i);k=TS[i][KEY[i]];n=int(T_[i]*SR);y=lay(n,(legion(i,2,-4,-3,-1,0,1,{1:3,2:6,3:3}[i]),0),(choir3(i),-2-(4 if i==2 else 0)));ins=tries(i,[.10,.08]);H=[(k-.045,k-.012)];y=holes(y,H);y=put_in(y,*ins[0]);at,be,e=timing(i,ins);y=slow(y,f);d=later(dict(at=at,beat=be,cut=H,end=e),f);e=d['end'];y=sink(y,e-.5,e+.12,1.,.62);e2=e+.14;y=again(y,e2-.24,.046,5,.95,-1.);y=y[:int((e2+.35)*SR)].copy();y[int(e2*SR):]=0;y=hall2(y,.05,.35,3200);d['end']=e2;d['beat']=d['beat']+[round(e2-.24+.046*j,3) for j in range(5)];return out(y,pres=2.5),d
def opt4(i,f=1.12):
    """ALL OF IT: it draws breath with everybody; unison, screams, throat and cuts at once; the last syllable gets stuck, faster and faster, and is cut off. Only a short shadow is left"""
    P=parts(i);k=TS[i][KEY[i]];n=int(T_[i]*SR);L=legion(i,0,-4,-5,1,2,2,{1:3,2:6,3:3}[i]);L=L*.75+shake(L,P['pulse'],.7)*.35;y=lay(n,(L,0),(relay(i,90+i,.05,.13,Q2['who']),-3-(3 if i==2 else 0)),(choir3(i),-6-(4 if i==2 else 0)),(chips(i,31),-18));big=np.ones(n);big[:int((k-.02)*SR)]=.72;y=y*big[:,None];ins=tries(i,[.085,.07,.05]);H=[(k-.06,k-.012)];y=holes(y,H+GAP[i]);y=put_in(y,*ins[0]);at,be,e=timing(i,ins);y=slow(y,f);d=later(dict(at=at,beat=be,cut=H,end=e),f);e=d['end'];y=y+lay(len(y),*low_end(i,d['at'][KEY[i]],-8))
    u=e-.24;src=y.copy();Q=[];dd=.072
    for j in range(7):
        a,b=int(u*SR),int((u+dd)*SR);p0=int((e-.32)*SR);q=src[p0:p0+(b-a)];q=np.stack([pitch(q[:,c_],.955**j) for c_ in(0,1)],1)[:b-a];m=int(.0015*SR);q=q*(.94**j);q[:m]*=np.linspace(0,1,m)[:,None];q[-m:]*=np.linspace(1,0,m)[:,None];y[a:a+len(q)]=q;Q.append(round(u,3));u+=dd;dd*=.84
    e2=u;y=y[:int((e2+.42)*SR)].copy();y[int(e2*SR):]=0
    for t,g,p in((.05,-14,-.95),(.15,-20,.95)):q=filt(src[int((e-.45)*SR):int((e-.37)*SR)].mean(1),200,2600);q=fade(q,.003,.02);y+=lay(len(y),(np.concatenate([np.zeros((int((e2+t)*SR),2)),st(q,p,0)]),g))
    pre=rev(fade(filt((P['mob']+P['dem']).mean(1)[int((TS[i][-1]-.75)*SR):int((TS[i][-1]-.45)*SR)],200,5200),.002,.25));pre=st(pre*np.linspace(0,1,len(pre))**2,0,15)*10**(-7/20);N=len(pre);y=np.concatenate([pre,y]);D=N/SR-.06;y=y[int(.06*SR):];y=hall2(y,.05,.4,2600);mv=lambda L_:[round(a+D,3) for a in L_];return out(y,low=1.),dict(at=mv(d['at']),beat=mv(d['beat']+Q),cut=[(a+D,b+D) for a,b in d['cut']],end=e2+D)
OPT={1:opt1,2:opt2,3:opt3,4:opt4}
if __name__=='__main__' and len(sys.argv)>1 and sys.argv[1]=='opts':
    from scipy.io import wavfile
    J={}
    for o in [int(a) for a in sys.argv[2:]] or OPT:
        for i in(1,2,3):y,d=OPT[o](i);wavfile.write(f'{C2}/o{o}_{i}.wav',SR,(np.clip(y,-1,1)*32767).astype('i2'));J[f'{o}_{i}']=d;print(o,i,round(len(y)/SR,2),'s, words end',round(d['end'],2))
    q=f'{C2}/opts.json';K=json.load(open(q)) if os.path.exists(q) else {};K.update(J);json.dump(K,open(q,'w'))
if __name__=='__main__' and len(sys.argv)>1 and sys.argv[1]=='align':
    from scipy.io import wavfile
    for n in SPAN:
        for i in(1,2,3):x=norm(al(n,i),.8);wavfile.write(f'{C2}/a_{n}_{i}.wav',SR,(x*32767).astype('i2'))
    print('ok')

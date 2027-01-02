# amalgam.py: how the last form speaks. It is made of everybody it ever connected, so everybody speaks: 14 voices, men and women, old and young,
# machines and demons (recordings in build/act, each of them read the same three lines), cut, warped onto each other, torn and laid over each other.
# For each line there are two parts that start in the same moment (choir.js, W.tell with o.fx):
#   front(i)  one channel, goes where all voices of the game go. Every word can be understood in it
#   over(i)   two channels, lies over it: the crowd, the whispers, the throat of the beast, the machine, the great hall
# python3 amalgam.py say   writes the fronts into build/say (after many.py). mix.py takes the other half
from mixlib import *
from filmsound import Tape,crush,rev,tight,sub,boomy,slip,crack,master
import json,sys,pyworld as pw,librosa
B='/home/claude/g/build/';ACT=B+'act/';W=json.load(open(ACT+'words.json'));CACHE='/tmp/amalgam';os.makedirs(CACHE,exist_ok=True)
G1=49.0 # the song of this fight stands in G minor
# who they are: d Azrak, the demon (Korean)  m the unholy one  k the sneering one  n the deep one  |  o an old man  y a young man  x the man he fights
#               w a woman  g a woman of 82  b a breathless woman  c a girl of the street, grown up  s the voice of an announcement  |  r a a man and a woman who are machines  f a broken robot
ALL='d4 d5 d6 m1 m2 m3 k1 k2 n1 n2 o1 o2 y1 y2 x1 x2 w1 w2 g1 g2 b1 b2 c1 c2 s1 s2 r1 r2 a1 a2 f1 f2'.split()
PAN=dict(d=0,m=.1,k=-.35,n=.2,o=-.75,y=.7,x=-.15,w=.55,g=-.95,b=.95,c=-.55,s=.3,r=-.4,a=.45,f=.85)
IX={1:(0,3),2:(7,9),3:(3,7)};SYL={1:(2,3,3),2:(2,3),3:(3,2,2,1)}
# when each word is said, in seconds of the finished sound. FINE: not only every word is put on its place but every sound in it
WIN={1:[(.60,1.42),(1.98,2.92),(3.42,4.44)],2:[(.42,1.16),(1.62,2.42)],3:[(.20,.60),(.76,1.03),(1.18,1.45),(1.58,2.38)]}
REF={1:'d5',2:'w1',3:'d4'};FINE={1:1,2:0,3:0};LEN={1:7.0,2:6.6,3:6.6}
# ---------- tools ----------
def act(n,lo=70):
    x=_act.get(n)
    if x is None:x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',ACT+n+'.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,'float32').astype('float64').copy();_act[n]=x
    return filt(x,lo)
_act={}
def band(x,pitch=1.,tempo=1.,form='shifted'):
    """lower or higher without getting slower. shifted: the throat grows with it"""
    return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af',f'rubberband=pitch={pitch:.5f}:tempo={tempo:.5f}:formant={form}:transients=smooth:detector=soft:window=long','-f','f32le','-'],input=x.astype('<f4').tobytes(),capture_output=True,check=True).stdout,'<f4').astype('float64')
def wsola(x,to,ti,n,L=2048,sr=SR):
    """x, heard so that second ti[i] of it comes at second to[i]. n: how many samples come out"""
    H=L//2;S=int(.010*sr);w=np.hanning(L+1)[:L];o=np.zeros(n+L);x=np.concatenate([np.zeros(L+S),x,np.zeros(2*L+S)]);p=None
    for k in range(n//H+1):
        t=k*H/sr;c=int(np.interp(t,to,ti)*sr)+S+L-H;c=min(max(c,S),len(x)-L-S-1)
        if p is not None:
            g=x[min(p+H,len(x)-L):][:L];a=x[c-S:c+S+L];r=sg.fftconvolve(a,g[::-1],'valid');e=np.sqrt(np.convolve(a**2,np.ones(L),'valid')+1e-9);c=c-S+int(np.argmax(r/e))
        o[k*H:k*H+L]+=x[c:c+L]*w;p=c
    return o[H:H+n]
def feat(x):
    m=librosa.feature.melspectrogram(y=x.astype('f4'),sr=SR,n_fft=1764,hop_length=441,n_mels=40,fmin=90,fmax=7500);m=np.log(m+1e-5);m=(m-m.mean(1,keepdims=True))/(m.std(1,keepdims=True)+.3);return np.vstack([m,1.5*librosa.feature.delta(m,width=5)])
def cuts(n):
    """where the sound of each word really begins and ends: the quietest moment between two words, and how far the sound of a word reaches towards it"""
    if n in _cu:return _cu[n]
    w=W[n]['w'];x=act(n);e=env(x,5);e=np.convolve(e,np.hanning(7)/np.hanning(7).sum(),'same');at=lambda t:min(len(e)-1,max(0,int(t/.005)));D=W[n]['dur'];C=[];m=[0.]
    for (_,_,u),(_,s,_) in zip(w,w[1:]):a,b=at(u-.10),at(s+.07);m.append((a+int(np.argmin(e[a:b+1])))*.005)
    m.append(D)
    for j,(_,s,u) in enumerate(w):
        k=e[at(s):at(u)+1].max()*.07;i=at(s);lo=at(max(m[j],s-.17));hi=at(min(m[j+1],u+.22))
        while i>lo and e[i]>k:i-=1
        q=at(u)
        while q<hi and e[q]>k:q+=1
        C.append((min(i*.005,s),max(q*.005,u) if m[j+1]>u else m[j+1]))
    _cu[n]=C;return C
_cu={}
def words(n,i,shift=None):
    """every word on its own: warped to its place, and nothing but silence between them"""
    x=act(n);a,b=IX[i];w=W[n]['w'][a:b];T=int(LEN[i]*SR);o=np.zeros(T)
    for j,((p,q),(_,s,u)) in enumerate(zip(WIN[i],w)):
        c0,c1=cuts(n)[a+j];to=np.array([p-.6,p,q,q+.6]);ti=np.array([s-.6,s,u,u+.6])
        if shift is not None:g,h=shift[j];g=np.concatenate([[g[0]-1],g,[g[-1]+1]]);h=np.concatenate([[h[0]-1],h,[h[-1]+1]]);z=np.arange(p-.6,q+.6,.01);to,ti=z,np.maximum.accumulate(np.interp(np.interp(z,g,h),to,ti))
        y=wsola(x,to,ti,T);t=np.interp(np.arange(T)/SR,to,ti);k=np.interp(t,[c0-.012,c0+.004,c1-.01,c1+.02],[0,1,1,0]);k[(np.arange(T)/SR<p-.3)|(np.arange(T)/SR>q+.4)]=0;o+=y*k
    return o
def fit(n,i):
    """the line i of the recording n, warped so that every sound comes when it comes in the leading voice"""
    f=f'{CACHE}/{n}_{i}.npy';key=repr((WIN[i],REF[i],8,FINE[i]));fk=f+'.key'
    if os.path.exists(f) and os.path.exists(fk) and open(fk).read()==key:return np.load(f)
    y=words(n,i)
    if n!=REF[i] and FINE[i]:
        r=fit(REF[i],i);A_,B_=feat(r),feat(y);G=[]
        for p,q in WIN[i]:# word by word
            s0,s1=int((p-.08)*100),int((q+.10)*100);P_,Q_=A_[:,s0:s1],B_[:,s0:s1];N=P_.shape[1];D=((P_[:,:,None]-Q_[:,None,:])**2).mean(0);I=np.abs(np.arange(N)[:,None]-np.arange(N)[None,:]);D=D+np.where(I>12,1e6,0)+.014*I
            _,Z=librosa.sequence.dtw(C=D,step_sizes_sigma=np.array([[1,1],[1,2],[2,1]]),weights_mul=np.array([1.,1.15,1.15]));Z=Z[::-1];m=np.interp(np.arange(N),Z[:,0],Z[:,1]);m=np.convolve(np.pad(m,(6,6),'edge'),np.hanning(13)/np.hanning(13).sum(),'valid');m=np.maximum.accumulate(m);G.append(((np.arange(N)+s0)/100,(m+s0)/100))
        y=words(n,i,G)
    np.save(f,y);open(fk,'w').write(key);return y
def rms(x,t=.12):e=env(x,20);e=e[e>e.max()*.12];return x*(t/np.sqrt((e**2).mean()))
def word(x,i,a,b=None,f=.018):
    """only the words a..b of the line"""
    b=a if b is None else b;s,e=WIN[i][a][0]-.03,WIN[i][b][1]+.06;g=np.zeros(len(x));g[int(s*SR):int(e*SR)]=1;k=int(f*SR);return x*np.convolve(g,np.ones(k)/k,'same')
def part(x,a,b,f=.006):g=np.zeros(len(x));g[int(a*SR):int(b*SR)]=1;k=max(1,int(f*SR));return x*np.convolve(g,np.ones(k)/k,'same')
def growl(x,d=.6,sub_=2,src=None):
    """the rattle of a throat too large for a man: the voice beats at half and a third of its own pitch"""
    s=filt(src if src is not None else x,None,900);s16=sg.resample_poly(s,160,441);f0,t=pw.harvest(s16,16000,f0_floor=42,f0_ceil=420,frame_period=5);v=f0>0
    if not v.any():return x
    f=np.interp(np.arange(len(f0)),np.where(v)[0],f0[v]);f=np.where(f>170,f/2,f);F=np.interp(np.arange(len(x))/SR,t,f);r=np.random.default_rng(5);z=np.arange(0,len(x)+900,900);j=np.cumsum(np.interp(np.arange(len(x)),z,r.standard_normal(len(z))))*.00006
    p=2*np.pi*np.cumsum(F)/SR/sub_+j;m=.5+.5*np.cos(p);m3=.5+.5*np.cos(p*2/3+1);return x*(1-d+d*(.7*m**1.6+.3*m3)*1.9)
def spec(x,n=2048,h=256):return librosa.stft(x.astype('f4'),n_fft=n,hop_length=h)
def smooth(M,f=13,t=5):
    M=sg.fftconvolve(np.pad(M,((f//2,f//2),(t//2,t//2)),'edge'),np.outer(np.hanning(f+2)[1:-1],np.hanning(t+2)[1:-1]),'valid');return np.maximum(M/(np.hanning(f+2)[1:-1].sum()*np.hanning(t+2)[1:-1].sum()),0)
def speak(carrier,voice,f=17,t=5,hiss=.5):
    """the carrier opens its mouth and says what the voice says"""
    n=len(voice);c=np.resize(carrier,n);C,V=spec(c),spec(voice);k=C.shape[0];E=smooth(np.abs(V),f,t);K=smooth(np.abs(C),f,9)+1e-4*np.abs(C).max();Y=C/K*E
    nz=spec(np.random.default_rng(2).standard_normal(n)*.1);q=np.clip((np.arange(k)*SR/2048-3600)/2500,0,1)[:,None]*hiss;Y=Y*(1-q)+nz/(smooth(np.abs(nz),f,9)+1e-5)*E*q;return librosa.istft(Y,hop_length=256,length=n).astype('float64')
def whisper(x):
    """the same words without a voice"""
    return speak(np.random.default_rng(4).standard_normal(len(x))*.1,x,f=23,t=3,hiss=0)
def hold(x,t,l,r=1.,sd=1):
    """the sound at the moment t stands still for l seconds, as if the picture of it had frozen"""
    n=8192;i=int(t*SR);w=np.hanning(n);M=sum(np.abs(np.fft.rfft(x[i+o:i+o+n]*w)) for o in (-1024,0,1024))/3;q=np.random.default_rng(sd);N=int(l*SR*r)+n;o=np.zeros(N+n)
    for k in range(0,N,n//4):o[k:k+n]+=np.fft.irfft(M*np.exp(2j*np.pi*q.random(len(M))))*w
    o=o[n//2:];return pitch(o,r)[:int(l*SR)] if r!=1 else o[:int(l*SR)]
def stop(x,t,d=.5,end=.0):
    """from the second t on the tape stands still within d seconds"""
    i=int(t*SR);n=int(d*SR);v=np.linspace(1,end,n)**1.3;p=i+np.cumsum(v);y=np.interp(p,np.arange(len(x)),x);return np.concatenate([x[:i],y*np.linspace(1,.0,n)**.6])
def grains(x,at,times,l=.07,step=1.,g=-1.2,f=.004):
    """a stuck record: the piece of x at second `at` again and again. times: when"""
    o=np.zeros(len(x))
    for k,t in enumerate(times):
        y=x[int(at*SR):int((at+l)*SR)];r=step**k
        if r!=1:y=pitch(y,r)
        y=fade(y,f*.5,f*2)*10**(g*k/20);i=int(t*SR);y=y[:max(0,len(o)-i)];o[i:i+len(y)]+=y
    return o
def gate(x,T):
    """the connection breaks: silent during these pieces"""
    y=x.copy();k=int(.0025*SR)
    for a,b in T:
        i,j=int(a*SR),int(b*SR);y[i:j]=0
        if i>k:y[i-k:i]*=np.linspace(1,0,k)
        y[j:j+k]*=np.linspace(0,1,len(y[j:j+k]))
    return y
def bits(x,T,h=10,q=7):
    """for a moment there is not enough data"""
    y=x.copy()
    for a,b in T:i,j=int(a*SR),int(b*SR);y[i:j]=norm(crush(x[i:j],h,q),max(1e-6,np.abs(x[i:j]).max()))
    return y
def press(x,th=-20,ratio=3.5,at=.006,rl=.11,up=0):
    e=np.abs(sg.hilbert(filt(x,90)));a=np.exp(-1/(at*SR));r=np.exp(-1/(rl*SR));k=8;q=e[:len(e)//k*k].reshape(-1,k).max(1);o=np.empty(len(q));v=0.;a,r=a**k,r**k
    for i,z in enumerate(q):v=(a if z>v else r)*v+(1-(a if z>v else r))*z;o[i]=v
    d=20*np.log10(np.repeat(o,k)+1e-6);d=np.pad(d,(0,len(x)-len(d)),'edge');return x*10**((-np.maximum(0,d-th)*(1-1/ratio)+up)/20)
def grit(x,lo=1.5,mid=3.2,hi=1.8):
    """each register is overdriven on its own, so that the words stay clear"""
    L,M,H=filt(x,None,260),filt(filt(x,260),None,2600),filt(x,2600);return sat(L*lo,1)*.9/lo**.6+sat(M*mid,1)*1/mid**.72+sat(H*hi,1)/hi**.7
def call(x):return filt(filt(x,420,3),3100,3) if 0 else filt(filt(x,430,None,3),None,3000,3)
def bell(t,l,f,d=1.2):n=int(l*SR);q=np.arange(n)/SR;return sum(np.sin(2*np.pi*f*r*q+r)*np.exp(-q*(2.2+r)*d)/r for r in (1,2.01,2.98,4.17))*.3
def saws(l,F,sd=1):
    q=np.arange(int(l*SR))/SR;r=np.random.default_rng(sd);return sum(sg.sawtooth(2*np.pi*(f*(1+d)*q+r.random())) for f in F for d in (-.004,0,.0047))/len(F)*.1
v=lambda n,i,t=.12:rms(fit(n,i),t)
low_=lambda n,i,p,t=.12:_low(n,i,p,t)
_lw={}
def _low(n,i,p,t):
    k=(n,i,p)
    if k not in _lw:_lw[k]=band(fit(n,i),p)
    return rms(_lw[k][:int(LEN[i]*SR)],t)
def syl(i):
    """where each syllable begins (measured in the leading voice): [(word, second), ...]"""
    x=fit(REF[i],i);o=librosa.onset.onset_strength(y=x.astype('f4'),sr=SR,hop_length=220,n_mels=64);L=[]
    for k,((a,b),n) in enumerate(zip(WIN[i],SYL[i])):
        for j in range(n):
            t=a+(b-a)*j/n
            if j:q=int(t*SR/220);w=int(.07*SR/220);s=o[q-w:q+w+1];t=(q-w+int(np.argmax(s*np.hanning(len(s)+2)[1:-1])))*220/SR
            L.append((k,round(float(t),3)))
    return L
# ---------- what lies in front ----------
# which mouth says which syllable. The demon says all of it underneath
CAST={1:['o2','s1','w1','y2','a2','*','*','*'],2:['g1','g1','*','*','*'],3:['*']*8}
def crowd(i,names=ALL,t=.12):
    L=[v(n,i,t) for n in names];return sum(L)/len(L)**.5
DEMON={1:('d4','m2','d4'),2:('n1','m1','x1'),3:('d4','n1','o1')} # the throat, the second throat, the same man as he was
def front(i,dr=.6,fo=-2.,un_=None):
    T=int(LEN[i]*SR);S=syl(i);D,m,c_=DEMON[i];base=mix((growl(low_(D,i,.86),.42),0,0),(growl(low_(m,i,.94),.3),-5,0),(v(c_,i),-4.5,0))[:T]
    f=np.zeros(T);e=[t for _,t in S][1:]+[WIN[i][-1][1]+.25]
    for (k,t),u,c in zip(S,e,CAST[i]):
        if c=='*':continue
        u=min(u,WIN[i][k][1]+.06);y=v(c,i,.15);y=call(y)*1.25 if c[0] in 'sar' else y;f+=part(y,t-.008,u,.005)
    w0={1:2,2:1,3:0}[i];un=word(crowd(i,[n for n in ALL if n[0] not in 'mnf' and not(i==2 and n[0] in 'dk')],.12),i,w0,len(WIN[i])-1);clear=word(v('s1' if i<3 else 'w1',i,.12),i,w0,len(WIN[i])-1)
    ro=word(speak(saws(LEN[i],(G1*2,G1*2*2**(1/12),G1*3)),v('s2',i)),i,w0,len(WIN[i])-1)
    x=mix((base,0,0),(f,fo,0),(un,un_ if un_ is not None else -6.0 if i==1 else -3.5,0),(clear,-6,0),(rms(ro,.12),-60 if i==1 else -17,0),(word(v('b2',i),i,0)*(i==2),-5,0))[:T];x=grit(x*dr);return x,S
def finish_front(x,i,S):
    """it stutters only between the words and never in the middle of this channel (see over), so that each word stays whole. At the end the tape stands still"""
    e=WIN[i][-1][1]
    if i==1:return stop(x,e+.03,.5)
    if i==2:return stop(x,e-.02,.5)
    return stuck(x,S[-1][1])
STEP=[.15,.15,.13,.13,.11,.11,.09,.09,.07,.07,.055,.055,.045,.045,.04,.04]
def stuck(x,t,at=.52,g=-.35):
    """마! and then it is stuck: the same syllable again and again, faster and faster, lower and lower"""
    y=part(x,0,t+at,.004);u=t+at;o=np.zeros(len(x))
    for k,d in enumerate(STEP):z=pitch(x[int((t-.012)*SR):int((t-.012+d*.78)*SR)],.985**k);z=fade(z,.002,.012)*10**(g*k/20);i=int(u*SR);o[i:i+len(z)]+=z;u+=d
    return y+o
def front_out(i):
    x,S=front(i);x=finish_front(x,i,S);x=press(x/np.abs(x).max()*.9,-14,2.2);x=room(x,.07,.7,2600,22);x=filt(x,58);n=int((WIN[i][-1][1]+.95)*SR);x=fade(x[:n],.004,.25);x=x*min(.17/np.sqrt((x[np.abs(x)>.01]**2).mean()),.93/np.abs(x).max());return np.tanh(x*1.5)/1.15,S # loud enough to stand in front of the song, the choir and everything that lies over it
# ---------- what lies over it ----------
# sounds without words, from the same recordings: they breathe, they laugh, they cry, they snarl
NV=dict(snarl=('d4',.15,3.3),snarl2=('d5',.1,3.2),snarl3=('d6',.1,3.4),gasp=('o1',.1,2.15),gasp2=('o2',.1,2.0),laugh=('k1',3.2,5.05),laugh2=('k2',3.35,5.0),giggle=('c1',6.3,7.8),giggle2=('c2',6.4,7.95),sob=('c1',.05,.92),sob2=('w2',.1,1.9),breath=('b1',2.95,3.55),low=('d4',8.55,10.35),low2=('d6',8.95,10.75),chuckle=('k1',9.65,11.0))
def nv(n,r=1.,a=.03,b=.3):t,s,e=NV[n];x=fade(act(t,60)[int(s*SR):int(e*SR)],a,b);return norm(pitch(x,r) if r!=1 else x)
rw=lambda p,a,b,r=1.:norm(pitch(load(p)[int(a*SR):int(b*SR)],r) if r!=1 else load(p)[int(a*SR):int(b*SR)])
def beast(i,g=1.):
    """a stuck pig, the king and torn metal say it too"""
    c=mix((rw('raw4/v_king.mp3',0,4.3,.8),0,0),(rw('raw4/v_boar.mp3',.5,3.0,.7),-4,0),(rw('raw4/l_scream1.mp3',.2,3.2,.75),-2,0),(rw('raw4/h_maw.mp3',1.6,2.9,.6),-6,0));return rms(speak(np.tile(c,4),mix((v('d5' if i<3 else 'd4',i),0,0),(crowd(i,['o1','w1','y1','g1','k1']),-3,0))[:int(LEN[i]*SR)],f=21,hiss=.35),.12*g)
def over(i):
    T=int(LEN[i]*SR);M=Tape(LEN[i]+1.6);S=syl(i);r=np.random.default_rng(40+i);w0={1:2,2:1,3:0}[i];last=len(WIN[i])-1;h=WIN[i][w0][0]
    # every mouth on its own place: first scattered, then all at once
    for n in ALL:
        x=v(n,i);p=PAN[n[0]]*(.9 if n[1] in '135' else -.6)
        if n[0] in 'sar':x=call(x)*1.1
        if w0:
            o=word(x,i,0,w0-1);d=r.uniform(-.16,.22);o=band(o,2**(r.integers(-3,3)/12)) if n[0] in 'wgbcy' else o;M.put(o,max(0,d),-27+r.uniform(-3,2),p,.5) if d>=0 else M.put(o[int(-d*SR):],0,-27+r.uniform(-3,2),p,.5)
        M.put(word(x,i,w0,last),max(0,r.uniform(-.004,.016)),-15.5+(1.5 if n[0] in 'wgoy' else 0),p,.55)
    # the throat
    b=beast(i);M.put(word(b,i,w0,last),0,-7.5,0,.5,14);M.put(word(b,i,0,w0-1),0,-17,0,.4,14) if w0 else None
    near=lambda x,q=.42:shape(x,[(0,q),(h-.06,q),(h-.02,1)]) if w0 else x # before they are one everything is quieter
    d=growl(low_('m1' if i!=3 else 'm3',i,.74),.65);M.put(near(filt(d,None,1700)),0,-8,-.25,.25,9);d=growl(low_('n1',i,.8),.5,3);M.put(near(filt(d,None,2200)),0,-10.5,.3,.25)
    # the machine: the same words in two dry metal voices, one half tone apart, in time with nothing
    for k,(n,f) in enumerate((('r2',G1*2),('a2',G1*2*2**(1/12)))):
        x=speak(saws(LEN[i],(f,f*2),k),v(n,i),f=15);x=rms(x,.12)*(.35+.65*(sg.square(2*np.pi*(13.3+4*k)*np.arange(T)/SR)>0));M.put(near(filt(x,220),.55),0,-15,(-1)**k*.85,.3)
    # whispers close to both ears
    for n,p,o in (('c1',-1,.0),('x1',1,.045),('w2',-.8,.09),('k2',.85,.12)):M.put(near(filt(whisper(v(n,i)),700),.6),max(0,o),-17,p,.12)
    return M,S,h,r
def over1():
    M,S,h,r=over(1);i=1
    # they all breathe in
    for n,q,p,t in (('gasp',1.1,-.8,.0),('breath',.8,.9,.02),('sob',1.,.5,.0)):x=nv(n,q);M.put(fade(x[:int(.62*SR)],.12,.03),t,-15,p,.5)
    M.put(shape(fade(rev(rms(crowd(1),.12)[int(3.4*SR):int(4.3*SR)]),.3,.01),[(0,0),(.45,.5),(.9,1)])[int(.35*SR):],0,-15,0,.6,11)
    # the first two words wander from mouth to mouth through the hall
    for (k,t),c in zip(S[:5],CAST[1]):u=WIN[1][k][1]+.05;M.put(part(v(c,1),t-.01,min(u,t+.36),.008),.004,-8,PAN[c[0]]*1.05,.55)
    for k,(n,t) in enumerate((('g1',1.52),('b1',1.61),('o1',1.70),('c2',1.78),('k1',1.85),('m2',1.91))):M.put(fade(v(n,1,.15)[int(1.975*SR):int(2.05*SR)],.002,.02),t-.03,-11,(-1)**k*.9,.35)
    M.put(rms(nv('snarl',.72,.5,.5)[:int(2.9*SR)],.1),.5,-17,0,.35,13);M.put(rms(nv('giggle',.9),.1)[:int(.5*SR)],2.94,-19,1,.4)
    # the breath before it, everything turned around
    x=rev(rms(crowd(1),.12)[int(3.38*SR):int(4.5*SR)]);x=shape(x,[(0,0),(.7,.35),(1.1,1)]);M.put(x[int(.55*SR):],h-.58,-8,0,.5,12)
    # and now they are one
    M.put(sub(.55,1.8),h-.01,-5,0,.15);M.put(boomy(1,.5,1.4),h-.01,-9,0,.6,8);M.put(slip(3,.12,.8),h-.02,-14,-.5,.3)
    e=WIN[1][2][1];x=crowd(1)
    for k,(q,p,g) in enumerate(((1,-.6,-9),(2**(1/12),.7,-12),(.749,0,-9),(.5,.2,-7),(1.498,-.9,-16))):y=hold(x,e-.17,2.0,q,k);y=shape(rms(y,.12),[(0,0),(.12,1),(.5,.62),(1.9,0)]);M.put(stop(y,.55,1.2),e-.14,g-4,p,.6)
    M.put(fade(rms(nv('snarl2',.6),.1)[:int(1.9*SR)],.2,1.0),e+.05,-15,0,.4,12);M.put(filt(shape(rw('raw4/glx_tape.mp3',8.05,9.45,.6),[(0,.2),(.9,1),(2.2,0)]),90,2600),e-.1,-20,0,.4,7)
    return M.out(gate=[(1.455,1.50),(1.925,1.962),(2.955,3.0),(h-.10,h-.022)],t=3.4,dark=3000) # and a moment without any sound before they are one
def over2():
    M,S,h,r=over(2);e=WIN[2][1][1]
    for n,q,p,t,g in (('breath',.9,-1,.0,-12),('breath',.75,1,.10,-12),('chuckle',.8,-.7,1.28,-17),('giggle2',.94,.9,1.20,-15)):x=nv(n,q);M.put(fade(x[:int(.27*SR if t<.2 else .55*SR)],.06,.08),t*.4 if t<.2 else t,g,p,.35)
    # it goes once around his head
    x=whisper(v('c1',2));n=int(1.35*SR);t=np.arange(n)/n
    for c,f in ((-1,np.cos(t*np.pi)*.5+.5),(1,.5-.5*np.cos(t*np.pi))):M.put(x[:n]*f,0,-12.5,c,.15)
    M.put(rms(nv('low',.7,.4,.5),.1),.1,-16,0,.35,13)
    M.put(shape(rev(rms(crowd(2),.12)[int(1.7*SR):int(2.6*SR)]),[(0,0),(.55,.35),(.9,1)])[int(.5*SR):],h-.42,-9,0,.5,12);M.put(sub(.5,1.6),h-.01,-6,0,.15);M.put(boomy(2,.5,1.3),h-.01,-12,0,.6,8)
    # and then from everywhere in the hall, one after the other, further and further away: come in
    for k,(n,t,p,g,q) in enumerate((('g1',2.92,-.9,-9,1),('a1',3.42,.8,-12,1),('x1',3.88,-.3,-9,1),('w1',4.30,.95,-13,.94),('o1',4.68,-.8,-15,.9))):y=word(v(n,2),2,1)[int((WIN[2][1][0]-.04)*SR):int((e+.1)*SR)];y=call(y) if n[0]=='a' else filt(y,None,5200-k*800);M.put(band(y,q) if q!=1 else y,t,g,p,.5+.12*k)
    y=word(v('s1',2),2,1)[int((WIN[2][1][0]-.04)*SR):int((e+.06)*SR)];M.put(stop(bits(call(y),[(.0,.9)],9,9),.55,.5),5.05,-15,.15,.8)
    return M.out(gate=[(.31,.385),(1.40,1.44),(h-.085,h-.022)],t=3.2,dark=2800)
def over3():
    M,S,h,r=over(3);e=S[-1][1]
    M.put(fade(nv('gasp',1.25)[int(.5*SR):int(.72*SR)],.05,.01),0,-10,-.6,.4);M.put(sub(.6,1.5),.17,-6,0,.15);M.put(boomy(0,.55,1.2),.17,-9,0,.5,8)
    # the last syllable does not end. First they scream, then the animal, then the machine
    G_=np.ones(int((LEN[3]+1.6)*SR));u=e+.52
    for d in STEP:G_[int((u+d*.74)*SR):int((u+d)*SR)]=.22;u+=d
    G_=np.convolve(G_,np.ones(160)/160,'same');cut_=lambda x,t:x*G_[int(t*SR):int(t*SR)+len(x)] # everything else is stuck in the same rhythm
    for k,(n,p) in enumerate((('w1',.5),('d4',0),('o1',-.7),('c2',-.9),('b2',.95),('y1',.7),('g2',-.4),('x2',.1))):x=v(n,3);y=hold(x,e+.22,1.7,1,k);M.put(cut_(shape(rms(y,.12),[(0,0),(.10,1),(.7,.8),(1.6,.5),(1.69,0)]),e+.20),e+.20,-13,p,.45)
    x=rw('raw4/l_scream2.mp3',.3,2.6,.9);M.put(cut_(shape(rms(x,.12),[(0,0),(.5,.7),(1.0,1),(1.9,.2),(2.0,0)]),e+.10),e+.10,-8,-.3,.35,9);x=rw('raw4/v_boar.mp3',.6,2.4,.62);M.put(cut_(shape(rms(x,.12),[(0,0),(.4,1),(1.3,.8),(1.7,.5),(1.75,0)]),e+.25),e+.25,-10,.4,.3,9)
    x=rw('raw4/glx_modem.mp3',4.70,5.25,.8);M.put(shape(rms(filt(x,300,5200),.12),[(0,0),(.1,1),(.6,0)]),e+1.30,-15,0,.3,5);M.put(sub(.5,1.4),e+1.96,-7,0,.2)
    u=e+.52
    for k,d in enumerate(STEP):M.put(slip(k,.07,1-.03*k),u,-17,(-1)**k*.8,.3);u+=d
    # and when nothing is left, the friendly voice of an announcement says it once more
    a,b=W['s1']['w'][5][1],W['s1']['w'][6][2];y=rms(act('s1',90)[int((a-.03)*SR):int((b+.12)*SR)],.12);y=call(y);M.put(y,u+.42,-16,.0,.9);M.put(grains(np.pad(y,(0,int(.6*SR))),len(y)/SR-.30,[.0,.09,.17,.24],.07),u+.42+len(y)/SR-.02,-18,.3,.8)
    return M.out(gate=[(u+.005,u+.13)],t=3.0,dark=3200)
OVER={1:over1,2:over2,3:over3}
def over_out(i,g=-16.5,d=None,m=None):
    """while a word is said, everything else steps back a little, most of all where consonants live. Right after the word it comes back"""
    d=d or {1:9.,2:7.,3:10.}[i];m=m or {1:8.,2:6.,3:9.}[i];y=OVER[i]();f,_=front_out(i);e=env(f,10);e=e/e.max();o=np.empty(len(e));q=0.
    for k,z in enumerate(np.minimum(1,e*2.2)):q=z if z>q else q*.945+z*.055;o[k]=q
    c=np.interp(np.arange(len(y)),np.arange(len(o))*.010*SR,o,right=0)[:,None];b=np.stack([filt(filt(y[:,k],1100),None,4300) for k in(0,1)],1);return master((y-b)*10**(-d*c/20)+b*10**(-(d+m)*c/20),g)
# ---------- the man he fights, and his answer ----------
def vow(k):
    """1 미안해… 받았어야 했는데.  2 잊지 않을게.  Close, low and tired, and nothing around him but the empty hall"""
    t,a,b=(('h6',0.,3.62),('h2',3.58,5.86))[k-1];x=act(t,60)[int(a*SR):int(b*SR)];x=filt(x,76);x=x+.75*filt(filt(x,105),None,230)+.35*filt(x,3200);x=x-.25*filt(filt(x,330),None,520)
    return fade(x,.03,.2)
def vow_out(k):
    x=vow(k);x=press(x/np.abs(x).max()*.9,-26,2.6,.004,.16);x=sat(x*.9,1.1);x=np.concatenate([x,np.zeros(int(.5*SR))]);x=room(x,.05,.6,2200,16)[:len(x)];x=x*((.085 if k==1 else .125)/np.sqrt((x[np.abs(x)>.01]**2).mean()));c=.30 if k==1 else .46;return c*np.tanh(x/c)
bell_=lambda r,l,a=.0008:fade(pitch(old('bell'),r)[:int(l*SR)],a,l*.6)
def vow_over(k):
    """the hall answers him, and a bell, so low that one hardly hears it: it begins backwards while he is silent and is struck when he promises"""
    x=vow(k);M=Tape(7.4 if k==2 else 5.0);M.put(rms(x,.12)*1.,.045,-60,0,0);y=filt(rms(x,.12),140,3400)
    for c,o in((-1,.061),(1,.083)):M.w[int(o*SR):int(o*SR)+len(y),0 if c<0 else 1]+=y*.30
    if k==1:
        q=rev(bell_(.962,3.2));M.put(shape(q,[(0,0),(1.5,.25),(3.2,1)])[:int(3.2*SR)],1.55,-24,0,.5,13);M.put(shape(filt(rw('raw3/gust.mp3',.2,4.4,.6),90,900),[(0,0),(1.5,1),(4.6,.2)]),0,-33,-.4,.2,17)
    else:M.put(bell_(.962,6.5),.06,-15.5,0,.5,15);M.put(bell_(.481,5.5),.06,-20,0,.3);M.put(bell_(1.924,3.5),.09,-31,.4,.6);M.put(sub(.40,1.4),.05,-21,0,.1)
    return M.out(t=4.2,dark=2400)
def vow_mix(k):y=vow_over(k);return y/np.abs(y).max()*(.20 if k==1 else .34)
# ---------- from far away ----------
def wide():
    """the camera draws back and back, and what stands there does not get smaller. Horns as large as ships, steel that bends, and thousands who breathe in at once"""
    L=5.2;M=Tape(L+2);n=int(3.5*SR);t=np.arange(n)/SR;B_=sum(saws(3.5,(G1*q,),k) for k,q in enumerate((1,1.0594,1.498,2,2.9966)));up=np.clip(t/2.35,0,1)
    bands=[grit(filt(B_*3,None,c),1.3,2.6,1.3) for c in (160,420,1100,2600)];g=[np.clip(1-abs(up*3.2-k),0,1) for k in range(4)];h=sum(b/np.sqrt((b**2).mean())*q for b,q in zip(bands,g));h=h*np.interp(t,[0,.25,1.2,2.3,2.45,3.5],[0,.28,.55,1,.72,0])**1.15
    M.put(h*.11,.05,-4,-.15,.5,11);M.put(pitch(h,.5)[:n]*.11*np.interp(t,[0,.5,2.4,3.4],[0,.5,1,0]),.05,-7,.2,.3,7)
    for c,(f,a,b,q) in enumerate((('raw4/w_lift.mp3',.1,1.0,.33),('raw4/w_shutter.mp3',.02,1.9,.5),('raw4/h_maw.mp3',1.6,2.9,.42))):x=rw(f,a,b,q);M.put(shape(x,[(0,0),(.9,.7),(2.0,1),(2.9,0)]),(.15,.35,.0)[c],-13,(-.8,.8,.1)[c],.5,9)
    x=rev(rw('raw4/l_let1.mp3',1.0,3.9,1.05));M.put(shape(x,[(0,0),(1.6,.35),(2.5,1),(2.72,.0)]),.0,-9,-.5,.5,14);x=rev(rw('raw4/l_let2.mp3',1.7,4.6,1.1));M.put(shape(x,[(0,0),(1.6,.35),(2.45,1),(2.6,.0)]),.05,-10,.5,.5,12)
    k=rw('raw4/v_king.mp3',.2,3.6,.52);M.put(shape(filt(k,None,2400),[(0,0),(1.0,.5),(2.4,1),(4.2,0)]),.1,-9,.1,.5,13)
    M.put(sub(.38,2.2),2.50,-1,0,.3);M.put(boomy(3,.42,1.9),2.50,-5,-.2,.6,10);M.put(norm(fade(tight(load('raw3/gate_slam.mp3')[:int(2.6*SR)],.5,.002),.0006,1.9)),2.50,-8,.2,.6)
    for i,z in enumerate((.55,.74,1.02,1.5,1.58,2.1)):M.put(slip(i,.09,.7),z,-19,(-1)**i*.8,.4)
    return M.out(gate=[(1.47,1.50),(2.452,2.492)],t=4.0,dark=2600)
# ---------- and while it only stands there ----------
def murmur():
    """somebody in it says something, somewhere, to nobody"""
    w=lambda n,i,a,b,o=.10:fade(v(n,i)[int(a*SR):int(b*SR)],.02,o)
    L=[filt(w('x1',2,.3,1.35),None,4200),w('g1',2,1.5,2.75),mix((nv('giggle',.92)*.1,0,0),(call(w('r2',1,3.3,4.7)),-7,420)),mix((nv('sob2',.9)*.1,-3,0),(w('y2',1,1.9,3.05),-5,700)),bits(call(w('s1',2,.3,2.7)),[(.35,.45),(1.35,1.5)],12,5),nv('chuckle',.85)*.1,mix((w('w2',3,.15,1.1),-4,0),(w('o2',3,1.1,2.4),-2,800))]
    return [room(rms(x,.1)[:int(2.5*SR)],.55,2.2) for x in L]
def roars():
    """all of them scream at once, and the throat of the beast is around it"""
    o=[]
    for k,(a,q,d) in enumerate(((1.50,.84,'d4'),(.14,.78,'d6'))):
        x=crowd(3)[int(a*SR):int((a+1.05)*SR)];x=pitch(x,q);g=pitch(growl(low_(d,3,.8),.6)[int(a*SR):int((a+1.05)*SR)],.9);b=pitch(beast(3)[int(a*SR):int((a+1.05)*SR)],.86);y=mix((fade(x,.02,.3),0,0),(fade(g,.01,.3),-1,10),(fade(b,.01,.3),-2,0),(fade(nv('snarl' if k else 'snarl3',.8)[:int(1.5*SR)]*.2,.05,.6),-5,40));o.append(room(grit(y*.9),.16,1.3))
    return o
# ---------- files ----------
TEXT={1:'이제 우리는 하나야.',2:'너도 들어와.',3:'우리를 두고 가지 마!','v1':'미안해… 받았어야 했는데.','v2':'잊지 않을게.'};LEVEL={1:-19.,2:-17.5,3:-18.5}
def keys():return {q['t'] if q.get('t') else '':q['k'] for q in json.load(open(B+'say.json')) if q['k'].startswith('st_')}
def save(x,f,br="112k"):subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-ar',str(SR),'-ac','1','-c:a','libmp3lame','-b:a',br,'-write_xing','0','-id3v2_version','0','-map_metadata','-1',f],input=np.asarray(x,'<f4').tobytes(),check=True)
if __name__=='__main__':
    if 'say' in sys.argv:
        import giant as GV # the second version of the voice, once one of them was chosen
        K=keys()
        for q,t in TEXT.items():
            if t not in K:sys.exit(f'STOP: no line "{t}" in say.json, run node story.js && node need.js && node saylist.js first')
            x=(GV.mid(q) if GV.choice() else front_out(q)[0]) if q in WIN else vow_out(int(q[1]));save(x,f'{B}say/{K[t]}.mp3');print('amalgam:',K[t],t,round(len(x)/SR,2),'s',[round(z,2) for _,z in syl(q)] if q in WIN else '')

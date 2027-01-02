# amalgam3.py: the voice of the last form, third round. He liked number 4 (everything at once) and the glitches of number 2. New:
#  - a reverb that is broken itself: crushed, stuck, screeching, full of static. It lives in the gaps and steps back under the words
#  - for a syllable somebody is alone: a woman, a few women, the boss as he used to speak. Then all of them take the word away again
# python3 amalgam3.py [5 6 7] -> /tmp/am2/o<n>_<line>.wav and opts.json
import amalgam2 as A
from amalgam2 import *
SPAN['BS1']=((.57,2.17),(3.95,4.94),(6.73,8.31)) 
SPAN['BS2']=((0.58, 2.17), (2.91, 3.88), (4.64, 6.21)) # the one of his five voices that stands in front, alone and clear
# BS1: the ordinary voice of the boss (build/many.py with these three lines)
def pieces(y,f=.0015):
    m=min(int(f*SR),len(y)//2)
    if m:y=y.copy();y[:m]*=np.linspace(0,1,m)[:,None];y[-m:]*=np.linspace(1,0,m)[:,None]
    return y
_v={}
def voices(i):
    """people, clean and close: nothing else lies on them"""
    if i in _v:return _v[i]
    c=lambda m,p=0.,g=1.,lo=110:st(rms(np.tanh(filt(al(m,i),lo)/.5)*.5,.12)*g,p,0);b=c('BS1',0,1.1,70)
    W_=lambda m,p:st(rms(filt(whisper(al(m,i)),400)+al(m,i)*.10,.12)*1.15,p,0)
    _v[i]=dict(boss2=c('BS2',0,1.1,70),whL=W_('w1',-.85),whR=W_('w1',.85),whB=(W_('BS2',-.5)+W_('BS2',.5))*.6,woman=c('W3',-.15),women=(c('W4',-.8)+c('M1',.8)+c('W3',0)+c('L1',.3,.7))/1.7,boss=b,girl=c('M1',.25),grandma=c('L1',-.3),phone=st(rms(call(al('W4',i)),.12),.3,0),old=c('O1',.2),pair=(c('BS1',-.5)+c('W3',.5))/1.3,calm=c('w1',0.),few=(c('BS1',0)+c('W3',.5)+c('L1',-.7)+c('O1',.8)+c('M1',-.4))/1.9);return _v[i]
def wet(y,seed,end,tail=.75,size=1.0,a=(0,0,0),solo=(),keep=.1,duck=5.,cfg_low=0):
    """the hall is as broken as he is. a: dB of the three layers (broken echo, screech, static)"""
    r=np.random.default_rng(seed);N=len(y);L=int(size*1.3*SR);q=np.arange(L)/SR;W=np.zeros_like(y);src=filt(y.mean(1),220)
    for c in(0,1):
        h=np.random.default_rng(seed+50+c).standard_normal(L)*np.exp(-q*6.9/size);h=filt(h,260,6500);h/=np.sqrt((h**2).sum());W[:,c]=sg.fftconvolve(np.concatenate([np.zeros(int((.018+.011*c)*SR)),src]),h)[:N]
    def chop(x,lo,hi,stuck,hole,cr):
        o=np.zeros_like(x);t=0
        while t<N:
            k=int(r.uniform(lo,hi)*SR);e=min(N,t+k);u=r.random()
            if u<stuck and t>k:
                m=max(200,int(k/r.integers(2,5)));p=pieces(x[t-m:t]);z=np.concatenate([p]*(k//m+1))[:e-t]
            elif u<stuck+hole:z=None
            else:z=x[t:e]
            if z is not None:
                if r.random()<cr:
                    p=np.abs(z).max()+1e-9;z=np.stack([crush(z[:,c]/p,int(r.integers(5,34)),int(r.integers(4,7))) for c in(0,1)],1)*p
                o[t:e]=pieces(z)
            t=e
        return o
    B1=chop(W,.03,.11,.32,.2,.6)
    # the screech: the same echo an octave and more above itself, through a ring that slides
    S=np.stack([np.pad(x,(0,max(0,N-len(x))))[:N] for x in(band(W[:,0],1.335),band(W[:,1],1.89))],1);z=np.interp(np.arange(N)/SR,np.arange(0,N/SR+.3,.13),r.uniform(240,1500,len(np.arange(0,N/SR+.3,.13))));car=np.sin(2*np.pi*np.cumsum(z)/SR);S=np.tanh(S/.03)*.05*(.35+.65*car[:,None]);S=np.stack([filt(S[:,c],600,4300) for c in(0,1)],1);S=chop(S,.04,.16,.35,.42,.25)
    # static: it opens when the echo is loud, and it crackles
    e=np.abs(W).mean(1);e=np.maximum(sg.fftconvolve(e,np.ones(1323)/1323,'same'),0);g=np.repeat(r.random(N//48+1)**3,48)[:N];T=np.stack([filt(r.standard_normal(N),1500,9000) for _ in(0,1)],1)*(np.maximum(e,0)**.8*g)[:,None];T+=((r.random((N,2))<14/SR)*r.choice([-1,1],(N,2))*(e[:,None]**.8)*9);T=chop(T,.02,.14,.1,.35,0)
    # and underneath the same echo an octave lower: the hall growls back
    U=np.stack([np.pad(x,(0,max(0,N-len(x))))[:N] for x in(band(W[:,0],.5),band(W[:,1],.47))],1);U=np.tanh(U/.05)*.05;U=chop(U,.07,.2,.3,.12,.15)
    lev=lambda x:x/np.sqrt((x[e>e.max()*.1]**2).mean()+1e-12)*.10
    o=lev(B1)*10**(a[0]/20)+lev(S)*10**((a[1]-7)/20)+lev(T)*10**((a[2]-11)/20)+lev(U)*10**((cfg_low)/20)
    d=np.sqrt(sg.fftconvolve((y**2).mean(1),np.ones(1764)/1764,'same').clip(0));d/=np.percentile(d,92);o*=(1/(1+duck*np.minimum(d,1.3)**1.5))[:,None]*1.5
    g=np.ones(N)
    for s,u in solo:g[int(s*SR):int(u*SR)]=keep
    n=int(end*SR);t=np.arange(N-n)/SR;g[n:]=np.clip(1-t/tail,0,1)**1.1*.42;g[int((end+tail)*SR):]=0;return o*np.convolve(g,np.ones(90)/90,'same')[:,None]
def ms(y,m,s):
    """middle and sides, each with its own loudness"""
    M=y.mean(1);S=(y[:,0]-y[:,1])/2;return np.stack([M*m+S*s,M*m-S*s],1)
def ahead(x,t=.35,w=11.):
    """makes one channel wide: two copies, one a little lower and one a little later"""
    k=int(w*SR/1000);return np.stack([x,np.concatenate([np.zeros(k),x])[:len(x)]],1)*t
def under(y,c,mid,side,lo):
    """while a word is said in the middle, the others make room: most of all where consonants and vowels live (500 to 5500), and more in the middle than at the sides.
    Between the syllables they are back at once"""
    n=len(y);e=np.sqrt(sg.fftconvolve((c**2).mean(1),np.ones(1323)/1323,'same').clip(0));e=np.minimum(1,e/np.percentile(e[e>e.max()*.1],60));k=sg.fftconvolve(e,np.ones(880)/880,'same').clip(0,1)
    L=both(y,lambda x:sg.sosfiltfilt(sg.butter(2,500,'low',fs=SR,output='sos'),x));H=both(y,lambda x:sg.sosfiltfilt(sg.butter(2,5500,'high',fs=SR,output='sos'),x));B=y-L-H;g=lambda d:10**(-d*k/20)
    q=lambda Y,dm,ds:(lambda M,S:np.stack([M+S,M-S],1))(Y.mean(1)*g(dm),(Y[:,0]-Y[:,1])/2*g(ds));return q(L,lo,lo*.5)+q(B,mid,side)+q(H,mid*.35,1)*1.15
def lead(i,m,low=-3.,top=430,shk=0.,burn=0.):
    """what says the words: one single take, in the middle, dry. Two takes at once already blur the consonants (measured: one alone is understood without any hint, two are not).
    The monster in it is the same take an octave lower, and only the part of it below the words"""
    x=rms(filt(sh(m,i,1.,1.) if m[:2]!='BS' else al(m,i),130),.12);l=rms(filt(sh(m,i,.5,.72),None,top),.12)*10**(low/20);q_=parts(i)['pulse'][:len(x)];q_=np.pad(q_,(0,len(x)-len(q_)),'edge');x=x*(1-shk+shk*q_);x=x*(1-burn)+rms(np.tanh(x*14),.12)*burn*.8;y=st(x+l,0,0);y=eq(y,(340,-2.5,.8),(2000,2.,.8),(3600,4.,.8));y=squash(y/np.abs(y).max(),-20,3.,.004,.08);return y*.12/np.sqrt((y[np.abs(y).max(1)>.03]**2).mean())
GAPS={1:(.545,1.345),2:(.72,),3:(.66,1.11)} # between the words
def bursts(i,n,seed):
    """where nobody says a word, and above everybody's voice, the machine has all the room it wants"""
    P=parts(i);r=np.random.default_rng(seed+77);o=np.zeros((n,2));SRC=[P['steel'].mean(1),P['mob'].mean(1),P['dem'].mean(1),sh('W3',i,1.5,1.3)]
    for t in GAPS[i]+(TS[i][0]-.02,):
        u=t-.02
        for j in range(int(r.integers(3,6))): # a handful of splinters from ear to ear
            d=r.uniform(.016,.034);x=SRC[int(r.integers(4))];a=int(r.uniform(TS[i][1],TS[i][-1]-.3)*SR);k=int(d*SR);z=x[a:a+k];z=norm(crush(z/(np.abs(z).max()+1e-6),int(r.integers(6,26)),int(r.integers(3,6))),.3);z=fade(z,.0008,.0015);q=st(z,(-1)**j*r.uniform(.6,1),0);c=int(u*SR);e=min(n,c+k);o[c:e]+=q[:e-c];u+=d*.8
    h=chips(i,seed+9,4200);return o*1.1+h*1.3
def give(i,cfg):
    P=parts(i);k=TS[i][KEY[i]];n=int(T_[i]*SR);V=voices(i);L=legion(i,0,-4,-5,1,2,2,4 if i!=2 else 7);L=L*.75+shake(L,P['pulse'],.7)*.35
    # number 8 stands on number 3: the people scream in front, the others are behind them
    if cfg.get('base')==3:y=lay(n,(legion(i,2,-4,-3,-1,0,1,{1:3,2:6,3:3}[i]),0),(choir3(i),-1-(3 if i==2 else 0)),(relay(i,cfg['seed']+i,*Q2['sl'],('woman','grandma','girl','old','crowd')),-7))
    else:y=lay(n,(L,-1 if i!=2 else 0),(relay(i,cfg['seed']+i,*Q2['sl'],Q2['who']),cfg.get('cut',1)-(3 if i==2 else 0)),(choir3(i),-6-(3 if i==2 else 0)),(chips(i,31),-16))
    if cfg.get('scream'): # the base is number 3: the people are in front, in agony, and only a few cuts go through them
        y=lay(n,(legion(i,2,-4,-3,-1,0,1,{1:3,2:6,3:3}[i]),0),(choir3(i),-1-(3 if i==2 else 0)),(howl(i,[('w',-.8,1.),('s',.8,1.1),('o',.3,.95)],TS[i][0]),-9),(relay(i,cfg['seed']+i,*Q2['sl'],Q2['who']),-5),(chips(i,31),-16))
    y=holes(y,[(a,a+.022) for a in RIFT[i]])
    def tear(y,L):
      for kind,a,b in L: # every version is broken in its own way. None of this changes how long the line is
          if kind=='back':y=turned(y,a,b)
          elif kind=='up':y=again(y,a,(b-a)/6,6,1.09,-.6) # the scream hangs and climbs
          elif kind=='down':y=again(y,a,(b-a)/5,5,.88,0)
          elif kind=='buzz':y=again(y,a,.0125,int((b-a)/.0125),1.,0) # so short that it becomes a tone
          elif kind=='bits':y=broken(y,a,b,16,4)
          elif kind=='swap':z=y.copy();s_,e_,m_=int(a*SR),int(b*SR),int((a+b)/2*SR);h=min(m_-s_,e_-m_);z[s_:s_+h]=pieces(y[m_:m_+h]);z[m_:m_+h]=pieces(y[s_:s_+h]);y=z
      return y
    y=tear(y,cfg.get('gl',{}).get(i,()))
    R=np.sqrt((y[np.abs(y).max(1)>.03]**2).mean());V={q:v*R/.12 for q,v in V.items()};SOL=cfg['solo'][i];CL=cfg.get('clear');CL=dict(CL,**CL.get('per',{}).get(i,{})) if CL else None;V['me']=V[SOL[0][2]] if SOL else V['woman'] # me: whoever began the line
    if CL:C_=lead(i,CL['src'][i-1],CL.get('low',-3.),CL.get('top',430),CL.get('shk',0.),CL.get('burn',0.))*R/.12*10**(CL.get('g',1.)/20);y=ms(y,CL.get('cm',.8),1.45)
    if cfg.get('whisp'): # people whisper the same words around him, each a little early or late, and some of them walk from one ear to the other
        o=np.zeros((n,2));wp=cfg['whisp'];t=np.arange(n)/SR
        for j,(m,o_,p0,p1) in enumerate((('w1',0,-1,1),('W3',-.07,1,.3),('L1',.09,-.9,-.9),('O1',.05,.9,.9),('BS1',-.03,.5,-1),('M1',.14,-.4,-1),('x1',.19,1,.6),('g1',-.11,-1,0))):
            x=rms(filt(whisper(al(m,i)),500),.12);k_=int(o_*SR);x=np.roll(x,k_);q=(np.interp(t,[0,TS[i][-1]],[p0,p1])+1)*np.pi/4;o+=np.stack([x*np.cos(q),x*np.sin(q)],1)*.62
        ev=10**(np.interp(t,[0,k-.03,k,n/SR],[wp[0],wp[0],wp[1],wp[1]])/20);cv=10**(np.interp(t,[0,k-.03,k-.005,n/SR],[wp[2],wp[2],0,0])/20);y=y*cv[:,None]+o*R/.12*ev[:,None]
    for a,b,who in SOL: # alone. Then a breath that is sucked in, and everybody is there at once
        s,e=int(a*SR),int(b*SR);z=V[who][s:e];z=np.tanh(z*np.clip(R*cfg.get('sg',.9)/(np.sqrt((z**2).mean())+1e-9),.5,4)/.8)*.8;m=min(int(.055*SR),(e-s)//3);q=y[e:e+m][::-1]*np.linspace(0,.55,m)[:,None]**2;z=z.copy();z[-m:]+=q*(0 if any(abs(c[0]-b)<.01 for c in SOL) else 1);
        if CL:
            u=V[who][s:e] if who[:2]=='wh' else V[{'women':'woman','pair':'woman','few':'woman','boss':'boss2'}.get(who,who)][s:e].mean(1)[:,None]*[1,1];u=u*min(3.,R*CL.get('sg',1.05)/(np.sqrt((u**2).mean())+1e-9));C_[s:e]=pieces(eq(u,(340,-2.,.8),(3600,4.,.8))) if CL.get('swap',1) else C_[s:e];z=ahead(z.mean(1),.38,9+5*(len(who)%3));z[-m:]+=q*1.2
        y[s:e]=pieces(z);h=min(int(.09*SR),n-e);y[e:e+h]*=np.linspace(1.35,1,h)[:,None]
    if CL and CL.get('crush'):
        for kind,a,b in cfg.get('gl',{}).get(i,()):
            q=C_.copy();q=broken(q,a,b,9,5);C_=C_*(1-CL['crush'])+q*CL['crush']
    y=tear(y,cfg.get('gl2',{}).get(i,())) # and this happens to the one who is alone as well
    H=[(k-.055,k-.012)];y=holes(y,H);C_=holes(C_,H) if CL and CL.get('hole',1) else C_ if CL else None;ins=[(k-.012,[d for d,_ in cfg['try']])];t0=int(ins[0][0]*SR);extra=[]
    if CL: # the crowd is stuck while the word goes on in the middle. Nothing is put between two syllables, that was what made the words break
        u=t0
        for d,w in cfg['try']:
            g=pieces((V[w] if w else y)[t0:t0+int(d*SR)]);y[u:u+len(g)]=g*CL.get('tg',1.1) if w is None else ahead(g.mean(1),.8,13);extra.append(round(u/SR,3));u+=len(g)
        ins=[(ins[0][0],[])]
    else:
        Z=[y[:t0]]
        for d,w in cfg['try']:Z.append(pieces((V[w] if w else y)[t0:t0+int(d*SR)]))
        y=np.concatenate(Z+[y[t0:]])
    at,be,e=timing(i,ins);be=sorted(be+extra[1:]);D=0 if CL else sum(d for d,_ in cfg['try']);mp=lambda t:(t+(D if t>k-.005 else 0))*f;f=cfg.get('f',1.1)
    if cfg.get('late') and i!=2: # the glitch of number 2 on the syllable before the last
        t=(TS[i][-2]+.10)+D;y=again(y,t,.047,3,.94)
    if CL:y=y+bursts(i,len(y),cfg['seed'])*R/.12*.5*10**(CL.get('bg',0)/20)
    y=slow(y,f);C_=slow(C_,f) if CL else None;d=later(dict(at=at,beat=be,cut=H,end=e),f);e=d['end'];y=y+lay(len(y),*low_end(i,d['at'][KEY[i]],-8))
    # the last syllable is stuck, faster and faster; some of the tries belong to one person
    u=e-.25;src=y.copy();Q=[];dd=.076;p1=TS[i][-2]+.14
    for j in range(8):
        a=int(u*SR);b=int(dd*SR);w=cfg['end'][j%len(cfg['end'])]
        q=V[w][int(p1*SR):int(p1*SR)+b]*1.1 if w else src[int((e-.34)*SR):int((e-.34)*SR)+b];q=np.stack([pitch(q[:,c],.955**j) for c in(0,1)],1)[:b]*.95**j;q=pieces(q);need=a+len(q)
        if need>len(y):y=np.pad(y,((0,need-len(y)),(0,0)))
        y[a:a+len(q)]=q;Q.append(round(u,3));u+=dd;dd*=.84
    e2=u;y=y[:int(e2*SR)];y=np.pad(y,((0,int(1.0*SR)),(0,0)))
    if cfg.get('ghost'): # one of them is still there, for a moment. Then the hall snaps shut over it
        q=V[cfg['ghost']][int((TS[i][-2]+.05)*SR):int((TS[i][-2]+.27)*SR)]*.3;q=pieces(q,.006);a=int((e2+.10)*SR);y[a:a+len(q)]+=q
    pre=rev(fade(filt((P['mob']+P['dem']).mean(1)[int((TS[i][-1]-.75)*SR):int((TS[i][-1]-.45)*SR)],200,5200),.002,.25));pre=st(pre*np.linspace(0,1,len(pre))**2,0,15)*10**(-7/20);N=len(pre);y=np.concatenate([pre,y]);D0=N/SR;c=int(.06*SR);y=y[c:];D0-=.06
    if CL: # the clear voice gets exactly the same times, and then everybody else makes room for it
        C_=C_[:int((e+.10)*SR)];C_=fade(C_[:,0],.001,.12)[:,None]*[1,0]+fade(C_[:,1],.001,.12)[:,None]*[0,1];C_=np.concatenate([np.zeros((N,2)),C_])[c:];C_=np.pad(C_,((0,max(0,len(y)-len(C_))),(0,0)))[:len(y)];y=under(y,C_,CL.get('mid',12.),CL.get('side',6.),CL.get('lo',3.))
    so=[(mp(a)+D0,mp(b)+D0) for a,b,_ in SOL];w=wet(y+C_*.8 if CL else y,cfg['seed']*7+i,e2+D0,cfg['tail'],cfg['size'],cfg['wet'],so,cfg.get('keep',.1),cfg.get('duck',5.),cfg.get('low',0));
    if CL:w=under(ms(w,.45,1.7),C_,9.,5.,3.)
    y=y+w*R/.12*10**((cfg['amt']+(CL.get('wg',0) if CL else 0))/20)
    if CL:y=ms(y,1.08,CL.get('wide',1.6))*10**(CL.get('cg',0.)/20)+C_ # the horror gets back at the sides what it gave away in the middle
    y=y[:int((e2+D0+cfg['tail']+.05)*SR)];mv=lambda L_:[round(float(a+D0),3) for a in L_];return out(y,low=1.,pres=cfg.get('pres',1.5)),dict(at=mv(d['at']),beat=sorted(mv(d['beat']+Q)+[round(float(a),3) for a,_ in so]),cut=[(a+D0,b+D0) for a,b in d['cut']],end=e2+D0,solo=[(round(float(a),2),round(float(b),2),s[2]) for (a,b),s in zip(so,SOL)],talk=e2+D0)
CFG={
 # 8 EVERYBODY SCREAMS, BROKEN: number 3 with all of his notes
 8:dict(scream=1,pres=2.2,f=1.12,seed=320,solo={1:[(.36,.60,'woman'),(.84,1.02,'boss'),(1.66,1.84,'pair')],2:[(.44,.72,'boss'),(1.02,1.20,'woman')],3:[(.27,.44,'woman'),(.94,1.12,'boss'),(1.40,1.60,'women')]},**{'try':[(.11,'woman'),(.08,None),(.06,None)]},end=(None,None,None,'woman',None),tail=.7,size=1.2,wet=(1,1,0),low=1,amt=-4,keep=.5,duck=9.,late=1),
 # 5 FLASHES: three or four short flashes in every line
 5:dict(seed=90,solo={1:[(.36,.60,'woman'),(.84,1.02,'boss'),(1.66,1.84,'women'),(2.08,2.19,'boss')],2:[(.44,.72,'woman'),(1.02,1.20,'boss'),(1.50,1.62,'women')],3:[(.27,.43,'boss'),(.74,.93,'woman'),(1.40,1.60,'women'),(1.96,2.07,'boss')]},**{'try':[(.10,None),(.08,'woman'),(.06,None)]},end=(None,None,None,'boss'),tail=.55,size=.9,wet=(0,0,0),amt=-5,duck=12.,late=1),
 # 6 BROKEN HALL: the reverb is the monster. It screeches in every gap and goes on behind the one who is alone
 6:dict(seed=140,solo={1:[(.36,.60,'boss'),(1.04,1.34,'woman')],2:[(.44,.74,'woman'),(1.02,1.20,'boss')],3:[(.45,.67,'woman'),(1.16,1.38,'boss')]},**{'try':[(.10,None),(.08,'woman'),(.06,None)]},end=(None,),tail=.95,size=1.5,wet=(1,2,1),low=2,amt=-3,keep=.9,duck=9.,cut=0),
 # 7 TAKEN OVER: a person begins the line and is swallowed
 7:dict(seed=210,solo={1:[(.07,.60,'boss'),(.84,1.0,'woman'),(1.66,1.83,'women')],2:[(.07,.74,'woman'),(1.02,1.18,'boss')],3:[(.05,.68,'women'),(.94,1.10,'boss'),(1.40,1.58,'woman')]},**{'try':[(.13,'woman'),(.10,'boss'),(.07,None)]},end=(None,None,'woman',None,None),ghost='woman',gl={1:[('back',.70,.80),('down',1.16,1.34),('swap',1.92,2.10)],2:[('down',1.30,1.50),('back',1.56,1.66)],3:[('back',.80,.90),('swap',1.68,1.86),('down',1.94,2.14)]},tail=.7,size=1.0,wet=(0,1,0),amt=-5,duck=12.,late=1),
 # 8 EVERYBODY SCREAMS, second version: hundreds in agony. Their screams hang, climb and turn into a tone, and one of them gets through
 8:dict(base=3,seed=300,solo={1:[(.36,.58,'grandma'),(1.04,1.28,'woman'),(1.66,1.82,'boss')],2:[(.46,.70,'boss'),(1.02,1.2,'women')],3:[(.27,.43,'woman'),(.94,1.10,'boss'),(1.40,1.60,'girl')]},**{'try':[(.10,None),(.08,'women'),(.06,None)]},end=(None,None,None,'woman'),gl={1:[('up',.64,.80),('up',1.92,2.16)],2:[('buzz',.34,.39),('up',1.30,1.54)],3:[('up',.74,.90),('up',1.80,2.02)]},tail=.8,size=1.2,wet=(0,2,0),low=3,amt=-5,duck=12.,f=1.12),
 # 9 to 12: number 8 with the idea of number 7 (a person begins the line and is swallowed)
 # 9 SWALLOWED: the two of them put together
 9:dict(base=3,seed=410,solo={1:[(.07,.60,'boss'),(1.04,1.24,'woman'),(1.66,1.82,'grandma')],2:[(.07,.74,'woman'),(1.02,1.18,'boss')],3:[(.05,.68,'women'),(.94,1.10,'boss'),(1.40,1.58,'girl')]},**{'try':[(.13,'woman'),(.10,'boss'),(.07,None)]},end=(None,None,None,'woman'),gl={1:[('up',.64,.82),('up',1.92,2.16)],2:[('up',.82,1.0),('up',1.30,1.54)],3:[('up',.74,.90),('up',1.80,2.02)]},tail=.75,size=1.1,wet=(0,1,0),low=2,amt=-5,duck=12.,ghost='woman',f=1.12),
 # 10 ONE BY ONE: first one, then two, then a few, and then all of them
 10:dict(base=3,seed=520,solo={1:[(.07,.36,'woman'),(.36,.62,'pair'),(.62,1.04,'few'),(1.89,2.02,'boss')],2:[(.07,.43,'boss'),(.43,.76,'pair'),(.79,1.0,'few')],3:[(.05,.26,'girl'),(.26,.44,'pair'),(.44,.72,'women'),(.72,.94,'few'),(1.66,1.80,'woman')]},**{'try':[(.10,'few'),(.08,None),(.06,None)]},end=(None,),gl={1:[('up',1.04,1.30),('up',2.05,2.27)],2:[('up',1.34,1.60)],3:[('up',.96,1.10),('up',1.84,2.06)]},tail=.8,size=1.3,wet=(0,1,1),low=2,amt=-4,duck=11.,f=1.12),
 # 11 FIGHTING BACK: one person for the whole line, who comes up for air again and again, each time shorter
 11:dict(base=3,seed=630,solo={1:[(.07,.48,'woman'),(.64,.84,'woman'),(1.04,1.18,'woman'),(1.66,1.78,'woman'),(1.98,2.06,'woman')],2:[(.07,.56,'boss'),(.80,.96,'boss'),(1.12,1.22,'boss'),(1.50,1.58,'boss')],3:[(.05,.40,'grandma'),(.50,.70,'grandma'),(.94,1.08,'grandma'),(1.40,1.52,'grandma'),(1.88,1.96,'grandma')]},**{'try':[(.09,'me'),(.09,None),(.06,'me'),(.06,None)]},end=(None,'me',None,None),gl={1:[('swap',.86,1.02),('up',2.08,2.28)],2:[('back',.60,.74),('up',1.24,1.46)],3:[('swap',.74,.92),('up',1.66,1.86)]},tail=.6,size=.9,wet=(1,0,1),low=2,amt=-5,duck=12.,f=1.12),
 # 12 DRAGGED IN: the one who begins is calm. Then his own voice gets stuck, bends down and is torn into the scream
 12:dict(base=3,seed=740,solo={1:[(.07,.84,'boss'),(1.66,1.84,'calm')],2:[(.07,.78,'calm'),(1.02,1.18,'women')],3:[(.05,.92,'calm'),(1.40,1.58,'boss')]},**{'try':[(.14,'calm'),(.10,'women'),(.07,None)]},end=(None,None,'women',None),gl={1:[('up',.86,1.04),('up',1.94,2.18)],2:[('up',1.30,1.54)],3:[('up',.96,1.12),('up',1.80,2.02)]},gl2={1:[('buzz',.33,.37),('down',.62,.82)],2:[('down',.50,.74)],3:[('back',.28,.36),('down',.70,.90)]},tail=.9,size=1.4,wet=(1,1,0),low=3,amt=-4,duck=10.,ghost='calm',f=1.14)}
_c=dict(base=3,tail=.75,size=1.1,f=1.12);_up={1:[('up',.64,.82),('up',1.92,2.16)],2:[('up',.82,1.0),('up',1.30,1.54)],3:[('up',.74,.90),('up',1.80,2.02)]}
# 13 THEY WHISPER: everybody whispers the line around your head, then the last word is screamed
CFG[13]=dict(_c,seed=850,solo={1:[(1.98,2.10,'whR')],2:[(1.44,1.56,'whL')],3:[(1.16,1.38,'whR')]},whisp=(1.,-7.,-13.),**{'try':[(.10,None),(.08,'women'),(.06,None)]},end=(None,),gl={1:_up[1][1:],2:_up[2][1:],3:_up[3][1:]},wet=(0,1,1),low=2,amt=-4,duck=11.,ghost='whL')
# 14 IN YOUR EAR: full screaming that again and again drops to one whisper right at your ear
CFG[14]=dict(_c,seed=960,solo={1:[(.07,.36,'whL'),(.84,1.04,'whR'),(1.66,1.84,'whL')],2:[(.07,.43,'whR'),(1.02,1.2,'whL')],3:[(.05,.44,'whL'),(.94,1.10,'whR'),(1.40,1.60,'whL')]},whisp=(-7.,-7.,0.),**{'try':[(.10,None),(.08,'whB'),(.06,None)]},end=(None,None,'whB',None),gl=_up,wet=(0,1,1),low=2,amt=-4,duck=11.,ghost='whR')
# the clear middle (his note on 9 to 12: same effects, but the words have to be heard). src: who says the words of each line
for n,c in {9:('BS2','W3','W3'),10:('W3','W3','M1'),11:('W3','BS2','L1'),12:('BS2','w1','w1'),13:('w1','w1','W3'),14:('BS2','w1','W3')}.items():CFG[n]['clear']=dict(src=c,mid=9,side=4,lo=2)
# the mildest mix per line in which a recognizer without any hint hears the right words: loudness of the middle, and how far the others step back (dB)
B_=dict(low=0.,top=900,shk=.35,burn=.3,crush=.6,tg=1.7,wg=5,cg=4.,lo=0)
ST=[dict(B_,g=-1.,mid=3,side=0,cm=1.),dict(B_,g=1.,mid=5,side=0,cm=.95),dict(B_,g=2.,mid=7,side=1,cg=3.5,wg=4,cm=.85),dict(B_,g=3.,mid=9,side=1,cg=3.5,wg=4,cm=.7,shk=.2,burn=.2,top=600,crush=.4),dict(B_,g=4.,mid=11,side=2,cg=3.5,wg=4,cm=.6,shk=.1,burn=.1,top=500,low=-2.,crush=.3),dict(B_,g=4.,mid=11,side=2,cg=3.5,wg=4,cm=.5,shk=0,burn=0,top=430,low=-3.,crush=0)]
def per(n,c,noswap=()):CFG[n]['clear']['per']={j+1:dict(ST[q],**(dict(swap=0) if j+1 in noswap else {})) for j,q in enumerate(c)}
for n,c,w in((9,(4,5,4),(1,2)),(10,(4,4,3),(2,)),(11,(4,5,3),(2,)),(12,(5,5,5),(2,)),(13,(5,5,4),()),(14,(5,5,5),(1,3))):per(n,c,w)
for n,j in((9,1),(9,2),(10,2),(11,2),(12,1),(14,2)):CFG[n]['clear']['per'][j].update(g=6.5,bg=-4,mid=12,side=3) # these need a little more in the middle
if __name__=='__main__':
    from scipy.io import wavfile
    q=f'{C2}/opts.json';J=json.load(open(q))
    for o in [int(a) for a in sys.argv[1:]] or CFG:
        for i in(1,2,3):y,d=give(i,CFG[o]);wavfile.write(f'{C2}/o{o}_{i}.wav',SR,(np.clip(y,-1,1)*32767).astype('i2'));J[f'{o}_{i}']=d;print(o,i,round(len(y)/SR,2),'end',round(d['end'],2),d['solo'])
    json.dump(J,open(q,'w'),default=float)

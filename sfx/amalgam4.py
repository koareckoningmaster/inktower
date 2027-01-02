# amalgam4.py: the voice of the last form, fourth round ("its too slight"). Words and glitches no longer share the same moment. A word is said by a demon with everybody in his throat,
# then the machine breaks, as loud as the word: stuck syllables, dives, shrieks of data, the same word once more out of dry metal. A line is a list of such events.
# python3 amalgam4.py [15 16 17 18] -> /tmp/am2/o<n>_<line>.wav, opts.json
import amalgam3 as M3
from amalgam3 import *
WD={1:[(.06,.63,(0,1)),(.63,1.38,(2,3,4)),(1.38,2.50,(5,6,7))],2:[(.06,.77,(0,1)),(.77,1.90,(2,3,4))],3:[(.04,.71,(0,1,2)),(.71,1.13,(3,4)),(1.13,2.40,(5,6,7))]}
n_=lambda y,t=.16:y*(t/np.sqrt((y[np.abs(y).max(1)>.02]**2).mean()+1e-9))
drive=lambda y,g:np.tanh(y*g)/np.tanh(g)
_m={};WHO={1:'B1',2:'I1',3:'B1'}
def monster(i,bed=4.,chop=1):
    """the demon in the middle with his own octave below, and everybody around him, chopped by a motor"""
    k=(i,bed,chop)
    if k in _m:return _m[k]
    n=int(T_[i]*SR);D_=WHO[i];x=rms(filt(al(D_,i),80),.12);p=parts(i)['pulse'][:n];p=np.pad(p,(0,n-len(p)),'edge')
    low=rms(filt(sh(D_,i,.5,.7),None,1000),.12)*1.25;r=rms(parts(i)['steel'].mean(1)[:n],.12);v=x*(.75+.25*p)+low*(.35+.65*p)+r*.42;v=drive(v/np.abs(v).max(),2.6);c=st(v,0,0);c=eq(c,(2600,4.,.8),(120,3.,.8));c=n_(c,.15)
    b=lay(n,(legion(i,0,-3,0,3,3,1,-20),0),(choir3(i),1));b=n_(ms(drive(b/np.abs(b).max(),2.4),.7,1.5),.15)
    if chop:
        t=np.arange(n)/SR;g=np.stack([(np.sin(2*np.pi*15*t+a)>-.35)*1. for a in(0,2.2)],1);g=np.stack([np.convolve(g[:,c],np.ones(130)/130,'same') for c in(0,1)],1);b=b*(.22+.78*g)
    b=under(b,c,5.,0.,0.);_m[k]=c+b*10**(bed/20);return _m[k]
def person(i,who):
    if who[:2]=='wh':
        y=voices(i)[who]*1.5;return n_(y,.15)
    y=eq(voices(i)[{'boss':'boss2'}.get(who,who)],(3000,4.,.8),(300,-2.,.8));y=squash(y/np.abs(y).max(),-26,5.,.003,.06);return n_(y,.27 if who!='boss' else .31) # louder than the giant: one human being, close and dry
FL=1.6;BR=1.
def flesh(i,n,seed=0,t=0.,g=1.):
    """what every breakdown is made of besides the machine: throats. Roars, a pig, people in agony, torn and low"""
    L=(('raw4/v_boar.mp3',.5,2.9,.7),('raw4/l_scream2.mp3',.4,2.6,.8),('raw4/v_king.mp3',.1,3.,.8),('S2',.6,3.6,.8),('raw4/l_scream1.mp3',.3,3.,.72));o=np.zeros((n,2))
    for k in range(3):
        x=raw_(*L[(seed+k*2)%5]);a=int(((seed*.37+k*.21+t)%1.)*max(1,len(x)-n-10));z=x[a:a+n];z=np.pad(z,(0,n-len(z)));o+=st(z*(.12/(np.sqrt((z**2).mean())+1e-3)),(-.7,.7,0)[k],0)
    o=drive(o/(np.abs(o).max()+1e-9),3.);return n_(o,.15)*g
HOLE=.022
def relay_(i,j,whos):
    """the word goes from person to person: each of them gets one syllable, hard cuts, ear to ear"""
    a,b,S=WD[i][j];P=[];B=[];u=0.
    for k,x in enumerate(S):
        t=TS[i][x]-.012;e=TS[i][x+1]-.012 if k<len(S)-1 else TS[i][x]+.34;z=person(i,whos[k%len(whos)])[int(t*SR):int(e*SR)];z=n_(z,.20)*.8+pan(n_(z,.20),(-.9,.9,-.3)[k%3])*.45;P+=[np.zeros((int(.012*SR),2)),pieces(z,.003)];B.append(u+.012);u+=.012+len(z)/SR
    return np.concatenate(P),B
def cry(i,j,who,d=.2):
    """one of them gets through and is cut off in the middle"""
    a,b,S=WD[i][j];t=TS[i][S[0]]-.02;d=min(d*1.7,b-t,.58);return np.concatenate([np.zeros((int(HOLE*SR),2)),pieces(person(i,who)[int(t*SR):int((t+d)*SR)]),np.zeros((int(.01*SR),2))]),[HOLE]
def sl(y,a,b):return pieces(y[int(a*SR):int(b*SR)],.003)
def cr(z,h,q):
    p=np.abs(z).max()+1e-9;return np.stack([crush(z[:,c]/p,h,q) for c in(0,1)],1)*p
def pan(z,p):x=z.mean(1);return st(x,p,0)
def pt(z,r):return np.stack([pitch(z[:,c],r) for c in(0,1)],1)
# ---------- the events. Each gives (sound, [moments at which it jumps]) ----------
def stuck_(i,j,N=7,d=.085,sh_=.9,up=1.03,src=None,seed=1):
    """the beginning of the word, again and again, faster and faster, from ear to ear, each time more broken"""
    a,b,S=WD[i][j];t=TS[i][S[0]]-.015;Y=monster(i);P=[];B=[];u=0.;K=[person(i,s) for s in(src or [])]
    for k in range(N):
        s=K[(k//2)%len(K)] if K and k%2 else Y;z=s[int(t*SR):int((t+d)*SR)].copy();z=pt(z,up**k)[:int(d*SR)];z=n_(z,.19)
        if k%3==1:z=cr(z,10,4)
        if k%3==2:z=cr(z,24,3)
        z=pan(z,(-1)**k*.85)*.75+z*.5;z=z+flesh(i,len(z),k+i,k*.07)*.9*FL;P.append(pieces(z));B.append(u);u+=len(z)/SR;d=max(.018,d*sh_)
    return np.concatenate(P),B
def dive(i,j,d=.38,to=.22):
    """the last vowel of the word hangs, and its motor dies"""
    a,b,S=WD[i][j];e=(TS[i][S[-1]+1] if j<len(WD[i])-1 else TS[i][-1]-.25);z=monster(i)[int((e-.10)*SR):int((e-.01)*SR)];z=np.concatenate([pieces(z,.004)]*14);n=int(d*SR);v=np.linspace(1,0,n)**1.2*(1-to)+to;p=np.cumsum(v);o=np.stack([np.interp(p,np.arange(len(z)),z[:,c]) for c in(0,1)],1);o=cr(o,5,5)*.5+o*.7;t=np.arange(n)/SR;f=np.interp(t,[0,d],[1900,90]);s=np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*.05;o[:,0]+=s;o[:,1]-=s;o=n_(o,.17)+flesh(i,n,i+j)*np.linspace(1.9,.8,n)[:,None]*FL;return pieces(n_(o,.18),.002),[0]
_rw={}
def raw_(f,a,b,r=1.):
    k=(f,a,b,r)
    if k not in _rw:x=raw2(f) if f in('X1','X2','S1','S2','T1','T2') else load(f);x=x[int(a*SR):int(b*SR)];_rw[k]=pitch(x,r) if r!=1 else x
    return _rw[k]
def data(i,j,d=.26,seed=1):
    """a shriek of data: the word is in it, but as a modem would say it"""
    a,b,S=WD[i][j];r=np.random.default_rng(seed*31+i);n=int(d*SR);w=parts(i)['steel'].mean(1)[int(TS[i][S[0]]*SR):][:n];q=raw_('raw4/glx_modem.mp3',4.62,5.5,1.)[:n];q=np.pad(q,(0,n-len(q)));x=rms(w,.12)+rms(q,.12)*1.1;t=np.arange(n)/SR;f=np.repeat(r.choice([420,880,1320,1760,2640,3520],n//1100+1),1100)[:n];x=x*(1+np.sign(np.sin(2*np.pi*np.cumsum(f)/SR)))*.6;L,R=x.copy(),np.roll(x,int(.006*SR));g=np.repeat(r.random(n//900+1)>.25,900)[:n];y=np.stack([L*g,R*np.roll(g,1400)],1);y=cr(y,9,4)*.6+y*.5;y=n_(y,.10)+cr(flesh(i,n,seed+i+2*j),20,2)*g[:,None]*2.0*FL;return pieces(n_(y,.16)),list(np.arange(0,d,.06))
def metal(i,j,sp=1.7,lo=.8,back=0):
    """the machine says the word again at once: faster, dry, without any pity"""
    a,b,S=WD[i][j];a=TS[i][S[0]]-.02;b=min(b,TS[i][S[-1]]+.42);z=parts(i)['steel'].mean(1)[int(a*SR):int(b*SR)];z=rms(z,.12)+rms(ring(call(al('W4',i)[int(a*SR):int(b*SR)]),90.,.8),.12);z=band(z,lo,sp);z=z/np.abs(z).max();z=crush(z,6,5)
    if back:z=z[::-1]
    n=len(z);q=np.linspace(-1,1,n)*(1 if j%2 else -1);w=(q+1)*np.pi/4;y=np.stack([z*np.cos(w),z*np.sin(w)],1)*1.3;y=n_(y,.15)+flesh(i,n,i+2*j+1)*1.1*FL;return pieces(n_(y,.17)),[0]
def swarm(i,j,d=.3,up=1.07):
    """hundreds of them scream at once, and the scream hangs and climbs"""
    a,b,S=WD[i][j];c=choir3(i)*1.;s=raw_('S1',.9,1.6,1.);m=int(.05*SR);t=int((TS[i][S[-1]]+.06)*SR);P=[];k=0
    while len(P)*.05<d:z=c[t:t+m]+st(rms(s,.12)[k*200:k*200+m],0,11)*1.6;P.append(pieces(pt(z,up**k)[:m]));k+=1
    y=np.concatenate(P);y=ms(drive(y/np.abs(y).max(),3.),.8,1.5);return n_(y,.18),[round(.05*q,3) for q in range(0,k,2)]
def rev_(i,j,d=.24):
    """the word is sucked in backwards before it comes"""
    a,b,S=WD[i][j];t=int((TS[i][S[0]]+.02)*SR);z=monster(i)[t:t+int(d*SR)][::-1]*np.linspace(.05,1,int(d*SR))[:,None]**1.5;return pieces(n_(z,.14)),[]
def make(i,L,cfg):
    P=[];u=0.;at={};beat=[];cut=[];G=[];SO=[]
    for e in L:
        k=e[0];kw=e[-1] if isinstance(e[-1],dict) else {}
        if k=='gap':z=np.zeros((int(e[1]*SR),2));cut.append((u,u+e[1]))
        elif k in('w','p'):
            j=e[1];a,b,S=WD[i][j]
            if j==len(WD[i])-1 and kw.get('len'):b=min(b,TS[i][S[-1]]+kw['len'])
            z=sl(monster(i,cfg.get('bed',4.)-(3 if i==2 else 0)) if k=='w' else person(i,e[2]),a,b)*(.82 if k=='w' else 1.05)
            for fa,fb,who in kw.get('fl',()): # inside the word somebody is alone for a moment
                fa,fb=max(0,TS[i][fa]-a+fb[0]),min(b-a-.01,TS[i][fa]-a+fb[1]);q=person(i,who)[int((fa+a)*SR):int((fb+a)*SR)];z[int(fa*SR):int(fa*SR)+len(q)]=pieces(q)[:len(z)-int(fa*SR)];beat.append(round(u+fa,3))
            for fa,fb,who in kw.get('fl',()):SO.append((u+TS[i][fa]-a+fb[0],u+TS[i][fa]-a+fb[1]))
            if k=='w':h=int(.07*SR);z[:h]*=np.linspace(1.25,1,h)[:,None]
            for s in S:at.setdefault(s,u+TS[i][s]-a)
            if k=='w' and kw.get('hit',1):z=z.copy();q=sub(.5,1.1)[:len(z)]*.5;z[:len(q)]+=q[:,None]
        else:
            z,B=dict(stuck=stuck_,dive=dive,data=data,metal=metal,swarm=swarm,rev=rev_,cry=cry,relay=relay_)[k](i,*[x for x in e[1:] if not isinstance(x,dict)],**kw);beat+=[round(u+x,3) for x in B];z=z*10**(cfg.get('gl',1.)/20);G.append((u,u+len(z)/SR))
        if k in('p','cry','relay'):SO.append((u,u+len(z)/SR))
        if k=='relay':
            for q,x in zip(WD[i][e[1]][2],B):at.setdefault(q,u+x)
        P.append(z);u+=len(z)/SR
    y=np.concatenate(P);end=u;g=np.zeros(len(y))
    for a,b in G:g[int(a*SR):int(b*SR)]=1
    y=np.pad(y,((0,int(.62*SR)),(0,0)));g=np.pad(g,(0,len(y)-len(g)));w=wet(y*(.3+.7*g)[:,None],cfg['seed']+i,end,.55,1.0,(0,1,0),(),.1,2.5,2);wg=np.ones(len(y))
    for a,b in SO:wg[int(a*SR):int(b*SR)]=.15 # the hall is silent as well when a person is alone
    y=y+ms(w,.6,1.6)*(np.convolve(wg,np.ones(200)/200,'same')*10**(cfg.get('wet',3.)/20))[:,None]
    for a,b in cut:
        if b-a>.03:y[int(a*SR):int((b-.004)*SR)]*=.06
    # one creature: its breath and its growl never stop, only the people are alone and the gaps are empty
    n=len(y);bs=sum(st(rms(np.tile(raw_(f,a,b,r),8)[:n],.12),p,7) for f,a,b,r,p in (('raw4/v_boar.mp3',.5,2.9,.55,-.4),('raw4/v_king.mp3',.1,3.2,.6,.4),('S1',.4,4.8,.6,0)));bs=n_(drive(bs/np.abs(bs).max(),3.),.15);bg=np.ones(n)
    for a,b in SO+cut:bg[int(a*SR):int(b*SR)]=.0
    e0=int((end+.05)*SR);bg[e0:]=np.clip(1-np.arange(n-e0)/SR/.35,0,1);y=y+bs*(np.convolve(bg,np.ones(300)/300,'same')*BR)[:,None]
    o=[round(at[s],3) for s in range(len(TS[i])-1)];return out(y,-12.,2.,2.),dict(at=o,beat=sorted(beat),cut=[(round(a,3),round(b,3)) for a,b in cut],end=end)
F=lambda syl,who,a=-.02,b=.27:(syl,(a,b),who)
L4={
 # 15 CORRUPTED: a person says the first word, the system crashes, and what goes on speaking is not him any more
 15:dict(seed=11,line={1:[('p',0,'boss'),('dive',0,.24),('w',1,dict(fl=[F(3,'woman')])),('data',1,.2),('gap',.07),('stuck',2,8,.095,.86,1.04,('woman','boss')),('w',2,dict(len=.50)),('swarm',2,.25),('relay',2,('woman', 'grandma', 'boss')),('dive',2,.34)],
  2:[('p',0,'woman'),('data',0,.24),('gap',.07),('stuck',1,8,.10,.86,1.04,('woman','boss')),('w',1,dict(len=.5,fl=[F(3,'boss')])),('swarm',1,.2),('relay',1,('woman', 'boss', 'girl')),('dive',1,.36)],
  3:[('p',0,'women'),('dive',0,.24),('w',1,dict(fl=[F(4,'boss')])),('data',1,.2),('gap',.07),('stuck',2,7,.09,.87,1.04,('girl','boss')),('w',2,dict(len=.5)),('swarm',2,.4,1.06),('relay',2,('girl', 'boss', 'woman')),('dive',2,.3)]}),
 # 16 MACHINE ECHO: the demon says a word, the machine repeats it at once, and then one of the people does
 16:dict(seed=23,line={1:[('w',0),('metal',0,1.9),('cry',0,'woman',.28),('w',1,dict(fl=[F(4,'boss')])),('gap',.06),('stuck',2,5,.07,.85,1.03,('grandma',)),('w',2,dict(len=.45)),('metal',2,1.5,.7),('relay',2,('grandma', 'boss', 'woman')),('dive',2,.3)],
  2:[('w',0),('metal',0,1.8),('cry',0,'boss',.3),('gap',.06),('w',1,dict(len=.45,fl=[F(3,'woman')])),('metal',1,1.5,.7),('relay',1,('boss', 'grandma', 'woman')),('dive',1,.32)],
  3:[('w',0,dict(fl=[F(1,'woman')])),('metal',0,2.0),('w',1),('cry',1,'boss',.3),('gap',.06),('w',2,dict(len=.45,fl=[F(6,'girl')])),('metal',2,1.6,.7),('relay',2,('woman', 'girl', 'boss')),('stuck',2,6,.07,.85,.94),('dive',2,.26)]}),
 # 17 OVERLOAD: a whisper at the ear, a shriek, and then the scream
 17:dict(seed=37,bed=5.,line={1:[('p',0,'whL'),('data',0,.16),('p',1,'whR'),('swarm',1,.35,1.08),('relay',1,('woman', 'boss', 'grandma')),('gap',.10),('w',2,dict(len=.55,fl=[F(6,'woman')])),('stuck',2,9,.10,.84,.95,('boss',)),('cry',2,'woman',.35),('dive',2,.34)],
  2:[('p',0,'whR'),('data',0,.18),('swarm',0,.25,1.09),('cry',0,'woman',.4),('gap',.10),('w',1,dict(len=.55,fl=[F(3,'woman')])),('stuck',1,9,.10,.84,.95,('boss',)),('relay',1,('girl', 'boss', 'woman')),('dive',1,.34)],
  3:[('p',0,'whL'),('data',0,.16),('p',1,'whR'),('swarm',1,.3,1.08),('cry',1,'boss',.35),('gap',.09),('w',2,dict(len=.6,fl=[F(6,'boss')])),('swarm',2,.35,1.05),('stuck',2,7,.08,.84,.95,('woman',)),('cry',2,'girl',.35),('dive',2,.3)]}),
 # 18 SYSTEM FAILURE: everything, all the time
 18:dict(seed=53,bed=5.,gl=1.5,wet=5.,line={1:[('stuck',0,5,.07,.85,1.03,('boss',)),('w',0),('data',0,.16),('cry',0,'woman',.3),('w',1,dict(fl=[F(3,'grandma')])),('gap',.07),('stuck',2,9,.10,.85,1.04,('grandma','boss')),('w',2,dict(len=.5,fl=[F(6,'woman')])),('relay',2,('woman', 'old', 'girl')),('metal',2,1.8,.7),('dive',2,.4)],
  2:[('stuck',0,6,.08,.85,1.03,('boss',)),('w',0),('data',0,.16),('cry',0,'woman',.3),('swarm',0,.15),('gap',.07),('stuck',1,9,.10,.85,1.04,('woman','boss')),('w',1,dict(len=.5,fl=[F(3,'grandma')])),('relay',1,('boss', 'woman', 'grandma')),('metal',1,1.8,.7),('dive',1,.4)],
  3:[('stuck',0,5,.07,.85,1.03,('woman',)),('w',0,dict(fl=[F(1,'boss')])),('data',0,.14),('w',1),('cry',1,'girl',.28),('swarm',1,.15),('gap',.07),('stuck',2,7,.09,.85,1.04,('girl','boss')),('w',2,dict(len=.5,fl=[F(6,'woman')])),('swarm',2,.35,1.06),('relay',2,('grandma', 'boss', 'girl')),('dive',2,.35)]})}
L4.update({
 # 19 TRAPPED: one person tries to say the line, and every word is taken out of the mouth
 19:dict(seed=67,line={1:[('cry',0,'woman',.34),('w',0,dict(hit=1)),('data',0,.12),('cry',1,'woman',.34),('w',1),('dive',1,.16),('cry',2,'woman',.3),('stuck',2,7,.085,.85,1.03,('woman',)),('w',2,dict(len=.5)),('swarm',2,.2),('cry',2,'woman',.35),('dive',2,.26)],
  2:[('cry',0,'boss',.4),('w',0),('data',0,.14),('cry',1,'boss',.34),('stuck',1,8,.09,.85,1.03,('boss',)),('w',1,dict(len=.5)),('swarm',1,.2),('cry',1,'boss',.35),('dive',1,.3)],
  3:[('cry',0,'girl',.34),('w',0),('data',0,.12),('cry',1,'girl',.3),('w',1),('cry',2,'girl',.34),('stuck',2,7,.085,.85,1.03,('girl',)),('w',2,dict(len=.5)),('swarm',2,.25),('cry',2,'girl',.35),('dive',2,.26)]}),
 # 20 BROKEN RADIO: from station to station, and on every one of them somebody else says the next syllable. Then all of them at once
 20:dict(seed=79,line={1:[('data',0,.10),('relay',0,('woman','old')),('data',0,.09),('relay',1,('boss','girl','grandma')),('data',1,.12),('gap',.06),('w',2,dict(len=.5)),('stuck',2,8,.09,.86,.96,('woman','grandma')),('relay',2,('girl','boss','woman')),('metal',2,1.9,.8),('dive',2,.28)],
  2:[('data',0,.10),('relay',0,('grandma','boss')),('data',0,.16),('swarm',0,.15),('gap',.06),('w',1,dict(len=.5)),('stuck',1,8,.09,.86,.96,('woman','boss')),('relay',1,('woman','girl','boss')),('metal',1,1.9,.8),('dive',1,.3)],
  3:[('data',0,.10),('relay',0,('girl','boss','woman')),('data',0,.09),('relay',1,('grandma','old')),('data',1,.12),('gap',.06),('w',2,dict(len=.5)),('stuck',2,7,.09,.86,.96,('girl','woman')),('relay',2,('boss','woman','grandma')),('dive',2,.28)]})})
if __name__=='__main__':
    from scipy.io import wavfile
    q=f'{C2}/opts.json';J=json.load(open(q))
    for o in [int(a) for a in sys.argv[1:]] or L4:
        for i in(1,2,3):y,d=make(i,L4[o]['line'][i],L4[o]);wavfile.write(f'{C2}/o{o}_{i}.wav',SR,(np.clip(y,-1,1)*32767).astype('i2'));J[f'{o}_{i}']=d;print(o,i,round(len(y)/SR,2),'end',round(d['end'],2),d['at'],flush=True)
    json.dump(J,open(q,'w'),default=float)

# lastmix.py name song_second_before out.mp4 : the sound of a film made by lastfilm.py, put together the way the game does it (audio.js), and the finished video
import sys,json,subprocess,os,numpy as np
name,pre,out=sys.argv[1],float(sys.argv[2]),sys.argv[3];D=f'/home/claude/mov/{name}/';G='/home/claude/g/app/';SR=44100;J=json.load(open(D+'log.json'));fps=J['fps'];L=J['log']
import glob
N=len(glob.glob(D+'*.jpg'));T=N/fps;n=int(T*SR)+SR
def dec(data=None,f=None,ch=1):
    r=subprocess.run(['ffmpeg','-v','error','-i',f or '-','-f','f32le','-ac',str(ch),'-ar',str(SR),'-'],input=data,capture_output=True);x=np.frombuffer(r.stdout,'<f4');return x.reshape(-1,ch) if ch>1 else x
I=json.load(open(G+'data/sfx.json'));B=open(G+'audio/sfx.mp3','rb').read();C={};rng=np.random.default_rng(5);last={}
def take(nm):
    if nm not in I:return None
    k=int(rng.integers(len(I[nm])));
    if len(I[nm])>1 and last.get(nm)==k:k=(k+1)%len(I[nm])
    last[nm]=k
    if (nm,k) not in C:
        s,l=I[nm][k];x=dec(B[s:s+l],ch=2 if nm in('last_film','last_land','last_fall') else 1);y=x if x.ndim==1 else x[:,0];m=np.abs(y).max()*.02;o=int(np.argmax(np.abs(y)>=m));C[(nm,k)]=x[max(0,o-60):]
    return C[(nm,k)]
def rate(x,r):
    if abs(r-1)<.002:return x
    i=np.arange(0,len(x)-1,r);a=i.astype(int);f=(i-a) if x.ndim==1 else (i-a)[:,None];return x[a]+(x[np.minimum(a+1,len(x)-1)]-x[a])*f
WET=dict(slash=.05,hit=.07,smash=.1,thud=.07,claw=.07,bite=.09,boom=0,beast=.16,growl=.14)
TONE=set('right won win lose relic chest spell gong toll heal rest boss'.split())
S=np.zeros((n,2),'f4');W=np.zeros(n,'f4');V=np.zeros(n,'f4');duck=np.ones(n,'f4')
music=json.load(open(G+'data/songs.json')) if os.path.exists(G+'data/songs.json') else {}
f=[p for p in glob.glob(G+'music/machine*')][0];M=dec(f=f,ch=2)
# the song: where it stands at every moment
pos=np.full(n,-1.);t0=0.;p0=pre;play=True;ev=sorted([e for e in L if e[1] in('jump','brk','halt','music')],key=lambda e:e[0]);seg=[(0.,pre)];stops=[];drops=[];skips=[]
for e in ev:
    t=e[0]/1000
    if e[1]=='jump':seg.append((t,e[3]))
    if e[1]=='brk':
        o=e[2];t+=e[3]
        if o['k']=='stop':stops.append((t,o['dur'],o.get('rest',0)))
        if o['k']=='drop':drops.append((t,o['dur']))
        if o['k']=='skip':skips.append((t,o['len'],o.get('n',3)))
x=np.arange(n)/SR;idx=np.zeros(n)
for i,(a,s) in enumerate(seg):
    b=seg[i+1][0] if i+1<len(seg) else 1e9;m=(x>=a)&(x<b);idx[m]=s+(x[m]-a)
gain=np.ones(n)
for t,d,rest in stops: # the motor dies
    nx=min([a for a,_ in seg if a>t]+[1e9]);m=(x>=t)&(x<min(nx,t+d));u=(x[m]-t)/d;k=np.searchsorted(x,t);idx[m]=idx[k]+d*(u-u*u/2);gain[m]*=1-u**3;m=(x>=t+d)&(x<min(nx,t+d+rest));gain[m]=0
for t,d in drops:gain[(x>=t)&(x<t+d)]=0
for t,l,c in skips:
    m=(x>=t)&(x<t+l*c);k=np.searchsorted(x,t);idx[m]=idx[k]+((x[m]-t)%l)
ii=np.clip(idx*SR,0,len(M)-2);a=ii.astype(int);mus=(M[a]+(M[a+1]-M[a])*(ii-a)[:,None])*gain[:,None]
for e in L:
    t=e[0]/1000
    if e[1]=='fx':
        nm,o=e[2],e[3];y=take(nm)
        if y is None:print('no sound',nm);continue
        r=(o.get('r') or 1)*(1 if nm in TONE else 1+(rng.random()-.5)*(.08 if o.get('j') is None else o['j']));y=rate(y,r)*(1 if o.get('v') is None else o['v']);k=int((t+(o.get('d') or 0)/1000)*SR);y=y[:max(0,n-k)];
        if y.ndim==2:S[k:k+len(y)]+=y;continue
        p=max(-1,min(1,o.get('p') or 0));an=(p+1)*np.pi/4;S[k:k+len(y),0]+=y*np.cos(an)*(1.414 if p else 1)*(1 if p else .7071*1.414);S[k:k+len(y),1]+=y*np.sin(an)*(1.414 if p else 1)*(1 if p else .7071*1.414);w=WET.get(nm,0);W[k:k+len(y)]+=y*w
    if e[1]=='say':
        y=dec(f=f'/home/claude/g/build/say/{e[2]}.mp3');k=int((t+.03)*SR);y=y[:n-k];V[k:k+len(y)]+=y;duck[k:k+len(y)]=.3
q=int(.12*SR);duck=np.convolve(np.pad(duck,(q,q),mode='edge'),np.ones(q)/q,'same')[q:-q]
ir=rng.standard_normal(int(SR*1.1))*(1-np.linspace(0,1,int(SR*1.1)))**3.2;ir=np.convolve(ir,np.ones(6)/6,'same');ir/=np.sqrt((ir**2).sum());wet=np.fft.irfft(np.fft.rfft(W,2*n)*np.fft.rfft(ir,2*n))[:n]*.34
lift=np.ones(n);cur=1.;so=[(e[0]/1000,e[2],e[3]) for e in L if e[1]=='soft'];tt=0.
for i,(t,v,s) in enumerate(so):
    a=int(t*SR);b=int(so[i+1][0]*SR) if i+1<len(so) else n;z=np.arange(b-a)/SR;lift[a:b]=v+(cur-v)*np.exp(-z/s);cur=lift[b-1]
def comp(x,thr,ratio,att,rel,makeup=1.):
    b=32;e=np.abs(x).max(1);m=len(e)//b;p=e[:m*b].reshape(m,b).max(1);g=np.zeros(m);s=0.;ca,cr=np.exp(-b/SR/att),np.exp(-b/SR/rel)
    for i in range(m):
        d=20*np.log10(p[i]+1e-6)-thr;t=max(0,d)*(1-1/ratio);s=(ca if t>s else cr)*s+(1-(ca if t>s else cr))*t;g[i]=s
    G=np.interp(np.arange(len(x)),np.arange(m)*b+b/2,g);return x*(10**(-G/20))[:,None]*makeup
fxb=comp((S+wet[:,None])*.75,-14,3.2,.004,.16,1.2);mb=mus*.35*duck[:,None]*lift[:,None];vb=np.repeat(V[:,None],2,1)*1.25
mix=comp(fxb+mb+vb,-3.,12,.002,.12);print('levels dB: music %.1f sounds %.1f voice %.1f'%tuple(20*np.log10(np.sqrt((z[np.abs(z).max(1)>.01]**2).mean())+1e-6) for z in(mb,fxb,vb)))
mix=mix[:int(T*SR)];mix*=.92/max(.92,np.abs(mix).max());np.save('/tmp/mix_parts.npy',np.stack([mb[:,0],fxb[:,0],vb[:,0]])[:, :int(T*SR)].astype('f4'))
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','/tmp/mix.wav'],input=mix.astype('<f4').tobytes(),check=True)
subprocess.run(['ffmpeg','-v','error','-y','-framerate',str(fps),'-i',D+'%05d.jpg','-i','/tmp/mix.wav','-c:v','libx264','-preset','medium','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',out],check=True);print(out,round(T,1),'s',os.path.getsize(out)//1024,'KB')

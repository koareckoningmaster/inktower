# mixlib.py: small sound workshop. Everything is mono float at 44.1 kHz until the end.
import subprocess,numpy as np,glob,os,re
from scipy import signal as sg
SR=44100;D='/home/claude/g/sfx/';rng=np.random.default_rng(7)
_c={}
def load(p):
    if p not in _c:_c[p]=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',D+p,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,'float32').astype('float64').copy()
    return _c[p].copy()
def env(x,ms=5):
    k=int(SR*ms/1000);n=len(x)//k;return np.sqrt((x[:n*k].reshape(-1,k)**2).mean(1)+1e-12)
def segs(name,thr=.12,gap=140,mn=30,pre=6,tail=60):
    """takes of a recording, found by loudness"""
    x=load('raw2/'+name+'.mp3');e=env(x);e=np.convolve(e,np.ones(3)/3,'same');on=e>e.max()*thr;L=[];s=last=None;g=gap/5
    for i,v in enumerate(on):
        if v:
            if s is None:s=i
            last=i
        elif s is not None and i-last>g:L.append((s,last));s=None
    if s is not None:L.append((s,last))
    return [(max(0,a*5-pre)/1000,(b*5+tail)/1000) for a,b in L if (b-a)*5>=mn]
def cut(name,a,b,d='raw2'):x=load(f'{d}/{name}.mp3');return x[int(a*SR):int(b*SR)]
def old(n,i=0):return load(f'cut/{n}_{i}.mp3')
def nold(n):return len(glob.glob(D+f'cut/{n}_*.mp3'))
def fade(x,i=.002,o=.05,c=1.5):
    x=x.copy();a=min(len(x),int(i*SR));b=min(len(x),int(o*SR))
    if a:x[:a]*=np.linspace(0,1,a)
    if b:x[-b:]*=np.linspace(1,0,b)**c
    return x
def norm(x,p=.9):return x*(p/max(1e-9,np.abs(x).max()))
def pitch(x,r):
    """faster and higher (r>1) or slower and lower, like a tape"""
    n=int(len(x)/r);return np.interp(np.arange(n)*r,np.arange(len(x)),x) if r<=1 else sg.resample_poly(x,1000,int(1000*r))
def filt(x,lo=None,hi=None,o=2):
    if lo:x=sg.sosfilt(sg.butter(o,lo/(SR/2),'high',output='sos'),x)
    if hi:x=sg.sosfilt(sg.butter(o,min(.98,hi/(SR/2)),'low',output='sos'),x)
    return x
def shape(x,pts):
    """volume line: [(seconds, level), ...]"""
    t=np.arange(len(x))/SR;return x*np.interp(t,[p[0] for p in pts],[p[1] for p in pts])
def mix(*L):
    """[(sound, gain dB, start ms)...]"""
    n=max(len(x)+int(s*SR/1000) for x,g,s in L);o=np.zeros(n)
    for x,g,s in L:k=int(s*SR/1000);o[k:k+len(x)]+=x*10**(g/20)
    return o
def sat(x,d=1.4):return np.tanh(x*d)/np.tanh(d)
_ir={}
def room(x,wet=.18,t=.7,dark=4200,pre=12):
    """a small dark wooden hall"""
    k=(t,dark)
    if k not in _ir:
        n=int(t*SR);h=np.random.default_rng(3).standard_normal(n)*np.exp(-np.arange(n)/SR*6.9/t);h=filt(h,140,dark);h[:int(.004*SR)]*=0
        for ms,g in ((7,.8),(13,.6),(19,.5),(29,.35),(41,.25)):h[int(ms*SR/1000)]+=g*6
        _ir[k]=h/np.sqrt((h**2).sum())
    w=sg.fftconvolve(np.concatenate([np.zeros(int(pre*SR/1000)),x]),_ir[k]);o=np.zeros(len(w));o[:len(x)]=x;return o+w*wet
def trim(x,db=-52,o=.05):
    e=env(x);th=e.max()*10**(db/20);i=np.where(e>th)[0];k=int(SR*.005);a,b=i[0]*k,min(len(x),(i[-1]+2)*k);return fade(x[a:b],.0008,min(o,(b-a)/SR*.5))
_kw=None
def loud(x):
    """loudness about the way an ear hears it: gated, with less weight on the bass"""
    y=filt(x,50);b,a=sg.butter(1,1500/(SR/2),'high');y=y+.58*sg.lfilter(b,a,y);k=int(.1*SR);y=np.concatenate([y,np.zeros(k)]);n=len(y)//(k//4)-3;e=np.array([ (y[i*k//4:i*k//4+k]**2).mean() for i in range(max(1,n))]);e=e[e>e.max()*.06];return 10*np.log10(e.mean()+1e-12)
def to(x,L,pk=.92):
    g=10**((L-loud(x))/20);x=x*g;m=np.abs(x).max()
    if m>pk:x=sat(x/m*1.0,1+min(1.2,(m/pk-1)*.8))*pk
    return x

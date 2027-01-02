# fullmix.py name out.mp4 [kbit/s] [music slider, .5 = as the game starts]: the sound of a film made by fullfilm.py, put together from its log the way the game does it (audio.js):
# song -> soft -> question filter -> ducking -> the game's own glitch worklet; effects with room, compressor; voices; limiter
import sys,json,subprocess,os,glob,numpy as np
from scipy.signal import butter,sosfilt
name,out=sys.argv[1:3];kb=int(sys.argv[3]) if len(sys.argv)>3 else 3800;MUS=float(sys.argv[4]) if len(sys.argv)>4 else .5;D=f'/home/claude/mov/{name}/';G='/home/claude/g/app/';SR=44100;J=json.load(open(D+'log.json'));fps=J['fps'];T00=J['t0']/1000;L=[[e[0]/1000-T00]+e[1:] for e in J['log']]
N=len(glob.glob(D+'*.jpg'));T=N/fps;n=int(T*SR)+SR;x=np.arange(n)/SR;rng=np.random.default_rng(5)
def dec(data=None,f=None,ch=1):
    r=subprocess.run(['ffmpeg','-v','error','-i',f or '-','-f','f32le','-ac',str(ch),'-ar',str(SR),'-'],input=data,capture_output=True);y=np.frombuffer(r.stdout,'<f4');return y.reshape(-1,ch) if ch>1 else y
tab=[e[2] for e in L if e[1]=='tables'][0];WET,TONE,AL=tab['WET'],set(tab['TONE']),tab['AL']
I=json.load(open(G+'data/sfx.json'));B=open(G+'audio/sfx.mp3','rb').read();C={};last={};STEREO={n for n in I if n.startswith(('last_film','last_land','last_fall','last_say','last_vow','last_wide'))}
AUD=json.load(open(G+'data/aud.json'));IX={k:(p,s,l) for p in AUD for k,s,l in AUD[p]};PK={}
def take(nm):
    k=int(rng.integers(len(I[nm])))
    if len(I[nm])>1 and last.get(nm)==k:k=(k+1)%len(I[nm])
    last[nm]=k
    if (nm,k) not in C:
        s,l=I[nm][k];y=dec(B[s:s+l],ch=2 if nm in STEREO else 1);m=y if y.ndim==1 else y[:,0];o=int(np.argmax(np.abs(m)>=np.abs(m).max()*.02));C[(nm,k)]=y if nm.startswith(('last_say','last_vow')) else y[max(0,o-66):]
    return C[(nm,k)]
def rate(y,r):
    if abs(r-1)<.002:return y
    i=np.arange(0,len(y)-1,r);a=i.astype(int);f=(i-a) if y.ndim==1 else (i-a)[:,None];return y[a]+(y[np.minimum(a+1,len(y)-1)]-y[a])*f
def glide(ev,v0,tc):
    # setTargetAtTime: from every event on towards its value
    o=np.empty(n);cur=v0;t=0;k=0
    for i,(a,v,s) in enumerate(ev+[(1e9,0,1)]):
        b=min(n,max(k,int(a*SR)));z=np.arange(b-k)/SR;o[k:b]=(t+(cur-t)*np.exp(-z/tc)) if i else cur
        if b>k:cur=o[b-1]
        k=b;t,tc=v,s
        if k>=n:break
    return o
cuts={e[2]:e[0] for e in L if e[1]=='cut'}
# ---- the song
M=dec(f=glob.glob(G+'music/machine.mp3')[0],ch=2);seg=[(e[0],e[3]) for e in L if e[1]=='jump'];stop=[e[0] for e in L if e[1]=='note' and e[2]=='over'];idx=np.full(n,-1.);fade=np.ones(n)
for i,(a,s) in enumerate(seg):
    b=seg[i+1][0] if i+1<len(seg) else 1e9;m=(x>=a)&(x<b);idx[m]=s+(x[m]-a);f=(x>=a)&(x<a+.07) if i else np.zeros(n,bool);fade[f]=(x[f]-a)/.07
on=idx>=0;ii=np.clip(idx*SR,0,len(M)-2);a=ii.astype(int);mus=(M[a]+(M[a+1]-M[a])*(ii-a)[:,None])*(on*fade)[:,None]
mus*=glide([(e[0],e[2],e[3]) for e in L if e[1]=='soft'],1.,.9)[:,None]
far=glide([(e[0],float(e[2]),.25 if e[2] else .6) for e in L if e[1]=='far'],0.,.25)[:,None];low=sosfilt(butter(2,3200,'low',fs=SR,output='sos'),mus,axis=0);mus=mus*(1-far)+low*far
mus*=glide([(e[0],(.17 if e[2]>1 else .3) if e[2] else 1.,.05 if e[2] else .35) for e in L if e[1]=='duck'],1.,.3)[:,None]
mus=(mus*MUS*.7).astype('<f4');mus.tofile('/tmp/wl_in.f32');q=[]
for e in L:
    if e[1]=='brk':q.append([max(0,e[0]),{**e[2],'at':e[0]+(e[3] or 0)}])
    if e[1]=='gx':q.append([max(0,e[0]),e[2]])
q.sort(key=lambda o:o[0]);json.dump(q,open('/tmp/wl_ord.json','w'));subprocess.run(['node','/home/claude/g/t/worklet.mjs','/tmp/wl_in.f32','/tmp/wl_ord.json','/tmp/wl_out.f32'],check=True);mb=np.fromfile('/tmp/wl_out.f32','<f4').reshape(-1,2)[:n]
# ---- sounds and voices
S=np.zeros((n,2),'f4');W=np.zeros(n,'f4');V=np.zeros(n,'f4');V2=np.zeros((n,2),'f4');pile={};miss=set();VOPT=os.environ.get('VOPT') # another voice for the three lines of the last form: VOPT=/tmp/am2/o1_ (and then 1.wav, 2.wav, 3.wav)
for i,e in enumerate(J['log']):
    t=e[0]/1000-T00
    if e[1] not in('fx','voice') or t>=T:continue
    end=cuts.get(i)
    if VOPT and (e[1]=='fx' and str(e[2]).startswith('last_say') or e[1]=='voice' and e[2] in('st_125','st_126','st_127')):
        if e[1]=='voice':y=dec(f=f'{VOPT}{int(e[2][3:])-124}.wav',ch=2)*float(os.environ.get('VG','.85'));k=int(t*SR);y=y[:max(0,n-k)];V2[k:k+len(y)]+=y
        continue
    if e[1]=='fx':
        nm,o=e[2],e[3];nm=nm if nm in I else AL.get(nm)
        if not nm or nm not in I:miss.add(e[2]);continue
        t+=(o.get('d') or 0)/1000;v=1 if o.get('v') is None else o['v'];p=pile.get(nm)
        if p and abs(t-p[0])<.045:p[1]+=1;v*=.6**p[1]
        else:pile[nm]=[t,0]
        y=rate(take(nm),(o.get('r') or 1)*(1 if nm in TONE else 1+(rng.random()-.5)*(.08 if o.get('j') is None else o['j'])))*v
    else:
        pk,s,l=IX[e[2]];PK.setdefault(pk,open(f'{G}audio/{pk}.mp3','rb').read());y=dec(PK[pk][s:s+l]);r=e[3] or 1
        if abs(r-1)>.004:y=rate(y,r)
    k=max(0,int(t*SR));y=y[:max(0,n-k)]
    if not len(y):continue
    if end is not None:
        m=max(0,int((end-t)*SR));y=y[:m+220].copy();z=np.linspace(1,0,min(220,len(y)));y[len(y)-len(z):]*=z if y.ndim==1 else z[:,None]
    if k>=n:continue # begins after the end of the film
    if not len(y):continue
    if e[1]=='voice':V[k:k+len(y)]+=y;continue
    if y.ndim==2:S[k:k+len(y)]+=y;continue
    p=max(-1,min(1,o.get('p') or 0));an=(p+1)*np.pi/4;gl,gr=(np.cos(an),np.sin(an)) if p else (1,1);S[k:k+len(y),0]+=y*gl;S[k:k+len(y),1]+=y*gr;w=o.get('w') or WET.get(nm,0)
    if w:W[k:k+len(y)]+=y*w
m=int(SR*1.1);wet=np.zeros((n,2),'f4')
for c in(0,1):
    d=np.empty(m);lp=0.;r=rng.random(m)*2-1
    for i in range(m):t=i/m;lp+=(r[i]-lp)*(.55-.45*t);d[i]=lp*(1-t)**3.2
    d*=.00125/np.sqrt((d**2).mean());wet[:,c]=np.fft.irfft(np.fft.rfft(W,2*n)*np.fft.rfft(d,2*n))[:n]*.34
def comp(y,thr,ratio,att,rel,mk=1.):
    b=32;m=len(y)//b;p=np.abs(y).max(1)[:m*b].reshape(m,b).max(1);g=np.zeros(m);s=0.;ca,cr=np.exp(-b/SR/att),np.exp(-b/SR/rel)
    for i in range(m):
        t=max(0,20*np.log10(p[i]+1e-6)-thr)*(1-1/ratio);c=ca if t>s else cr;s=c*s+(1-c)*t;g[i]=s
    return y*(10**(-np.interp(np.arange(len(y)),np.arange(m)*b+b/2,g)/20))[:,None]*mk
fxb=comp((S+wet)*.75,-14,3.2,.004,.16,1.2);vb=np.repeat(V[:,None],2,1)*1.25+V2;db=lambda z:20*np.log10(np.sqrt((z[np.abs(z).max(1)>.01]**2).mean())+1e-6)
mix=comp(fxb+mb+vb,-3.,12,.002,.12)[:int(T*SR)];k=int(SR*.9);mix[-k:]*=np.linspace(1,0,k)[:,None]**1.5
mix*=10**(4.2/20);mix=comp(mix,-2.2,14,.0015,.10);print('levels dB: music %.1f sounds %.1f voice %.1f'%(db(mb),db(fxb),db(vb)),'missing',miss);mix*=.94/max(.94,np.abs(mix).max());np.save('/tmp/mix_parts.npy',np.stack([mb[:,0],fxb[:,0],vb[:,0]]).astype('f4'))
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','/tmp/mix.wav'],input=mix.astype('<f4').tobytes(),check=True)
print(subprocess.run(['ffmpeg','-hide_banner','-i','/tmp/mix.wav','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr.split('Summary:')[1].replace('\n',' ')[:330])
V=['-framerate',str(fps),'-i',D+'%05d.jpg'];E=['-vf',f'fade=t=out:st={T-.6:.2f}:d=0.6','-c:v','libx264','-preset','veryfast','-b:v',f'{kb}k','-maxrate',f'{int(kb*2.2)}k','-bufsize',f'{kb*3}k','-pix_fmt','yuv420p','-g','120','-passlogfile','/tmp/x264p']
subprocess.run(['ffmpeg','-v','error','-y',*V,*E,'-pass','1','-an','-f','null','/dev/null'],check=True)
subprocess.run(['ffmpeg','-v','error','-y',*V,'-i','/tmp/mix.wav',*E,'-pass','2','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',out],check=True);print(out,round(T,1),'s',os.path.getsize(out)//1024,'KB')

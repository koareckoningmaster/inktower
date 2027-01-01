# voice.py list.json outdir shard shards [seconds]: Korean voice lines with Supertonic 3 (Supertone, OpenRAIL-M), the way the Hanja app does it:
# every line is brought to one calm pace whoever says it, yes/no questions are repeated until the voice rises at the end, and all lines are equally loud.
# The files it writes are final: pack.py only joins them.
import sys,json,os,re,subprocess,time,numpy as np
L=json.load(open(sys.argv[1]));out=sys.argv[2];a,n=int(sys.argv[3]),int(sys.argv[4]);T1=time.time()+(float(sys.argv[5]) if len(sys.argv)>5 else 1e9);os.makedirs(out,exist_ok=True)
from supertonic import TTS
tts=TTS(model='supertonic-3',intra_op_num_threads=int(os.environ.get('THREADS','1')));m=tts.model;sr=tts.sample_rate;ST={}
WH=re.compile(r'(뭐|무엇|무슨|어디|언제|누가|누구|왜|얼마|몇|어떤|어느|어떻게|어때|어땠|어떠|무얼|뭘|뭔)')
SLOW=.98 # a touch calmer than the Hanja app
def syl(t):return max(1,len(re.findall('[가-힣]',t)))
def goal(q):
    k=syl(q['t']);g=(3.9 if k<=2 else 4.5 if k<=4 else 5.2 if k<=9 else 5.5)*SLOW;return g*(.93 if q.get('st') and q.get('p') else 1)
def ends(x):
    e=np.abs(x);i=np.where(e>max(.012,e.max()*.03))[0];return (i[0],i[-1]) if len(i) else (0,len(x)-1)
def spoken(x,t):
    a_,b_=ends(x);stops=len(re.findall(r'[.?!,]\s',t));return max(.05,(b_-a_)/sr-.28*stops) # the rests between sentences do not count as speaking
def f0(x):
    k,h=int(.045*sr),int(.01*sr);o=[]
    for i in range(0,len(x)-k,h):
        s=x[i:i+k];e=float(np.sqrt((s**2).mean()))
        if e<.018:o.append(0);continue
        s=(s-s.mean())*np.hanning(k);f=np.fft.rfft(s,2*k);r=np.fft.irfft(f*np.conj(f))[:k];lo,hi=int(sr/420),int(sr/70);j=lo+int(np.argmax(r[lo:hi]));o.append(sr/j if r[j]>.45*r[0] else 0)
    return np.array(o)
def rise(x):
    t=f0(x[-int(.9*sr):]);v=t[t>0]
    if len(v)<12:return 1.
    return float(np.median(v[-5:])/(np.median(v[-24:-9]) if len(v)>=24 else np.median(v[:-6])))
def save(q,x,f,fast=1.):
    """fast: how much quicker than the goal it still is. The model cannot speak slower than this, so the rest is stretched, the pitch stays"""
    i,j=ends(x);x=x[max(0,i-int(.05*sr)):min(len(x),j+int(.13*sr))].copy();pk=float(np.abs(x).max()) or 1;rms=float(np.sqrt((x[np.abs(x)>.01]**2).mean())) or 1;x*=min(.125/rms,.93/pk);k=int(.006*sr);x[:k]*=np.linspace(0,1,k);x[-k:]*=np.linspace(1,0,k)
    fx=[];sl=1/min(1.32,fast) if fast>1.04 else 1.;p=q.get('p') or 1
    if p!=1:fx.append(f"asetrate={int(sr*p)},aresample={sr}")
    if abs(sl/p-1)>.001:fx.append(f"atempo={sl/p:.4f}")
    if q.get('w')=='tel':fx.append('highpass=f=330,highpass=f=330,lowpass=f=3100,lowpass=f=3600,acompressor=threshold=0.09:ratio=4:attack=4:release=60:makeup=2.4,alimiter=limit=0.9')
    if q.get('w')=='toy':fx.append('highpass=f=190,lowpass=f=5200,vibrato=f=4.6:d=0.045,equalizer=f=1500:t=q:w=1.1:g=3,alimiter=limit=0.92')
    if q.get('r'):fx.append(f"apad=pad_dur=0.5,aecho=0.9:0.9:47|83|131:{q['r']*.8:.2f}|{q['r']*.6:.2f}|{q['r']*.4:.2f}")
    r=subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(sr),'-ac','1','-i','-',*(['-af',','.join(fx)] if fx else []),'-ar','24000','-ac','1','-c:a','libmp3lame','-b:a','40k','-map_metadata','-1','-write_xing','0','-id3v2_version','0','-f','mp3',f+'.tmp'],input=x.astype('<f4').tobytes())
    if r.returncode==0:os.replace(f+'.tmp',f)
t0=time.time();done=0;R=[];Q=L[a::n]
for q in Q:
    f=f"{out}/{q['k']}.mp3"
    if os.path.exists(f):continue
    if time.time()>T1:break
    v=q['v'];st=ST.setdefault(v,tts.get_voice_style(v));t=q['t'];k=syl(t);g=goal(q);w=k/g
    ids,mask=m.text_processor([t],'ko');d,*_=m.dp_ort.run(None,{'text_ids':ids,'style_dp':st.dp,'text_mask':mask});d=float(d[0]);stops=len(re.findall(r'[.?!,]\s',t));s=min(1.02,max(.70,(d-1.0-.3*stops)/max(.2,w)));best=None;yn=t.rstrip().endswith('?') and not WH.search(t)
    for z in range(5 if yn else 3):
        x,_=m([t],st,8,s,'ko');x=np.asarray(x).reshape(-1).astype('float32');got=k/spoken(x,t);r=rise(x) if yn else 2.;off=abs(np.log(got/g));cost=off+max(0,1.10-r)*4
        if best is None or cost<best[0]:best=(cost,x,got,s)
        if off<=.13 and r>=1.08:break
        if off>.13:
            s2=min(1.02,max(.70,s*(g/got)**.8))
            if abs(s2-s)<.012 and not yn:break
            s=s2
    save(q,best[1],f,best[2]/g);R.append(best[2]/g/min(1.32,max(1,best[2]/g)) if best[2]/g>1.04 else best[2]/g);done+=1
    if done%50==0:print(a,done,'of',len(Q),round(time.time()-t0),'s pace',round(float(np.median(R)),2),round(float(np.percentile(R,5)),2),round(float(np.percentile(R,95)),2),flush=True)
print(a,'finished' if all(os.path.exists(f"{out}/{q['k']}.mp3") for q in Q) else 'time up',done,'made',round(time.time()-t0),'s',flush=True)

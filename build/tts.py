# makes voice clips: python3 tts.py list.json outdir
import sys,json,os,subprocess,numpy as np
from supertonic import TTS
L=json.load(open(sys.argv[1]));out=sys.argv[2];os.makedirs(out,exist_ok=True)
tts=TTS(auto_download=True);sr=tts.sample_rate;st={}
def fx(q):
    # p: a lower or higher voice at the same speed; r: how much of a cave answers
    a=[]
    if q.get('p',1)!=1:a.append(f"asetrate={int(sr*q['p'])},aresample={sr},atempo={1/q['p']:.4f}")
    if q.get('r'):a.append(f"apad=pad_dur=0.5,aecho=0.9:0.9:47|83|131:{q['r']*.8:.2f}|{q['r']*.6:.2f}|{q['r']*.4:.2f}")
    return ['-af',','.join(a)] if a else []
def trim(x):
    a=np.abs(x);w=int(sr*.01);n=len(a)//w
    if n<3:return x
    e=a[:n*w].reshape(n,w).max(1);i=np.where(e>.012)[0]
    if not len(i):return x
    s=max(0,i[0]*w-int(sr*.03));f=min(len(x),(i[-1]+1)*w+int(sr*.09));return x[s:f]
for q in L:
    f=f"{out}/{q['k']}.mp3"
    if os.path.exists(f):continue
    v=q.get('v','F1')
    if v not in st:st[v]=tts.get_voice_style(voice_name=v)
    t=q['t'].replace('“','').replace('”','');short=len(t.replace(' ',''))<=5
    w,_=tts.synthesize(t,voice_style=st[v],lang='ko',total_steps=q.get('n',14 if short else 10),speed=q.get('s',.86 if short else .94))
    x=trim(np.asarray(w).reshape(-1).astype('float32'));p=np.abs(x).max()or 1;x=x/p*.89
    r=subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(sr),'-ac','1','-i','-',*fx(q),'-ar','24000','-b:a','40k','-map_metadata','-1','-write_xing','0','-id3v2_version','0',f],input=x.tobytes())
print('done',len(L),flush=True)

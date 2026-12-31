# redo.py key[:other] ... : records a line several times and keeps the take the recognizer understands best. ":other" also tries other speakers
import sys,json,os,re,subprocess,numpy as np
sys.path.insert(0,'/home/claude/g/asr')
from diff import score
from faster_whisper import WhisperModel
from supertonic import TTS
B='/home/claude/g/build/';T={}
for f in ('tts1.json','tts2.json','story.json','fix/voice.json','fix/voice2.json','fix/voice3.json'):
    for q in json.load(open(B+f)):T[q['k']]=q
src=open(B+'tts.py').read();ns={'sr':24000,'np':np}
exec(src[src.index('def fx(q):'):src.index('for q in L:')],ns)
tts=TTS(auto_download=True);sr=tts.sample_rate;ns['sr']=sr;m=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=2);st={}
def pcm(f):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-f','f32le','-ac','1','-ar','16000','-'],capture_output=True).stdout,dtype='float32')
def hear(f):
    s,_=m.transcribe(pcm(f),language='ko',beam_size=5,condition_on_previous_text=False,without_timestamps=True);return ''.join(x.text for x in s).strip()
for a in sys.argv[1:]:
    k,*o=a.split(':');q=T[k];f=B+f'tts1/{k}.mp3';h=hear(f);best=(score(q['t'],h),h,None,'now');print(k,q['t'],'| now',round(best[0],2),h,flush=True)
    V=[q.get('v','F1')]+([v for v in ('F1','M1','F5','M4','F3') if v!=q.get('v')] if o else [])
    for v in V:
        if v not in st:st[v]=tts.get_voice_style(voice_name=v)
        for sp in ((.80,.88,.96) if len(V)==1 else (.86,)):
            for n in ((12,18) if len(V)==1 else (14,)):
                w,_=tts.synthesize(q['t'].replace('“','').replace('”',''),voice_style=st[v],lang='ko',total_steps=n,speed=sp);x=ns['trim'](np.asarray(w).reshape(-1).astype('float32'));x=x/(np.abs(x).max() or 1)*.89;g=f'/tmp/cand_{k}.mp3'
                subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(sr),'-ac','1','-i','-',*ns['fx'](q),'-ar','24000','-b:a','40k','-map_metadata','-1','-write_xing','0','-id3v2_version','0',g],input=x.tobytes())
                h=hear(g);s=score(q['t'],h)
                if s>best[0]+.005:best=(s,h,open(g,'rb').read(),f'{v} {sp} {n}')
    print('   best',round(best[0],2),best[1],best[3],flush=True)
    if best[2]:
        open(f,'wb').write(best[2])
        for d in ('clips','lite'):
            if os.path.exists(B+f'{d}/{k}.mp3'):os.remove(B+f'{d}/{k}.mp3')

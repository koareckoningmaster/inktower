# hear.py out.json list.json [list.json ...]: a speech recognizer listens to our voice clips and writes down what it hears; compared with the text that was meant
import sys,json,os,re,time,subprocess,numpy as np
from faster_whisper import WhisperModel
def pcm(f):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-f','f32le','-ac','1','-ar','16000','-'],capture_output=True).stdout,dtype='float32')
B='/home/claude/g/build/';out=sys.argv[1];M=os.environ.get('MODEL','small');R=json.load(open(out)) if os.path.exists(out) else {}
L=[]
for f in sys.argv[2:]:L+=json.load(open(f))
only=set(os.environ.get('ONLY','').split()) 
m=WhisperModel(M,device='cpu',compute_type='int8',cpu_threads=2);t0=time.time();n=0
for q in L:
    k,t=q['k'],q['t']
    if only and k not in only:continue
    if not only and (k in R or len(re.sub('[^가-힣]','',t))<5):continue
    f=B+'tts1/'+k+'.mp3'
    if not os.path.exists(f):f=B+'clips/'+k+'.mp3'
    if not os.path.exists(f):continue
    s,_=m.transcribe(pcm(f),language='ko',beam_size=2,condition_on_previous_text=False,without_timestamps=True);h=''.join(x.text for x in s).strip();R[k]=[t,h];n+=1
    if n%50==0:json.dump(R,open(out,'w'),ensure_ascii=False);print(n,round(time.time()-t0),flush=True)
json.dump(R,open(out,'w'),ensure_ascii=False);print('done',n,round(time.time()-t0))

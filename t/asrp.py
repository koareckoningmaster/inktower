# how well are the words heard by somebody who already sees them on the screen (the recognizer is told the text beforehand)
import sys,subprocess,numpy as np,re
from faster_whisper import WhisperModel
m=WhisperModel('small',device='cpu',compute_type='int8');T={1:'이제 우리는 하나야',2:'너도 들어와',3:'우리를 두고 가지 마'}
def dist(a,b):
    d=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        p=d[0];d[0]=i
        for j,y in enumerate(b,1):p,d[j]=d[j],min(d[j]+1,d[j-1]+1,p+(x!=y))
    return d[-1]
import unicodedata
J=lambda s:unicodedata.normalize('NFD',re.sub('[^가-힣]','',s))
R={}
for f in sys.argv[1:]:
    k=int(f[-5]);x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-f','f32le','-ac','1','-ar','16000','-'],capture_output=True).stdout,'<f4');best=(9,'')
    for pr in (None,' '.join(T.values())+'.'):
        s,_=m.transcribe(np.concatenate([np.zeros(4000,'f4'),x,np.zeros(8000,'f4')]),language='ko',beam_size=5,initial_prompt=pr,condition_on_previous_text=False,temperature=0.0,max_new_tokens=40);t=' '.join(z.text.strip() for z in s)
        d=dist(J(t)[:60],J(T[k]))/len(J(T[k]));best=min(best,(round(d,2),t))
    n=f.split('/')[-1][:-6];R.setdefault(n,[]).append(best[0]);print(f.split('/')[-1],best)
for n,v in R.items():print(n,'mean error of the sounds',round(sum(min(1,a) for a in v)/len(v),2))

# giant.py : puts one of the finished voices of the last form into the game.
#   python3 amalgam2.py opts ; cp /tmp/am2/o* giant/     makes the voices (giant/o<number>_<line>.wav) and the moments of their syllables (giant/opts.json)
#   python3 giant.py 1                                   takes number 1 for all three lines. "python3 giant.py 1 4 3" takes another one for every line
# Then build/voices.sh. The voice has two channels: what both sides share becomes the voice line, what differs between left and right becomes the sound last_say<line>, which begins in the same moment.
import sys,json,re,os
import numpy as np
from scipy.io import wavfile
G='/home/claude/g/';D=G+'sfx/giant/';F=D+'choice.json';GAIN=.85 # how loud it stands over the song
SAY=[('이제 우리는 하나야.','Now we are one.'),('너도 들어와.','Come in. You too.'),('우리를 두고 가지 마!','Don’t leave us behind!')]
def choice():return json.load(open(F)) if os.path.exists(F) else None
def both(i):
    sr,y=wavfile.read(f'{D}o{choice()[i-1]}_{i}.wav');assert sr==44100;return y.astype('f8')/32768*GAIN
def mid(i):"""for the voice line (the game plays voices 1.25 times as loud)""";return both(i).mean(1)/1.25
def side(i):"""for the sound (the game plays sounds about .9 times as loud)""";y=both(i);s=(y[:,0]-y[:,1])/2/.9;return np.stack([s,-s],1)
def times(i):
    """when every sign is to be seen, when it is stuck, and when for a blink there is nothing"""
    d=json.load(open(D+'opts.json'))[f'{choice()[i-1]}_{i}'];r=lambda L,n=2:[round(float(x),n) for x in L];at=r(d['at']);at.append(round(min(d['end']-.1,at[-1]+.34),2));ms=int(round((d['end']-at[-1])*1000+650))
    return f"{{fx:'last_say{i}',ms:{ms},at:{json.dumps(at)},beat:{json.dumps(r(d['beat']))},cut:{json.dumps([r(c,3) for c in d['cut']])}}}".replace(' ','')
def letters():
    p=G+'app/js/last.js';s=open(p).read()
    for i,(k,e) in enumerate(SAY,1):
        s,n=re.subn(r"\['"+re.escape(k)+r"','"+re.escape(e)+r"',\{.*?\}\]",lambda m:f"['{k}','{e}',{times(i)}]",s,count=1,flags=re.S);assert n==1,k
    open(p,'w').write(s)
if __name__=='__main__':
    c=[int(a) for a in sys.argv[1:]];c=c*3 if len(c)==1 else c;assert len(c)==3 and all(x in range(1,21) for x in c);json.dump(c,open(F,'w'));letters();print('the giant speaks with',c,[times(i) for i in(1,2,3)])

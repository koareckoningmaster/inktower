# many.py: the lines of the last administrator. He is everybody, so everybody speaks: five voices of Supertonic 3 say the same line,
# one of them clear in front so that every word can be understood. Writes the finished files into say/ (voice.py leaves files that are there alone).
import json,os,subprocess,sys,numpy as np
B='/home/claude/g/build/';SR=24000
L=[q for q in json.load(open('/tmp/breg/saytts.json')) if q.get('m')]
T='/tmp/many2';os.makedirs(T,exist_ok=True);MARK='/tmp/breg/say/.many.json';done=json.load(open(MARK)) if os.path.exists(MARK) else {}
todo=[q for q in L if done.get(q['k'])!=q['t'] or not os.path.exists(f"/tmp/breg/say/{q['k']}.mp3")]
if not todo:print('many: nothing new');sys.exit()
V=[('M5',.82,0,0),('M2',.60,-7.5,18),('F3',.90,-9.5,12),('F5',1.04,-14,30),('M4',.72,-11,40)] # voice, pitch, level, ms behind
J=[{'k':f"{q['k']}_{v}",'t':q['t'],'v':v} for q in todo for v,*_ in V];json.dump(J,open(T+'/l.json','w'),ensure_ascii=False)
for j in J:
    f=f"{T}/{j['k']}.mp3"
    if os.path.exists(f):os.remove(f)
subprocess.run(['python3',B+'voice.py',T+'/l.json',T,'0','1'],check=True,cwd=B)
def load(f,p):
    a=f"asetrate={int(SR*p)},aresample={SR},atempo={1/p:.4f}" if p!=1 else 'anull'
    return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-af',a,'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout,'<f4')
def start(x):return int(np.argmax(np.abs(x)>.04*np.abs(x).max()))
for q in todo:
    X=[];n=0
    for v,p,db,ms in V:
        x=load(f"{T}/{q['k']}_{v}.mp3",p);x=x[max(0,start(x)-int(.02*SR)):];x=x*(10**(db/20)*.12/max(1e-4,np.sqrt((x[np.abs(x)>.01]**2).mean())));X.append((x,int(ms*SR/1000)));n=max(n,len(x)+int(ms*SR/1000))
    # the others take as long as the one in front
    N=len(X[0][0]);y=np.zeros(N+int(.9*SR),'float32')
    for i,(x,o) in enumerate(X):
        if i and abs(len(x)/N-1)>.02:
            t=len(x)/N;t=min(1.9,max(.55,t));r=subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af',f'atempo={t:.4f}','-f','f32le','-'],input=x.astype('<f4').tobytes(),capture_output=True,check=True);x=np.frombuffer(r.stdout,'<f4')
        if i==1:t=np.arange(len(x))/SR;x=x*(.45+.55*np.abs(np.sin(np.pi*31*t))) # the deepest one is a motor as well
        x=x[:len(y)-o];y[o:o+len(x)]+=x
    c=np.repeat(y[::5],5)[:len(y)];y=y+.10*np.round(c*9)/9*(np.abs(c)>.02) # a thin broken copy on top
    y=np.tanh(y*1.5)/np.tanh(1.5);y*=min(.135/np.sqrt((y[np.abs(y)>.01]**2).mean()),.93/np.abs(y).max());f=f"/tmp/breg/say/{q['k']}.mp3"
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af','highpass=f=60,aecho=0.9:0.88:53|97|151:0.16|0.11|0.07,alimiter=limit=0.94','-ar',str(SR),'-ac','1','-c:a','libmp3lame','-b:a','128k','-map_metadata','-1','-write_xing','0','-id3v2_version','0','-f','mp3',f],input=y.astype('<f4').tobytes(),check=True);done[q['k']]=q['t']
json.dump(done,open(MARK,'w'),ensure_ascii=False);print('many:',len(todo),'lines')

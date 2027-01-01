# final.py [id8...]: turns the chosen Suno files into the game's songs: no silence in front, even loudness per place, where the song ends, where its beats are
import sys,json,os,subprocess,numpy as np,librosa,warnings;warnings.filterwarnings('ignore')
L=json.load(open('pick.json'));SR=44100
LUFS={'title':-16,'gumiho':-15.8,'jeongisu':-15.8,'map':-18.5,'shop':-18,'calm':-19,'spirit':-18,'act1':-16,'act2':-16,'act3':-16,'elite':-15.8,'boss':-15.8,'final':-15.8,'victory':-16.5,'defeat':-17}
def prep(k,s):
    out=f'fin/{k}.mp3';src=f'new/{s["id"]}.mp3';x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',src,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2)
    h=SR//50;n=len(x)//h;rms=20*np.log10(np.sqrt((x[:n*h].reshape(n,h,2)**2).mean((1,2)))+1e-7);med=np.median(rms)
    a=int(np.argmax(rms>med-42));b=n-int(np.argmax(rms[::-1]>med-42));a=max(0,a-2);x=x[a*h:min(len(x),(b+8)*h)];p=f'/tmp/f_{k}.f32';x.astype(np.float32).tofile(p)
    base=['ffmpeg','-hide_banner','-y','-f','f32le','-ar',str(SR),'-ac','2','-i',p];af='highpass=f=24'
    m=subprocess.run(base+['-af',af+',ebur128=framelog=quiet','-f','null','-'],capture_output=True,text=True).stderr;I=float([l for l in m.splitlines() if 'I:' in l][-1].split()[1]);g=LUFS[s['p']]-I
    subprocess.run(base+['-v','error','-af',af+f',volume={g:.2f}dB,alimiter=limit=0.89:attack=4:release=60:level=0','-c:a','libmp3lame','-q:a','5','-ar','44100','-map_metadata','-1','-id3v2_version','0',out],check=True);os.remove(p)
    y,sr=librosa.load(out,sr=22050);d=len(y)/sr;hop=256;fr=sr/hop;lv=librosa.feature.rms(y=y,frame_length=2048,hop_length=hop)[0];db=20*np.log10(lv+1e-6);sm=np.convolve(db,np.ones(int(fr))/int(fr),'same')
    end=min(d,(len(sm)-int(np.argmax(sm[::-1]>np.median(sm)-26)))/fr+1.2)
    on=librosa.onset.onset_strength(y=y,sr=sr,hop_length=hop,aggregate=np.median);t,bt=librosa.beat.beat_track(onset_envelope=on,sr=sr,hop_length=hop,start_bpm=s.get('bpm',100),tightness=400,units='time',trim=False);t=float(np.atleast_1d(t)[0])
    i=np.arange(len(bt));A=np.vstack([i,np.ones(len(i))]).T;(per,b0),*_=np.linalg.lstsq(A,bt,rcond=None);res=bt-(per*i+b0)
    at=lambda T:float(np.mean([on[max(0,int(q*fr)-2):int(q*fr)+3].max() for q in T if .1<q<d-.1])/(on.mean()+1e-9))
    r={'dur':round(d,2),'end':round(end,1),'bpm':round(float(60/per),3),'b0':round(float(b0%per),3),'res':round(float(res.std()),3),'on':round(at(bt),2),'lin':round(at(per*i+b0),2),'gain':round(g,1),'kb':os.path.getsize(out)//1024}
    json.dump({'r':r,'bt':[round(float(q),3) for q in bt]},open(f'fin/{k}.json','w'));print(k.ljust(10),r,flush=True)
only=sys.argv[1:]
for k,s in L.items():
    if only and k not in only:continue
    if not only and os.path.exists(f'fin/{k}.json'):continue
    prep(k,s)

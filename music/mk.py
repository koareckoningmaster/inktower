import subprocess,numpy as np,json,os,sys
from scipy.ndimage import median_filter
from scipy.signal import stft,istft
SR=44100
an=json.load(open('an.json'))
def rd(n):
    r=subprocess.run(['ffmpeg','-v','error','-i',f'raw/{n}.mp3','-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout
    return np.frombuffer(r,np.float32).reshape(-1,2).T.copy()
def enc(x,out,gain_lufs,af='',q='5'):
    p='wav/tmp.f32';x.T.astype(np.float32).tofile(p)
    base=['ffmpeg','-hide_banner','-y','-f','f32le','-ar',str(SR),'-ac','2','-i',p]
    pre=(af+',' if af else '')
    m=subprocess.run(base+['-af',pre+'ebur128=framelog=quiet','-f','null','-'],capture_output=True,text=True).stderr
    I=float([l for l in m.splitlines() if 'I:' in l][-1].split()[1]);g=gain_lufs-I
    subprocess.run(base+['-v','error','-af',pre+f'volume={g:.2f}dB,alimiter=limit=0.89:attack=4:release=60:level=0','-c:a','libmp3lame','-q:a',q,'-ar','44100','-map_metadata','-1','-id3v2_version','0',out],check=True)
    d=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',out],capture_output=True,text=True).stdout);return d
def hpss(x):
    H=[];P=[]
    for c in x:
        f,t,Z=stft(c,SR,nperseg=4096,noverlap=3072);M=np.abs(Z).astype(np.float32)
        h=median_filter(M,size=(1,33));p=median_filter(M,size=(31,1));mh=h**2/(h**2+p**2+1e-9)
        mh=np.clip((mh-.25)/.6,0,1)
        _,a=istft(Z*mh,SR,nperseg=4096,noverlap=3072);_,b=istft(Z*(1-mh),SR,nperseg=4096,noverlap=3072);H.append(a[:len(c)]);P.append(b[:len(c)])
    return np.array(H),np.array(P)
if __name__=='__main__':
    songs=json.load(open('songs_src.json'));res={}
    old=json.load(open('res.json')) if os.path.exists('res.json') else {}
    only=sys.argv[1:]
    for k,s in songs.items():
        if only and k not in only:
            if k in old:res[k]=old[k]
            continue
        x=rd(s['src'])
        if s.get('cut'):a,b=s['cut'];x=x[:,int(a*SR):int(b*SR)]
        if 'h' in s:
            H,P=hpss(x);x=H*s['h']+P*s.get('p',0)
        d=enc(x,f'out/{k}.mp3',s['l'],s.get('af',''),s.get('q','5'));res[k]=round(d,1);print(k,round(d,1),os.path.getsize(f'out/{k}.mp3')//1024,'KB',flush=True)
    json.dump(res,open('res.json','w'))

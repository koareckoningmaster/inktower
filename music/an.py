import subprocess,numpy as np,glob,json,sys
from scipy.signal import find_peaks
def load(f,sr=11025):
    r=subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout
    return np.frombuffer(r,np.float32),sr
out={}
for f in sorted(glob.glob('raw/*.mp3')):
    n=f.split('/')[-1][:-4];x,sr=load(f);d=len(x)/sr
    hop=sr//2;rms=np.array([np.sqrt(np.mean(x[i:i+hop]**2)+1e-9) for i in range(0,len(x)-hop,hop)]);db=20*np.log10(rms)
    # onset strength and tempo
    N=512;H=128;w=np.hanning(N);F=np.abs(np.fft.rfft(np.lib.stride_tricks.sliding_window_view(x,N)[::H]*w,axis=1));L=np.log1p(20*F);o=np.maximum(0,np.diff(L,axis=0)).sum(1);o-=np.convolve(o,np.ones(40)/40,'same');o=np.maximum(o,0);fr=sr/H
    ac=np.correlate(o,o,'full')[len(o)-1:];lo,hi=int(fr*60/180),int(fr*60/60);k=lo+np.argmax(ac[lo:hi]*(1-.0*np.arange(hi-lo)));bpm=60*fr/k
    lufs=subprocess.run(['ffmpeg','-hide_banner','-i',f,'-af','ebur128=framelog=quiet','-f','null','-'],capture_output=True,text=True).stderr;I=[l for l in lufs.splitlines() if 'I:' in l][-1].split()[1]
    out[n]=dict(d=round(d,1),bpm=round(bpm,1),lufs=float(I));print(n.ljust(8),'dur %.0f'%d,'bpm %.1f'%bpm,'LUFS',I,' level/10s:',' '.join('%d'%v for v in [db[i:i+20].mean() for i in range(0,len(db),20)]))
json.dump(out,open('an.json','w'))

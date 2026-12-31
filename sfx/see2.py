# see2.py out.png dir names... : spectrogram (log frequency) with the loudness line above it
import subprocess,numpy as np,sys
from PIL import Image,ImageDraw
from scipy.signal import stft
out,dr=sys.argv[1:3];ns=sys.argv[3:];W=1560;rows=[]
for n in ns:
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{dr}/{n}.mp3','-ac','1','-ar','32000','-f','f32le','-'],capture_output=True).stdout,'float32');T=len(x)/32000
    f,t,Z=stft(x,32000,nperseg=1024,noverlap=768);M=20*np.log10(np.abs(Z)+1e-5);fr=np.geomspace(50,15000,96);idx=np.clip(np.searchsorted(f,fr),0,len(f)-1);M=np.clip((M[idx]+88)/66,0,1)[::-1];im=Image.fromarray((M*255).astype('uint8')).resize((W,96)).convert('RGB')
    k=int(32000*.01);e=np.sqrt((x[:len(x)//k*k].reshape(-1,k)**2).mean(1));db=np.clip((20*np.log10(e+1e-5)+60)/60,0,1);d=ImageDraw.Draw(im);pts=[(i*W/len(db),95-v*60) for i,v in enumerate(db)];d.line(pts,fill=(255,120,60));d.text((4,2),f'{n} {T:.1f}s pk {np.abs(x).max():.2f}',fill=(255,255,80))
    for s in range(int(T)+1):d.line([(s/T*W,90),(s/T*W,96)],fill=(80,255,120))
    rows.append(im)
S=Image.new('RGB',(W,98*len(rows)))
for i,r in enumerate(rows):S.paste(r,(0,i*98))
S.save(out)

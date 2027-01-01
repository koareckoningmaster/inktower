# see4.py names... -> /tmp/see4.jpg : spectrogram and loudness of raw4 recordings, with a time ruler
import sys,subprocess,numpy as np
from PIL import Image,ImageDraw
D='/home/claude/g/sfx/raw4/';SR=44100
def load(n):
    r=subprocess.run(['ffmpeg','-v','error','-i',D+n+'.mp3','-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout;return np.frombuffer(r,'<f4')
W=920;H=150;N=sys.argv[1:];S=Image.new('RGB',(W*2+20,((len(N)+1)//2)*(H+70)),(18,20,24));d=ImageDraw.Draw(S)
for q,n in enumerate(N):
    x=load(n);X0=(q%2)*(W+20);Y0=(q//2)*(H+70);T=len(x)/SR;k=2048;h=max(1,(len(x)-k)//W);F=np.stack([np.abs(np.fft.rfft(x[i*h:i*h+k]*np.hanning(k))) for i in range(W)],1);f=np.geomspace(60,16000,H)[::-1];ix=(f/SR*k).astype(int);G=20*np.log10(F[ix]+1e-5);G=np.clip((G+40)/70,0,1);rgb=np.stack([G**.7,G**1.4,np.clip(1.2*G-.2,0,1)**2],-1);S.paste(Image.fromarray((rgb*255).astype('uint8')),(X0,Y0+14))
    e=np.array([np.sqrt((x[i*len(x)//W:(i+1)*len(x)//W]**2).mean()) for i in range(W)]);db=20*np.log10(e+1e-5)
    for i in range(W):
        v=max(0,min(1,(db[i]+60)/55));d.line([X0+i,Y0+14+H+40,X0+i,Y0+14+H+40-int(38*v)],fill=(90,200,210))
    d.text((X0+4,Y0),f'{n}  {T:.2f}s peak {np.abs(x).max():.2f}',fill='yellow')
    for t in np.arange(0,T,.25):
        xx=X0+int(t/T*W);d.line([xx,Y0+14+H+40,xx,Y0+14+H+(46 if t%1 else 52)],fill='white')
        if t%1==0:d.text((xx+2,Y0+14+H+42),str(int(t)),fill='white')
S.save('/tmp/see4.jpg',quality=86);print(S.size)

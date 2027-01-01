import subprocess,numpy as np,sys
from PIL import Image,ImageDraw
from scipy.signal import stft
ns=sys.argv[2:];W=1560;rows=[]
for n in ns:
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'raw3/{n}.mp3','-ac','1','-ar','22050','-f','f32le','-'],capture_output=True).stdout,'float32');f,t,Z=stft(x,22050,nperseg=512,noverlap=384);M=20*np.log10(np.abs(Z)+1e-5);M=np.clip((M+85)/65,0,1)[::-1];im=Image.fromarray((M*255).astype('uint8')).resize((W,110));d=ImageDraw.Draw(im);d.text((4,2),f'{n} {len(x)/22050:.1f}s peak {np.abs(x).max():.2f}',fill=255);rows.append(im)
S=Image.new('L',(W,112*len(rows)))
for i,r in enumerate(rows):S.paste(r,(0,i*112))
S.save(sys.argv[1])

# pic.py out.png names... : pictures of finished sounds, up to six takes in a row
import sys;sys.path.insert(0,'/home/claude/g/sfx')
import mix as M
from mixlib import *
from PIL import Image,ImageDraw
from scipy.signal import stft
names=sys.argv[2:];W=1560;rows=[]
for n in names:
    x=np.concatenate([np.concatenate([t[:int(1.3*SR)] if len(M.OUT[n])>1 else t,np.zeros(int(.12*SR))]) for t in M.OUT[n][:6]]);x=np.concatenate([x,np.zeros(max(0,int(7*SR)-len(x)))])[:int(7*SR)]
    f,t,Z=stft(x,SR,nperseg=1024,noverlap=700);Q=20*np.log10(np.abs(Z)+1e-6);fr=np.geomspace(40,16000,60);ix=np.clip(np.searchsorted(f,fr),0,len(f)-1);Q=np.clip((Q[ix]+95)/70,0,1)[::-1];im=Image.fromarray((Q*255).astype('uint8')).resize((W,58)).convert('RGB');ImageDraw.Draw(im).text((3,1),n,fill=(255,255,80));rows.append(im)
S=Image.new('RGB',(W,60*len(rows)))
for i,r in enumerate(rows):S.paste(r,(0,i*60))
S.save(sys.argv[1])

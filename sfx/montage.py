# montage.py out.mp3 name[:take] ... : the sounds one after the other, 1 s apart, and where each one starts
import json,sys,subprocess,numpy as np
I=json.load(open('/home/claude/g/app/data/sfx.json'));B=open('/home/claude/g/app/audio/sfx.mp3','rb').read();o=[];t=0
for a in sys.argv[2:]:
    n,_,k=a.partition(':');s,l=I[n][int(k or 0)%len(I[n])];x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','mp3','-i','-','-f','f32le','-ac','1','-ar','44100','-'],input=B[s:s+l],capture_output=True).stdout,'<f4');print(f'{t:.1f}s {a} ({len(x)/44100:.2f}s)',end='  ');o+=[x,np.zeros(int(.9*44100),'f4')];t+=len(x)/44100+.9
x=np.concatenate(o);x=x/np.abs(x).max()*.9;subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar','44100','-ac','1','-i','-','-b:a','192k',sys.argv[1]],input=x.astype('<f4').tobytes(),check=True);print('\n',round(t,1),'s')

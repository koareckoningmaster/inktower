import subprocess,numpy as np
SR=44100;D='/home/claude/g/build/act2/';P=[np.zeros(SR//2)];t=.5;S=[]
for k in(125,126,127):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'/tmp/breg/say/st_{k}.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,'<f4').astype('f8')
    e=np.sqrt(np.convolve(x**2,np.ones(882)/882,'same'));w=np.where(e>e.max()*.10)[0];w=w[w<len(x)];a,b=w[0]/SR,w[-1]/SR;S.append((round(t+a,2),round(t+b,2)));P+=[x,np.zeros(SR//2)];t+=len(x)/SR+.5
y=np.concatenate(P);subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-b:a','192k',D+'BS1.mp3'],input=y.astype('<f4').tobytes(),check=True);print('BS1=',tuple(S))

import subprocess,numpy as np
SR=44100;D='/home/claude/g/build/act2/';P=[np.zeros(SR//2)];t=.5;S=[]
L=lambda f,p:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-af',f'asetrate={int(24000*p)},aresample={SR},atempo={1/p:.4f}','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,'<f4').astype('f8')
for k in(125,126,127):
    x=L(f'/tmp/many2/st_{k}_M5.mp3',.82);x=x/np.abs(x).max()*.7;e=np.sqrt(np.convolve(x**2,np.ones(882)/882,'same'));w=np.where(e>e.max()*.06)[0];a,b=w[0]/SR,w[-1]/SR;S.append((round(float(t+a),2),round(float(t+b),2)));P+=[x,np.zeros(SR//2)];t+=len(x)/SR+.5
y=np.concatenate(P);subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-b:a','192k',D+'BS2.mp3'],input=y.astype('<f4').tobytes(),check=True);print(tuple(S))

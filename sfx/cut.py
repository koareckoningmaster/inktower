# cut.py name [gap_ms min_ms max_takes thr]: splits a recording into takes
import sys,subprocess,numpy as np,os,json
n=sys.argv[1];gap=float(sys.argv[2]) if len(sys.argv)>2 else 160;mn=float(sys.argv[3]) if len(sys.argv)>3 else 60;mx=int(sys.argv[4]) if len(sys.argv)>4 else 10;thr=float(sys.argv[5]) if len(sys.argv)>5 else .035
sr=44100;x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'raw/{n}.mp3','-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,'float32').copy();pk=np.abs(x).max();x/=pk
w=int(sr*.005);k=len(x)//w;e=np.abs(x[:k*w]).reshape(k,w).max(1);on=e>thr;seg=[];s=None;last=None;g=int(gap/5)
for i,v in enumerate(on):
    if v:
        if s is None:s=i
        last=i
    elif s is not None and i-last>g:seg.append((s,last));s=None
if s is not None:seg.append((s,last))
seg=[(a,b) for a,b in seg if (b-a)*5>=mn];os.makedirs('cut',exist_ok=True)
for f in os.listdir('cut'):
    if f.rsplit('_',1)[0]==n:os.remove('cut/'+f)
out=[]
for j,(a,b) in enumerate(seg[:mx]):
    tl=float(sys.argv[6]) if len(sys.argv)>6 else .09;p=x[max(0,a*w-int(sr*.004)):min(len(x),b*w+int(sr*tl))].copy();f=min(len(p),int(sr*max(.06,tl*.9)));p[-f:]*=np.linspace(1,0,f)**1.5;q=min(len(p),int(sr*.002));p[:q]*=np.linspace(0,1,q);p=p/np.abs(p).max()*.9
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(sr),'-ac','1','-i','-','-c:a','libmp3lame','-b:a','80k','-write_xing','0','-id3v2_version','0','-map_metadata','-1',f'cut/{n}_{j}.mp3'],input=p.astype('float32').tobytes());out.append(round(len(p)/sr,2))
print(n,len(seg),'takes',out)

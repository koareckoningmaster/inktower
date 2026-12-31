import os,json,glob,re
L={};out=b''
for f in sorted(glob.glob('cut/*.mp3'),key=lambda f:(re.sub(r'_\d+\.mp3','',f),int(re.search(r'_(\d+)\.mp3',f)[1]))):
    n=os.path.basename(f).rsplit('_',1)[0];b=open(f,'rb').read();L.setdefault(n,[]).append([len(out),len(b)]);out+=b
open('/home/claude/g/app/audio/sfx.mp3','wb').write(out);json.dump(L,open('/home/claude/g/app/data/sfx.json','w'),separators=(',',':'))
print({k:len(v) for k,v in L.items()},len(out)//1024,'KB')

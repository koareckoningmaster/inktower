# joins voice clips into packs: audio/<pack>.bin + data/aud.json {pack:[[key,start,len],...]}
import json,os,subprocess,concurrent.futures as cf
P=json.load(open('need.json'));os.makedirs('lite',exist_ok=True)
def enc(k):
    o=f'lite/{k}.mp3'
    if os.path.exists(o):return
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'clips/{k}.mp3','-ac','1','-ar','24000','-c:a','libmp3lame','-b:a','32k','-map_metadata','-1','-write_xing','0','-id3v2_version','0',o],check=True)
keys=sorted({k for v in P.values() for k in v})
with cf.ThreadPoolExecutor(4) as ex:list(ex.map(enc,keys))
A='/home/claude/g/app/audio';os.makedirs(A,exist_ok=True)
for f in os.listdir(A):os.remove(f'{A}/{f}')
idx={};tot=0
for p,ks in P.items():
    b=b'';l=[]
    for k in ks:
        d=open(f'lite/{k}.mp3','rb').read();l.append([k,len(b),len(d)]);b+=d
    open(f'{A}/{p}.mp3','wb').write(b);idx[p]=l;tot+=len(b)
os.makedirs('/home/claude/g/app/data',exist_ok=True)
json.dump(idx,open('/home/claude/g/app/data/aud.json','w'),separators=(',',':'))
print(len(idx),'packs',len(keys),'clips',round(tot/1e6,1),'MB; biggest',sorted(((os.path.getsize(f'{A}/{p}.mp3'),p) for p in idx),reverse=True)[:4])

# joins the recorded lines (say/*.mp3, already final) into packs: ../app/audio/<pack>.mp3 + ../app/data/aud.json {pack:[[key,start,len],...]}
import json,os,sys
P=json.load(open('need.json'));A='/home/claude/g/app/audio';os.makedirs(A,exist_ok=True)
miss=[k for v in P.values() for k in v if not os.path.exists(f'say/{k}.mp3')]
if miss:sys.exit(f'STOP: {len(miss)} lines are not recorded yet: {miss[:8]}. Run voice.py first')
for f in os.listdir(A):
    if not f.startswith('amb_') and f!='sfx.mp3':os.remove(f'{A}/{f}')
idx={};tot=0
for p,ks in P.items():
    b=b'';l=[]
    for k in ks:
        d=open(f'say/{k}.mp3','rb').read();l.append([k,len(b),len(d)]);b+=d
    open(f'{A}/{p}.mp3','wb').write(b);idx[p]=l;tot+=len(b)
json.dump(idx,open('/home/claude/g/app/data/aud.json','w'),separators=(',',':'))
print(len(idx),'packs',len({k for v in P.values() for k in v}),'clips',round(tot/1e6,1),'MB; biggest',sorted(((os.path.getsize(f'{A}/{p}.mp3'),p) for p in idx),reverse=True)[:4])

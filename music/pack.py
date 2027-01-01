# pack.py: songs.json for the game. bs = where the beat stands: [time of a beat, seconds per beat], a new pair wherever the playing drifts
import json,os,shutil,numpy as np
P=json.load(open('pick.json'));S={};pools={};n=0
for k,s in P.items():
    j=json.load(open(f'fin/{k}.json'));r=j['r'];b=np.array(j['bt']);seg=[];i=0
    while i<len(b)-3:
        m=min(len(b),i+6);best=None
        while m<=len(b):
            x=np.arange(m-i);A=np.vstack([x,np.ones(len(x))]).T;(p,c),*_=np.linalg.lstsq(A,b[i:m],rcond=None)
            if np.abs(b[i:m]-(p*x+c)).max()>.045:break
            best=(c,p,m);m+=1
        if best is None:i+=1;continue
        seg.append([round(float(best[0]),2),round(float(best[1]),4)]);i=best[2]
    # a stretch that is too short to trust goes along with the one before
    out=[]
    for a in seg:
        if out and abs(a[1]-out[-1][1])<.0004 and abs((a[0]-out[-1][0])/out[-1][1]-round((a[0]-out[-1][0])/out[-1][1]))<.06:continue
        out.append(a)
    S[k]={'f':k+'.mp3','ko':s['ko'],'en':s['en'],'end':r['end'],'bpm':round(r['bpm'],1),'bs':out}
    for q in('alt','th','fav'):
        if q in s:S[k][q]=s[q]
    pools.setdefault(s['p'],[]).append(k);n+=len(out)
S['lost']['once']=1
d='/home/claude/g/app/music'
for f in os.listdir(d):
    if f[:-4] not in S:os.remove(f'{d}/{f}')
for k in S:
    if not os.path.exists(f'{d}/{k}.mp3') or open(f'{d}/{k}.mp3','rb').read()!=open(f'fin/{k}.mp3','rb').read():shutil.copy(f'fin/{k}.mp3',d)
open('/home/claude/g/app/data/songs.json','w').write(json.dumps({'songs':S,'pools':pools},ensure_ascii=False,separators=(',',':')))
print(len(S),'songs',n,'stretches',round(sum(os.path.getsize(f'{d}/{k}.mp3') for k in S)/1e6),'MB',os.path.getsize('/home/claude/g/app/data/songs.json'),'bytes');print({k:len(v['bs']) for k,v in S.items()});print(pools)

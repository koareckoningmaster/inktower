import re,json,base64,os,glob
R='/home/claude/koareckoningmaster/topik/';need=set(k for v in json.load(open('need.json')).values() for k in v);os.makedirs('clips',exist_ok=True);n=0;tot=0
pat=re.compile(r'"([A-Za-z0-9_]+)"\s*:\s*"data:audio/(?:mpeg|mp3);base64,([^"]+)"')
pat2=re.compile(r"\[?['\"]([A-Za-z0-9_]+)['\"]\]?\s*=\s*['\"]data:audio/(?:mpeg|mp3);base64,([^'\"]+)['\"]")
for f in sorted(glob.glob(R+'aud_*.js')):
    s=open(f,encoding='utf-8').read()
    for p in (pat,pat2):
        for k,b in p.findall(s):
            if k in need and not os.path.exists(f'clips/{k}.mp3'):
                d=base64.b64decode(b);open(f'clips/{k}.mp3','wb').write(d);n+=1;tot+=len(d)
import shutil
for f in glob.glob('tts1/*.mp3'):
    k=os.path.basename(f)
    if k[:-4] in need:shutil.copy(f,'clips/'+k)
have=set(x[:-4] for x in os.listdir('clips'));print('from app',n,round(tot/1e6,1),'MB; all',len(have),'missing',len(need-have),sorted(need-have)[:10])

#!/usr/bin/env python3
"""Copies the finished game into the website folder and writes sw.js, the list of every file with the fingerprint of its contents.
   python3 mksite.py [game folder] [website folder]"""
import hashlib,json,os,shutil,sys,datetime
HERE=os.path.dirname(os.path.abspath(__file__))
SRC=sys.argv[1] if len(sys.argv)>1 else '/home/claude/g/app';DST=sys.argv[2] if len(sys.argv)>2 else '/home/claude/inktower'
SKIP={'.DS_Store','sw.js'};KEEP={'.git','.nojekyll','README.md','CLAUDE.md','docs','tools','LICENSES.md'}
files=[]
for d,_,fs in os.walk(SRC):
    for f in fs:
        if f in SKIP or f.startswith('.') or f.endswith(('.map','.py','.log','.webm')):continue
        files.append(os.path.relpath(os.path.join(d,f),SRC).replace(os.sep,'/'))
files.sort();core={};media={};want=set(files)
# nothing the game asks for may be missing, or the site would go live without its sounds
J=lambda f:json.load(open(os.path.join(SRC,'data',f)))
need={'audio/sfx.mp3'}|{f'audio/{k}.mp3' for k in J('aud.json')}|{'music/'+v['f'] for v in J('songs.json')['songs'].values()}
for k,l in J('aud.json').items():
    f=os.path.join(SRC,'audio',k+'.mp3')
    if os.path.exists(f) and max(s+n for _,s,n in l)!=os.path.getsize(f):sys.exit(f'STOP: {k}.mp3 does not match aud.json')
need|={f'audio/amb_{k}.mp3' for k in ('act1','act2','act3','rest','shop','forest','water','title')}
if max(s+n for l in J('sfx.json').values() for s,n in l)!=os.path.getsize(os.path.join(SRC,'audio/sfx.mp3')):sys.exit('STOP: sfx.mp3 does not match sfx.json')
A=J('anim.json');need|={f"img/a/{v.get('u') or k}.webp" for k,v in A.items()}|{f'img/a/g_{k}.webp' for k,v in A.items() if v.get('g')}|{f'img/a/m_{k}.webp' for k,v in A.items() if v.get('m')};U=J('../img/units.json');need|={f'img/u/{n}.webp' for n in U};R=J('art.json');need|={f'img/{d}/{n}.webp' for d in ('ui','c','bg','ev') for n in R[d]}|{'img/v/'+v['f']+'.mp4' for v in J('live.json').values()}
m=sorted(need-want);
if m:sys.exit(f'STOP: missing {m[:8]}')
def is_core(p):
    return p=='index.html' or p.endswith(('.js','.mjs','.css','.json','.woff2','.webmanifest')) or p.startswith('img/icon-')
for p in files:
    b=open(os.path.join(SRC,p),'rb').read();h=hashlib.sha256(b).hexdigest()[:10]
    if p.endswith('LICENSE.txt') or p=='img/share.jpg':pass
    elif is_core(p):core[p]=h
    else:media[p]=[h,len(b)]
    q=os.path.join(DST,p);os.makedirs(os.path.dirname(q),exist_ok=True)
    if not os.path.exists(q) or open(q,'rb').read()!=b:open(q,'wb').write(b)
# files the game no longer has
for d,ds,fs in os.walk(DST,topdown=True):
    if d==DST:ds[:]=[x for x in ds if x not in KEEP];fs=[f for f in fs if f not in KEEP and f!='sw.js']
    for f in fs:
        p=os.path.relpath(os.path.join(d,f),DST).replace(os.sep,'/')
        if p not in want:os.remove(os.path.join(DST,p));print('removed',p)
sig=hashlib.sha256(json.dumps([core,media],sort_keys=True).encode()).hexdigest()[:8]
ver=datetime.date.today().strftime('%Y%m%d')+'-'+sig
t=open(os.path.join(HERE,'sw.tmpl.js'),encoding='utf-8').read().replace('__VER__',ver).replace('__CORE__',json.dumps(core,ensure_ascii=False,separators=(',',':'))).replace('__MEDIA__',json.dumps(media,ensure_ascii=False,separators=(',',':')))
open(os.path.join(DST,'sw.js'),'w',encoding='utf-8').write(t);open(os.path.join(DST,'.nojekyll'),'w').write('')
print(ver,len(core),'core',round(sum(os.path.getsize(os.path.join(SRC,p)) for p in core)/1e6,2),'MB,',len(media),'media',round(sum(v[1] for v in media.values())/1e6,1),'MB')

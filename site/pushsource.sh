#!/bin/bash
# pushsource.sh "what changed": sends the branch `source` in pieces of about 80 MB
cd /home/claude/srcrepo || exit 1
git add -A -N . >/dev/null 2>&1; git reset -q 2>/dev/null
python3 - "$1" <<'P'
import subprocess,os,sys
D='/home/claude/srcrepo';msg=sys.argv[1]
r=subprocess.run(['git','status','--porcelain','-z','-uall'],cwd=D,capture_output=True,text=True).stdout.split('\0')
F=[x[3:] for x in r if x];gone=[f for f in F if not os.path.exists(os.path.join(D,f))];F=sorted((f for f in F if os.path.exists(os.path.join(D,f))),key=lambda f:(f.startswith(('anim/v','originals','music/raw')),f))
parts=[];cur=[];n=0
for f in F:
    s=os.path.getsize(os.path.join(D,f))
    if cur and n+s>80e6:parts.append(cur);cur=[];n=0
    cur.append(f);n+=s
if cur or gone:parts.append(cur+gone)
for i,p in enumerate(parts):
    for a in range(0,len(p),400):subprocess.run(['git','add','-A','--']+p[a:a+400],cwd=D,check=True)
    subprocess.run(['git','commit','-qm',msg+(f' ({i+1} of {len(parts)})' if len(parts)>1 else '')],cwd=D,check=True)
    for t in range(3):
        q=subprocess.run(['timeout','500','git','push','-q','origin','source'],cwd=D,capture_output=True,text=True)
        if q.returncode==0:break
        print('again',q.stderr[-300:],flush=True)
    print('part',i+1,'of',len(parts),len(p),'files','ok' if q.returncode==0 else 'FAILED',flush=True)
    if q.returncode:sys.exit(1)
P
git log --oneline | head -3

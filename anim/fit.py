# fit.py [W H]: how much every move must shrink to stay on the screen, with the sizes in battle.js
import json,re,sys
G='/home/claude/g/app/';A=json.load(open(G+'data/anim.json'));U=json.load(open(G+'img/units.json'));s=open(G+'js/battle.js').read();UH=eval('dict('+re.search(r'const UH=\{([^}]*)\}',s)[1].replace(':','=')+')')
W,H=(int(sys.argv[1]),int(sys.argv[2])) if len(sys.argv)>2 else (1280,720);u=min(W/1600,H/900);G0=H-max(322*u,min(348*u,H*.385));top=(float(sys.argv[3]) if len(sys.argv)>3 else 26)*u
R={}
for n,d in A.items():
    b=n.rsplit('_',1)[0]
    if b=='hero':continue
    m=U[b];h=min(UH[b]*u,W*(.5 if b.startswith('boss') else .36)*m[1]/m[0],G0-150*u);t=max(q[3]-q[5] for q in d['f'])/d['b'];R.setdefault(b,[round(h/u),round(h)]).append((n.rsplit('_',1)[1],round(t,2),round(min(1,(G0-top)/h/t),2)))
print('ground',round(G0),'u',u)
for b,v in sorted(R.items(),key=lambda x:min(q[2] for q in x[1][2:])):print(b.ljust(20),'set',UH[b],'real',v[0],'=',v[1],'px  ',' '.join(f'{a}:{t}→{s}' for a,t,s in v[2:]))

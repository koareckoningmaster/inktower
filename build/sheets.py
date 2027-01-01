# word and grammar pictures, several to a sheet; lesson voices joined into bigger packs. Run after mkart.py and pack.py
import json,os,re,shutil
from PIL import Image
A='/home/claude/g/app/';S='/home/claude/g/sheetsrc/'
def sheet(d,names,cw,ch,cols,rows,q):
    for f in os.listdir(A+'img/'+d):os.remove(A+f'img/{d}/{f}')
    n=cols*rows;k=0
    for s in range(0,len(names),n):
        im=Image.new('RGB',(cw*cols,ch*rows),(18,14,15))
        for i,x in enumerate(names[s:s+n]):im.paste(Image.open(S+f'{d}/{x}.webp').convert('RGB').resize((cw,ch),Image.LANCZOS),((i%cols)*cw,(i//cols)*ch))
        im.save(A+f'img/{d}/s{k}.webp',quality=q,method=6);k+=1
    print(d,k,'sheets',sum(os.path.getsize(A+f'img/{d}/{f}') for f in os.listdir(A+'img/'+d))//1024,'KB')
import sys
if 'pics' in sys.argv: # the painted sheets of the new world are written by p/tools/words.py; this old way only on request
    sheet('w',[str(i) for i in range(216)],360,300,4,3,80)
    art=json.load(open(A+'data/art.json'));o=sorted((f[:-5] for f in os.listdir(S+'g')),key=lambda x:[int(v) for v in re.findall(r'\d+',x)]);sheet('g',o,640,426,2,3,80)
    art['g']={k:(v if isinstance(v,int) else o.index(v)) for k,v in art['g'].items()};json.dump(art,open(A+'data/art.json','w'),ensure_ascii=False,separators=(',',':'))
# voices
D=json.load(open(A+'data/aud.json'))
if not any(re.fullmatch(r'v\d+',p) for p in D):
    order=[p for p in D if re.match(r'l_f\d',p)]+[p for p in D if re.match(r'l_h\d',p)]+[p for p in D if re.match(r'l_b\d',p)]+[p for p in D if p.startswith('l_') and not re.match(r'l_[fhb]\d',p)]+[p for p in D if p.startswith('y_')]+[p for p in D if not p.startswith(('l_','y_')) and p not in()]
    assert sorted(order)==sorted(D),set(D)^set(order)
    new={};cur=b'';lst=[];n=0;LIM=760_000
    def flush():
        global cur,lst,n
        if lst:open(A+f'audio/v{n}.mp3','wb').write(cur);new[f'v{n}']=lst;n+=1
        cur=b'';lst=[]
    group=lambda p:re.match(r'l_[fhb]|l_|y_|w|.',p).group(0)
    last=None
    for p in order:
        b=open(A+f'audio/{p}.mp3','rb').read()
        if lst and (len(cur)+len(b)>LIM or group(p)!=last):flush()
        for k,s,l in D[p]:lst.append([k,len(cur)+s,l])
        cur+=b;last=group(p)
    flush()
    for p in order:os.remove(A+f'audio/{p}.mp3')
    json.dump(new,open(A+'data/aud.json','w'),separators=(',',':'))
    print(len(new),'voice packs',sum(len(v) for v in new.values()),'clips',sorted((os.path.getsize(A+f'audio/{p}.mp3')//1024 for p in new),reverse=True)[:6])
print('files in all:',sum(len(f) for _,_,f in os.walk(A)))

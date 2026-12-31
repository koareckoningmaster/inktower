# celjoin.py: all frame lists into one file for the game, and the new pose sizes into art.json
import json,glob,os
G='/home/claude/g/';O={}
for f in sorted(glob.glob(G+'anim/out/*.json')):
    n=os.path.basename(f)[:-5];j=json.load(open(f));j.pop('src',None);n2=n.replace('hero_idle','hero')
    if os.path.exists(G+f'app/img/a/{n}.webp'):O[n]=j
json.dump(O,open(G+'app/data/anim.json','w'),separators=(',',':'));print(len(O),'moves',os.path.getsize(G+'app/data/anim.json')//1000,'KB')
A=json.load(open(G+'app/data/art.json'));P=json.load(open(G+'gpt/pose1.json'));A['pose']=P;json.dump(A,open(G+'app/data/art.json','w'),ensure_ascii=False,separators=(',',':'))

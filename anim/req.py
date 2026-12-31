# req.py file.json clip clip ...: writes the order list for the video service (prompts from clips.json, pictures from media.json)
import json,sys
sys.path.insert(0,'/home/claude/g/anim')
from need import hh
G='/home/claude/g/anim/';C={c['id']:c for c in json.load(open(G+'clips.json'))};M=json.load(open(G+'media.json'))
PRE="2D game character sprite animation on a flat green screen, hand drawn, strong poses, snappy timing. "
POST=" Locked camera in side view, no zoom, no camera movement, the character keeps the same size. Keep the exact drawing style of the picture in every frame: black ink engraving lines, bone white highlights, dark red cloth. The background is one perfectly flat solid green color in every frame: no shadow, no floor, no smoke, no light effects, no gradient, no other objects."
R=[]
SC={s['id']:s for s in json.load(open(G+'scenes.json'))}
for i,n in enumerate(sys.argv[2:]):
    if n in SC:
        c=SC[n];a=M[hh(G+f'start/{n}_a.png')]
        R.append({'index':i,'params':{'model':'wan2_7','duration':c['s'],'resolution':'720p','aspect_ratio':c['ar'],'prompt':c['act'],'medias':[{'value':a,'role':'start_image'}]+([{'value':a,'role':'end_image'}] if c['loop'] else [])}});continue
    c=C[n];a=M[hh(G+f'start/{n}_a.png')];b=M[hh(G+f'start/{n}_b.png')]
    R.append({'index':i,'params':{'model':'wan2_7','duration':c.get('s',3),'resolution':'720p','aspect_ratio':c.get('ar','4:3'),'prompt':PRE+c['act']+POST,'medias':[{'value':a,'role':'start_image'},{'value':b,'role':'end_image'}]}})
json.dump({'requests':R},open(sys.argv[1],'w'),ensure_ascii=False);print(len(R),'orders,',sum(r['params']['duration']*1.5 for r in R),'credits')

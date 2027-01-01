# order.py file.json name ...: the order list for the video service
import json,sys
G='/home/claude/g/live/';M=json.load(open(G+'media.json'));S={s['id']:s for s in json.load(open(G+'scenes.json'))};R=[]
for i,n in enumerate(sys.argv[2:]):
    c=S[n];a=M[n];R.append({'index':i,'params':{'model':'wan2_7','duration':c['s'],'resolution':'720p','aspect_ratio':c['ar'],'prompt':c['act'],'use_unlim':False,'medias':[{'value':a,'role':'start_image'}]+([{'value':a,'role':'end_image'}] if c['loop'] else [])}})
json.dump({'requests':R},open(sys.argv[1],'w'),ensure_ascii=False);print(len(R),sum(r['params']['duration']*1.5 for r in R),'credits')

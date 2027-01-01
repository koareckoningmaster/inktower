# clean.py out.json group=jobid,...: takes the painted black holes out of a finished twin
import sys,json
P="Edit the reference picture. Keep everything exactly as it is: the composition, every person, every face, every hand, every cable, the light, the colors and the painting style. Only repair the picture: the small pitch-black holes, black cut-out pieces and black shapes with thin red or cyan edges that lie scattered over it are gone, and the painting simply continues in their place as if they had never been there. Nothing else changes. No frame, no writing."
Q={'F':"Edit the reference picture. Keep everything exactly as it is. Only the small orange neon sign on the wall at the upper left is gone, there is only the dark wall. Nothing else changes."}
out={}
for g in sys.argv[2:]:
    k,l=g.split('=');out[k]=[{'index':n,'params':{'model':'seedream_5_5','resolution':'1.5k','use_unlim':False,'aspect_ratio':'3:2','prompt':Q.get(x.split(':')[1]) if ':' in x else P,'medias':[{'value':x.split(':')[0],'role':'image_references'}],'use_case':'edit'}} for n,x in enumerate(l.split(','))]
json.dump(out,open(sys.argv[1],'w'));print({k:len(v) for k,v in out.items()})

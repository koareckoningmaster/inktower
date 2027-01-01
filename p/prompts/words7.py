import re,json
S='6b9b5f65-e945-4f4b-a7df-e3a1c116f7b8';G='842d295f-6ff9-4e34-98d2-0a63f557e2f3'
P=("One sheet with %s, %s, divided only by thin, straight black gaps. Every picture is a small scene of its own%s\n"
"Painted exactly in the style of the two reference pictures: crisp, gritty digital painting with clear dark outlines and hard-edged light, the worn out Seoul of the near future after the great blackout: candles, lanterns, oil drums with fire, a few half lit neon signs without writing, patched cables, wet concrete, old apartment blocks, market stalls. Serious and calm in mood, but colorful: every picture has one strong color of light (teal, sodium orange, magenta, cold blue, acid green), and its main subject stands out clearly and brightly from the darker background, so that it can be understood at a glance even when it is as small as a stamp. The people are ordinary inhabitants of this Seoul of every age, Korean, in worn, layered, practical future street clothes. Nobody wears a skull mask or a long dark red coat.\n"
"The pictures are bare paintings without any captions: no titles, no labels, no words in the corners, no letters, no numbers, no signs with writing, no speech. Only what is described, drawn large in the middle of its picture. In reading order, line by line:\n%s")
def scenes(f):
    t=open(f,encoding='utf-8-sig').read();L=re.findall(r'^\s*\d+\)\s*(.+)$',t,re.M)
    fix=[(r'\bink brush\b','brush'),(r'\bin ink\b',''),(r'\bsmall red ribbon\b','small red ribbon'),(r'\btorn paper\b','torn paper')]
    for a,b in fix:L=[re.sub(a,b,x) for x in L]
    return L
W=[scenes(f'wd/w{i:02d}.txt') for i in range(1,19)];GR=[scenes(f'wd/g{i:02d}.txt') for i in range(1,14)]
print([len(x) for x in W],[len(x) for x in GR])
def q(n,L,grid,note,ratio):return {'index':n,'params':{'model':'seedream_5_5','resolution':'2k','use_unlim':False,'aspect_ratio':ratio,'prompt':P%grid+'' if 0 else P%(grid[0],grid[1],note,'\n'.join(f'{i+1}) {x}' for i,x in enumerate(L))),'medias':[{'value':v,'role':'image_references'} for v in (S,G)],'use_case':'illustration'}}
w=[q(i%9,L,(f'{len(L)} small pictures of exactly the same size','4 side by side and 3 rows'),' that shows one simple thing or one simple action.','3:2') for i,L in enumerate(W)]
g=[q(i,L,(f'{len(L)} pictures of exactly the same size','2 side by side and 2 rows'),'. Everyday life, several people may appear.','3:2') for i,L in enumerate(GR)]
json.dump({'w1':w[:9],'w2':w[9:],'g1':g[:7],'g2':[dict(x,index=i) for i,x in enumerate(g[7:])]},open('wd.json','w'));print(len(w),len(g),max(len(x['params']['prompt']) for x in w+g));print(w[0]['params']['prompt'][-1500:])

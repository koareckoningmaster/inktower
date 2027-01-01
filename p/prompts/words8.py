import re,json,sys
t=open('art1.js').read();STYLE=re.search(r'const STYLE=`(.*?)`;',t,re.S).group(1)
STYLE=STYLE.replace('STYLE (the same for every image in this set): ','STYLE: ')
A='5a206698-8509-4139-9d90-be1ef79e4bd7';B='d90fa438-97da-4369-b26e-3e028e7c8754';C='6b9b5f65-e945-4f4b-a7df-e3a1c116f7b8'
def P(L,what):return (STYLE+"\n\nTHIS IMAGE: One sheet with "+what+", each of them a painting of its own, divided only by one straight thin black gap between them.\n"
"They are the work of the same hand that painted the reference pictures: take the way of painting from them exactly, and none of their contents. That hand is rough and grim: dry, opaque gouache with visible bristle strokes, flat hard-edged planes of light and shadow, broken dark contours, scratched grain, big areas that sink into shadow, backgrounds that are only a few broad strokes of murky color.\n"
"The people are grown-up Koreans of every age who have had a hard life: realistic proportions, weathered skin, small tired eyes, unshaven or lined faces, mostly turned away, in profile or half in shadow, in worn, layered, patched work and street clothes of a poor future. Never a smooth young doll face, never big shiny eyes, never a cute child, never soft glowing skin, never clean airbrushed shading, never the look of an animated film or of a comic for teenagers. Nobody wears a skull mask or a long dark red coat.\n"
"Each painting shows one simple idea so clearly that it is understood at a glance: the main thing large in the middle, caught by the light, everything else dark and simple. No captions, no titles, no labels, no letters, no numbers, no speech bubbles unless they are asked for.\n"
"In reading order:\n"+'\n'.join(f'{i+1}) {x}' for i,x in enumerate(L)))
W=[x.strip() for f in 'abc' for x in open(f'w8{f}.txt') if x.strip()];G=[x.strip() for x in open('g8.txt') if x.strip()];print(len(W),len(G))
assert len(W)==216 and len(G)==50
def q(n,L,ar):return {'index':n,'params':{'model':'seedream_5_5','resolution':'1.5k','use_unlim':False,'aspect_ratio':ar,'prompt':P(L,f'{len(L)} pictures of exactly the same size, 2 side by side and {len(L)//2} rows' if len(L)==4 else f'{len(L)} pictures of exactly the same size side by side'),'medias':[{'value':v,'role':'image_references'} for v in (A,B,C)],'use_case':'illustration'}}
S=[q(i,W[i*4:i*4+4],'4:3') for i in range(54)];H=[q(i,G[i*4:i*4+4],'3:2') for i in range(13)]
json.dump({'w':S,'g':H},open('w8.json','w'));print(len(S),len(H),max(len(x['params']['prompt']) for x in S+H))
def pick(name,L):json.dump([dict(x,index=i) for i,x in enumerate(L)],open(name,'w'))
pick('w8_test.json',[S[12],S[30],S[20]])

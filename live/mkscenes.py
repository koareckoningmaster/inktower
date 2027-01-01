# mkscenes.py: living paintings of the new world. Cuts the stills to the video format -> start/, orders -> scenes.json
# box = which part of the painting the film covers: x0,y0,x1,y1 (0..1). Wide stills are 3:2, tall ones 2:3
import json,sys
from PIL import Image
G='/home/claude/g/';STYLE=' The camera does not move at all, no zoom, and nothing else changes. Keep the exact painting style in every frame: visible brush strokes, muted dark colors, the same light.'
LOOP=' The movement is calm and even, and the last picture is the same as the first, so that it can repeat forever.'
A=dict(
 style_key='A living painting. A hooded figure in a long torn dark red coat stands at the edge of a rooftop at night and looks over a dark ruined city. The torn coat waves in a strong wind, loose cables at the edge sway, teal fog drifts slowly between the buildings, the few red neon signs flicker weakly, tiny fires glow in the streets, the purple light on the far radio tower pulses slowly.',
 sc_shop='A living painting. A hooded trader wrapped in a silver rain cape sits on the ground in front of a stall full of small coloured glass lamps, the face is hidden in the dark. The trader breathes slowly, tilts the head a little and lifts one hand slightly, the coloured lamps swing softly and flicker, thin rain falls, the wet ground glitters.',
 sc_rest='A living painting. A fire burns in a rusty oil drum under an orange tarpaulin on a rooftop at night. The flames lick and flicker, sparks rise, the hanging pot swings a little, the tarpaulin and the red coat on the chair move in the night wind, the firelight dances on the floor, single windows of the far city glimmer. Nobody is there.',
 sc_chest='A dark painted scene: a heavy black equipment case with silver edges stands in an old storeroom. The case trembles twice, the two latches snap open, the heavy lid swings up and back and stays wide open. Warm golden light pours out of the inside, dust and small sparks fly up out of it and float down. Then the light becomes calm and steady and the case stays open. The red neon tube on the wall flickers. The room itself does not change.',
 sp_mountain='A living painting. An old man with long white hair and a white beard sits on the rocks beside a sleeping orange cat in front of an abandoned cable car. He breathes slowly and strokes the cat softly with one hand, his hair and beard move a little in the wind, the cat breathes, the string of small lamps sways and flickers, fog flows slowly past.',
 sp_samsin='A living painting. An old grandmother with white hair sits among blankets in an old train car and knits. She smiles, breathes softly, her hands knit slowly, the red thread moves, the little socks and paper tags that hang on red threads sway gently, the candle flames flicker.',
 sp_dragonking='A living painting. An old diver with a white moustache in a heavy dark red diving suit sits on a bench in a flooded hall and holds his brass helmet. He breathes slowly and blinks once, fish swim slowly past behind the broken wall, light ripples move over the walls, small rings spread on the dark water, a few small bubbles rise.',
 sc_victory='A living painting. A hooded figure in a torn dark red coat stands on top of a steel mast and looks at the dawn over the city. The coat waves in the wind, the orange sky grows a little brighter and softer again, thin mist drifts between the hills, the small lights in the streets glimmer.',
 sc_defeat='A living painting. A broken white bone mask, a strip of dark red cloth and a small glass tube with a weak red light lie in a puddle on a dark street. Rain drops fall one by one and make rings in the water, the red light in the tube pulses weakly, the strip of cloth moves a little in the water, dark reflections tremble.')
#       picture: file, wide (format, centre), tall centre
P=dict(style_key=('sv_title','16:9',.30,.5),sc_shop=('sv_shop','4:3',1,.5),sc_rest=('sv_rest','4:3',1,.6),sc_chest=('sv_chest','4:3',.7,.55),sp_mountain=('sv_mountain','4:3',.2,.3),sp_samsin=('sv_samsin','4:3',0,.4),sp_dragonking=('sv_dragon','4:3',0,.5),sc_victory=('sv_victory','4:3',.3,.4),sc_defeat=('sv_defeat','4:3',.8,.5))
SZ={'4:3':(1104,832),'16:9':(1280,720),'9:16':(720,1280)}
def box(ar,c):
    W,H=SZ[ar];a=W/H
    if ar=='9:16':w=a*1.5;x=(1-w)*c;return [round(x,4),0,round(x+w,4),1]
    if a<1.5:w=a/1.5;x=(1-w)*c;return [round(x,4),0,round(x+w,4),1]
    h=1.5/a;y=(1-h)*c;return [0,round(y,4),1,round(y+h,4)]
if __name__=='__main__':
    O=[]
    for k,(f,ar,c,t) in P.items():
        for pic,n,r,ce in ((k,f,ar,c),(k+'_tall',f+'_tall','9:16',t)):
            b=box(r,ce);im=Image.open(G+f'app/img/bg/{pic}.webp').convert('RGB');W,H=im.size
            im.crop((round(b[0]*W),round(b[1]*H),round(b[2]*W),round(b[3]*H))).resize(SZ[r],Image.LANCZOS).save(G+f'live/start/{n}_a.png')
            lo=int(k!='sc_chest');O.append(dict(id=n,pic=pic,ar=r,box=b,loop=lo,s=5 if lo else 3,act=A[k]+(LOOP if lo else '')+STYLE))
    json.dump(O,open(G+'live/scenes.json','w'),indent=0);print(len(O),sum(o['s']*1.5 for o in O),'credits',[(o['id'],o['box']) for o in O][:4])

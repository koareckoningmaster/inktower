# mkscenes.py: living paintings. Cuts the still to the video format, writes start pictures and orders (scenes.json).
# box = which part of the 1536x1024 painting the video covers: x0,y0,x1,y1 (0..1)
import json
from PIL import Image
G='/home/claude/g/'
STYLE=' The camera does not move at all and nothing else changes. Keep the exact painting style in every frame: dark oil and ink brush strokes, black, bone white and deep red.'
LOOP=' The movement is calm and even, and the last picture is the same as the first, so that it can repeat forever.'
S=[
 dict(id='sv_chest',pic='sc_chest',ar='4:3',cx=.53,s=3,loop=0,act='A dark painted scene: a black lacquer treasure chest with mother-of-pearl cranes stands in an old storeroom. The chest trembles twice, the iron latch snaps open, the heavy lid swings up and back and stays wide open. Warm golden light pours out of the inside, sheets of old paper and black ink drops burst up out of it and float down. Then the light becomes calm and steady and the chest stays open. The room itself does not change.'),
 dict(id='sv_rest',pic='sc_rest',ar='4:3',cx=.56,s=5,loop=1,act='A living painting of a camp in an old wooden pavilion at night. The small camp fire burns and flickers, sparks rise, thin smoke curls up, the torn paper strips on the red pillars wave gently in the night wind, the red ribbon on the hat flutters, the firelight dances on the stone floor.'),
 dict(id='sv_shop',pic='sc_shop',ar='4:3',cx=1,s=5,loop=1,act='A living painting of a travelling peddler with a wide straw hat who sits on the ground behind his patchwork cloth, his face in the dark. He breathes slowly and tilts his head a little, the two paper lanterns swing softly and their light flickers, the torn strips and red ribbons wave in the wind, dark mist drifts behind him.'),
 dict(id='sv_title',pic='style_key',ar='16:9',cy=.35,s=5,loop=1,act='A living painting. The wandering swordsman in a tall black hat stands on a rock and looks up at the dark tower. His torn cape, the red ribbon and the dry grass wave in a strong wind, torn strips of paper stream through the air, the red clouds roll slowly behind the tower, the black water glitters.'),
 dict(id='sv_victory',pic='sc_victory',ar='16:9',cy=.9,s=5,loop=1,act='A living painting. The swordsman in a tall black hat stands on the ruins and looks at the sunrise over the hills. His cape and red ribbon wave in the wind, sheets of paper fly past, white mist drifts slowly through the valleys, the morning light grows and fades softly.'),
 dict(id='sv_defeat',pic='sc_defeat',ar='4:3',cx=.55,s=5,loop=1,act='A living painting. A torn black hat floats on dark water and rocks slowly. Rings of ripples spread out from it and from the wooden block, the long red ribbon drifts on the water, ink drops fall from the brim one by one.'),
 dict(id='sv_title_tall',pic='style_key_tall',ar='9:16',cx=.3,s=5,loop=1,act='A living painting. The wandering swordsman in a tall black hat looks up at the dark tower. His torn cape, the red ribbon and the dry grass wave in a strong wind, torn strips of paper stream through the air, the red clouds roll slowly behind the tower.'),
 dict(id='sv_mountain',pic='sp_mountain',ar='4:3',cx=0,s=5,loop=1,act='A living painting of a kind old Korean mountain spirit with a long white beard who sits on a rock beside a calm tiger. He breathes slowly, his hand strokes the head of the tiger softly, his long beard and wide sleeves move a little in the wind, the tiger breathes and slowly blinks once, the red leaves sway, thin white mist flows over the rocks, and small ripples glitter on the dark water under the two axes. The two axes hang still in the air.'),
 dict(id='sv_samsin',pic='sp_samsin',ar='4:3',cx=0,s=5,loop=1,act='A living painting of a kind old Korean grandmother spirit in white clothes who smiles and holds many long red threads in her hands. She breathes softly and blinks slowly once, her raised hand draws the threads gently, all the red threads float and wave slowly in the air, loose strands of her grey hair and the torn white strips of cloth drift.'),
 dict(id='sv_dragon',pic='sp_dragonking',ar='4:3',cx=0,s=5,loop=1,act='A living painting under deep dark water. The dragon king with red coral antlers and a red robe sits on his throne. His white mane and his long whiskers drift slowly in the current, he breathes calmly and slowly blinks once, small air bubbles rise, the seaweed and the torn strips of cloth wave, pale light from above glitters on his scales.'),
]
SZ={'4:3':(1104,832),'16:9':(1280,720),'9:16':(720,1280)}
def box(s):
    W,H=SZ[s['ar']];a=W/H
    if s['ar']=='9:16':w=a/(2/3);x=(1-w)*s.get('cx',.5);return [round(x,4),0,round(x+w,4),1]
    if a<1.5:w=a/1.5;x=(1-w)*s.get('cx',.5);return [round(x,4),0,round(x+w,4),1]
    h=1.5/a;y=(1-h)*s.get('cy',.5);return [0,round(y,4),1,round(y+h,4)]
if __name__=='__main__':
    O=[]
    for s in S:
        b=box(s);im=Image.open(G+f"gpt/src/{s['pic']}.png").convert('RGB');W,H=im.size
        im.crop((round(b[0]*W),round(b[1]*H),round(b[2]*W),round(b[3]*H))).resize(SZ[s['ar']],Image.LANCZOS).save(G+f"anim/start/{s['id']}_a.png")
        O.append({**s,'box':b,'act':s['act']+(LOOP if s['loop'] else '')+STYLE})
    json.dump(O,open(G+'anim/scenes.json','w'),indent=0);print([(o['id'],o['box']) for o in O],sum(o['s']*1.5 for o in O))

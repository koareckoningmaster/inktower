# anim.py out.json group=id:sheet,... : key drawings, six in a grid, painted from the finished figure
import sys,json
from cast2 import *
ids={}
for l in open('ids.txt'):
    a=l.split()
    if len(a)==2:ids[a[0]]=a[1]
HEAD=("Key drawings for the animation of a 2D game. The same character as in the reference picture is painted six times in one picture, in an even grid of 3 columns and 2 rows with wide empty space between the drawings, so that nothing touches or overlaps. Every drawing shows exactly the same character: the same face, body, clothes, colors, weapon and crisp painting style as in the reference picture, always the complete body from head to feet and the complete weapon, always at exactly the same size, always seen from the same side and facing LEFT, always with the feet on the same ground line in its row. Natural anatomy, strong, clear, dynamic poses with real weight. Transparent background, no ground, no shadow, no motion lines, no effects, no numbers, no text, no frames. In reading order: ")
SH={}
SH['en_egg:atk']="1) she stands ready, exactly as in the reference picture; 2) she winds up: the whole body twists back to the right, the axe raised high behind her head with both hands, the weight on the back foot; 3) the blow: a big step forward to the left, the axe swings down in front of her, arms stretched, hair and skirt flying back; 4) the hit: a deep, low lunge to the left, the axe head has come down in front of her near the ground, the body bent far forward; 5) she pulls the axe back up and straightens her back, still in a wide stance; 6) almost upright again, the axe on its way back to the shoulder."
def sheet(k):
    i=k.split(':')[0];return {'model':'seedream_5_5','resolution':'2k','background':'transparent','use_unlim':False,'aspect_ratio':'3:2','prompt':HEAD+SH[k],'medias':[{'value':ids['real/'+i],'role':'image_references'}],'use_case':'characters'}
if __name__=='__main__':
    out={}
    for g in sys.argv[2:]:
        k,l=g.split('=');out[k]=[{'index':n,'params':sheet(x)} for n,x in enumerate(l.split(','))]
    json.dump(out,open(sys.argv[1],'w'));print({k:len(v) for k,v in out.items()})

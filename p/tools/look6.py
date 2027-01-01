# look6.py out.jpg cols file... : key drawing sheets on gray, several in one picture
import sys
from PIL import Image
o,c=sys.argv[1],int(sys.argv[2]);F=sys.argv[3:];W=1920//c;H=W*2//3;R=-(-len(F)//c);O=Image.new('RGB',(W*c,H*R),(0,0,0))
for i,f in enumerate(F):
    im=Image.open('/home/claude/g/p/raw/anim/'+f+'.png').convert('RGBA');g=Image.new('RGBA',im.size,((74,88,96,255),(100,108,112,255))[i%2]);g.alpha_composite(im);O.paste(g.convert('RGB').resize((W-2,H-2),Image.LANCZOS),((i%c)*W,(i//c)*H))
O.save(o,quality=88);print(O.size)

import sys
from PIL import Image,ImageDraw
out,W,cols=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);F=sys.argv[4:];ims=[Image.open('/home/claude/mov/scan/'+f+'.jpg').convert('RGB') for f in F];ims=[i.resize((W,round(i.height*W/i.width)),Image.LANCZOS) for i in ims];h=max(i.height for i in ims);S=Image.new('RGB',(cols*(W+4),-(-len(ims)//cols)*(h+4)),(90,90,20))
for k,i in enumerate(ims):S.paste(i,((k%cols)*(W+4),(k//cols)*(h+4)));ImageDraw.Draw(S).text(((k%cols)*(W+4)+4,(k//cols)*(h+4)+2),F[k],fill=(255,255,0))
S.save(out,quality=88);print(S.size)

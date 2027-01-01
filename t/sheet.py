# sheet.py out.jpg cols width names... : contact sheet of pictures
import sys
from PIL import Image,ImageDraw
out,cols,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);L=[]
for n in sys.argv[4:]:
    try:i=Image.open(n if '.' in n else n+'.png').convert('RGB')
    except Exception as e:print(n,e);continue
    i=i.resize((w,round(i.height*w/i.width)),Image.LANCZOS);ImageDraw.Draw(i).text((4,2),n[-24:],fill=(255,240,90));L.append(i)
h=max(i.height for i in L);r=-(-len(L)//cols);S=Image.new('RGB',(cols*(w+6),r*(h+6)),(200,60,60))
for k,i in enumerate(L):S.paste(i,((k%cols)*(w+6),(k//cols)*(h+6)))
S.save(out,quality=86);print(S.size)

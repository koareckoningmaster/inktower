# view.py out.jpg cellw cellh cols file...  : cut-out figures on two backgrounds at the same time (dark left half, light right half) so edges can be judged
import sys
from PIL import Image,ImageDraw
out,cw,ch,cols=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]);F=sys.argv[5:];rows=(len(F)+cols-1)//cols
S=Image.new('RGB',(cw*cols,ch*rows),(40,52,58));d=ImageDraw.Draw(S)
for n,f in enumerate(F):
    x,y=(n%cols)*cw,(n//cols)*ch;d.rectangle([x,y,x+cw-3,y+ch-3],fill=(58,86,90) if (n+n//cols)%2 else (126,134,138));im=Image.open(f).convert('RGBA');im.thumbnail((cw-6,ch-22),Image.LANCZOS);S.paste(im,(x+(cw-im.width)//2,y+18+(ch-22-im.height)//2),im);d.text((x+5,y+3),f.split('/')[-1][:-4],fill=(255,255,255))
S.save(out,quality=90);print(S.size)

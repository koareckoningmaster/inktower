# lay.py out.jpg cw ch cols file... : trimmed cut-outs standing on one line
import sys;sys.path.insert(0,'/home/claude/g/p')
from trim import trim
from PIL import Image,ImageDraw
out,cw,ch,cols=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]);N=sys.argv[5:];rows=(len(N)+cols-1)//cols;S=Image.new('RGB',(cw*cols,ch*rows),(40,52,58));d=ImageDraw.Draw(S)
for n,f in enumerate(N):
    x,y=n%cols*cw,n//cols*ch;d.rectangle([x,y,x+cw-3,y+ch-3],fill=(46,66,72) if (n+n//cols)%2 else (112,120,124));im=trim(Image.open(f).convert('RGBA'));im.thumbnail((cw-12,ch-26),Image.LANCZOS);S.paste(im,(x+(cw-im.width)//2,y+ch-6-im.height),im);d.text((x+5,y+3),'/'.join(f.split('/')[-2:])[:-4],fill=(255,255,255))
S.save(out,quality=90);print(S.size)

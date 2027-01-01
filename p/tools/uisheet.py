# uisheet.py out.jpg W H name,name,... name,... : rows of installed interface pieces on a mid gray, each row H high
import sys
from PIL import Image,ImageDraw
out,W,H=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);R=[]
for r in sys.argv[4:]:
    L=[]
    for n in r.split(','):
        im=Image.open(f'/home/claude/g/app/img/ui/{n}.webp').convert('RGBA');L.append((n,im))
    t=sum(i.width/i.height for _,i in L);h=min(H,int((W-8*(len(L)+1))/t));R.append((h,[(n,i.resize((max(1,int(h*i.width/i.height)),h),Image.LANCZOS)) for n,i in L]))
S=Image.new('RGB',(W,sum(h+20 for h,_ in R)+6),(84,92,104));d=ImageDraw.Draw(S);y=4
for h,L in R:
    x=8
    for n,i in L:S.paste(i,(x,y),i);d.text((x,y+h+3),n,fill=(255,255,255));x+=i.width+8
    y+=h+20
S.save(out,quality=88);print(S.size)

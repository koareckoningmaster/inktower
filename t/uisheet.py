import sys
from PIL import Image,ImageDraw
L=sys.argv[2:];C=8;w,h=244,150;R=-(-len(L)//C);S=Image.new('RGB',(C*w,R*h),(98,90,104));D=ImageDraw.Draw(S)
for i,n in enumerate(L):
    im=Image.open('/home/claude/g/app/img/ui/'+n+'.webp').convert('RGBA');z=im.size;im.thumbnail((w-8,h-20));S.paste(im.convert('RGB'),((i%C)*w+4,(i//C)*h+16),im);D.text(((i%C)*w+4,(i//C)*h+2),f'{n} {z}',fill=(255,255,90))
S.save(sys.argv[1],quality=88)

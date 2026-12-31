import sys,glob
from PIL import Image,ImageDraw
out=sys.argv[1];cols=int(sys.argv[2]);w=int(sys.argv[3]);fs=sys.argv[4:]
ims=[]
for f in fs:
    im=Image.open(f).convert('RGBA');bg=Image.new('RGBA',im.size,(120,120,124,255));bg.alpha_composite(im);r=w/im.size[0];ims.append((bg.convert('RGB').resize((w,int(im.size[1]*r))),f.split('/')[-1][:-4],im.size,im.getpixel((3,3))))
h=max(i[0].size[1] for i in ims);rows=(len(ims)+cols-1)//cols;S=Image.new('RGB',(cols*w,rows*h))
d=ImageDraw.Draw(S)
for i,(im,n,sz,px) in enumerate(ims):
    x,y=(i%cols)*w,(i//cols)*h;S.paste(im,(x,y));d.text((x+4,y+3),f'{n} {sz} {px}',fill=(255,40,40))
S.save(out,quality=84);print(S.size)

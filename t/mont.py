import sys
from PIL import Image,ImageDraw
# mont.py out cols width files...
out,cols,W=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);F=sys.argv[4:]
im=[Image.open(f).convert('RGB') for f in F];H=int(im[0].height*W/im[0].width)
sh=Image.new('RGB',(W*cols+4*(cols-1),(H+4)*((len(im)+cols-1)//cols)))
for i,x in enumerate(im):
    t=x.resize((W,int(x.height*W/x.width)),Image.LANCZOS);sh.paste(t,((i%cols)*(W+4),(i//cols)*(H+4)))
sh.save(out,quality=88)

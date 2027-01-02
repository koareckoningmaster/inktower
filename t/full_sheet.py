import sys,glob
from PIL import Image,ImageDraw
n,a,b,st,cw,cols=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6]);O=f'/home/claude/mov/{n}/'
T=[];t=a
while t<b:T.append(t);t+=st
h=round(cw*9/16);R=(len(T)+cols-1)//cols;W=Image.new('RGB',(cols*cw,R*(h+13)));d=ImageDraw.Draw(W)
for i,t in enumerate(T):
    try:im=Image.open(f'{O}{int(t*30)+1:05d}.jpg')
    except Exception:break
    x,y=(i%cols)*cw,(i//cols)*(h+13);W.paste(im.resize((cw-2,h)),(x,y));d.text((x+3,y+h),f'{t:.2f}',fill='white')
W.save('/tmp/fs.jpg',quality=82);print(W.size)

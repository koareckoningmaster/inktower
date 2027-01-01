# look.py name from-ms to-ms step-frames cols width out.jpg [x0,y0,x1,y1 as parts of 1] : contact sheet of a filmed scene
import sys,json,glob
from PIL import Image,ImageDraw
n,a,b,st,cols,W,out=sys.argv[1:8];a,b,st,cols,W=float(a),float(b),int(st),int(cols),int(W);cr=[float(v) for v in sys.argv[8].split(',')] if len(sys.argv)>8 else [0,0,1,1]
D=f'/home/claude/mov/{n}/';J=json.load(open(D+'log.json'));fps=J['fps'];F=[i for i in range(1,len(glob.glob(D+'*.jpg'))+1) if a<=i*1000/fps<=b][::st];ims=[]
for i in F:
    im=Image.open(D+f'{i:05d}.jpg').convert('RGB');w,h=im.size;im=im.crop((int(w*cr[0]),int(h*cr[1]),int(w*cr[2]),int(h*cr[3])));H=round(im.height*W/im.width);im=im.resize((W,H),Image.LANCZOS);d=ImageDraw.Draw(im);t=i*1000/fps;ev=[' '.join(str(x) for x in e[1:3] if x is not None) for e in J['log'] if t-st*1000/fps<e[0]<=t+.5]
    d.rectangle((0,0,40,11),fill=(0,0,0));d.text((2,0),f'{t:.0f}',fill=(255,255,80));d.text((44,0),'; '.join(ev)[:int(W/6)-7],fill=(120,255,160));ims.append(im)
R=-(-len(ims)//cols);S=Image.new('RGB',(cols*(W+2),R*(H+2)))
for k,im in enumerate(ims):S.paste(im,((k%cols)*(W+2),(k//cols)*(H+2)))
S.save(out,quality=88);print(S.size,len(ims))

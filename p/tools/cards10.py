# cards10.py : numbered cards of the ten last forms: the painting large, beside it the same monster in the real fight; and one sheet with all of them
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from scipy import ndimage as nd
R='/home/claude/g/p/raw/mirror/';O='/home/claude/out10/'
import os;os.makedirs(O,exist_ok=True)
F=lambda s:ImageFont.truetype('/home/claude/g/p/fonts/DoHyeon.ttf',s) if os.path.exists('/home/claude/g/p/fonts/DoHyeon.ttf') else None
L=[('last1','The Maw'),('o_organ2','The Choir'),('o_head','The Walking Head'),('o_hollow','The Ribcage'),('o_angel2','The Angel of Arms'),('o_husk','The Husk'),('o_wave2','The Avalanche'),('o_arms','The Cage of Arms'),('o_tower2','The Tower'),('o_mosaic','The Screen Giant')]
plate=Image.open('/tmp/plate_pc.png').convert('RGBA');K=1.5
def cut(n):
    im=Image.open(R+n+'.png').convert('RGBA');a=np.asarray(im).copy();al=a[...,3].astype('float32')/255;big=nd.binary_dilation(al>.5,iterations=3);lab,k=nd.label(big);sz=nd.sum(np.ones_like(lab),lab,range(1,k+1));keep=np.isin(lab,[i+1 for i,s in enumerate(sz) if s>sz.max()*.0009]);al=np.where(keep|(al<.5),al,0);al=np.where(al<.04,0,al);a[...,3]=(al*255).astype('uint8');ys,xs=np.where(al>.3);return Image.fromarray(a).crop((max(0,xs.min()-8),max(0,ys.min()-8),xs.max()+9,ys.max()+9))
def fight(im):
    P=plate.copy();h=455*K;w=im.width*h/im.height
    if w>560*K:w=560*K;h=im.height*w/im.width
    m=im.resize((round(w),round(h)),Image.LANCZOS);x=round(min(1264*K-w/2,1590*K-w));y=round(566*K-h);s=Image.new('RGBA',P.size,(0,0,0,0));ImageDraw.Draw(s).ellipse((x+w*.06,y+h-34*K,x+w*.96,y+h+16*K),fill=(0,0,0,190));P.alpha_composite(s.filter(ImageFilter.GaussianBlur(14*K)));P.alpha_composite(m,(x,y));return P
font=None
for p in ('/home/claude/g/fonts/src/DoHyeon-Regular.ttf','/home/claude/g/fonts/DoHyeon-Regular.ttf'):
    if os.path.exists(p):font=p
if not font:
    import subprocess;c=subprocess.run("find /home/claude/g /usr/share/fonts -iname '*dohyeon*.ttf' -o -iname '*DoHyeon*.otf' | head -1; find /usr/share/fonts -iname '*bold*.ttf' | head -1",shell=True,capture_output=True,text=True).stdout.split();font=c[0]
T=lambda s:ImageFont.truetype(font,s);print(font)
BG=(30,27,38)
def label(d,x,y,i,n,s):
    d.text((x,y),str(i),font=T(s),fill=(255,82,70));w=d.textlength(str(i),font=T(s));d.text((x+w+s*.35,y+s*.33),n,font=T(round(s*.6)),fill=(236,230,238))
S=Image.new('RGB',(2500,1130),BG);sd=ImageDraw.Draw(S)
for i,(f,n) in enumerate(L):
    im=cut(f);C=Image.new('RGBA',(1900,1060),BG+(255,));g=Image.new('L',(1900,1060),0);ImageDraw.Draw(g).ellipse((40,60,980,1120),fill=70);C.paste(Image.new('RGBA',C.size,(96,74,140,255)),(0,0),g.filter(ImageFilter.GaussianBlur(150)))
    b=im.copy();b.thumbnail((960,960));C.alpha_composite(b,(20+(960-b.width)//2,90+(960-b.height)//2));q=fight(im);q1=q.crop((round(0*K),round(60*K),round(1600*K),round(640*K)));q1=q1.resize((880,round(880*q1.height/q1.width)),Image.LANCZOS);C.alpha_composite(q1,(1005,120));z=q.crop((round(960*K),round(70*K),round(1600*K),round(640*K)));z=z.resize((560,round(560*z.height/z.width)),Image.LANCZOS);C.alpha_composite(z,(1005+160,120+q1.height+24));d=ImageDraw.Draw(C);label(d,34,22,i+1,n,76);C.convert('RGB').save(O+f'{i+1:02d} {n}.jpg',quality=90)
    t=im.copy();t.thumbnail((470,450));cx=i%5*500;cy=i//5*565;S.paste(t,(cx+(500-t.width)//2,cy+90+(450-t.height)),t);label(sd,cx+20,cy+16,i+1,n,62)
S.save(O+'00 All ten.jpg',quality=90);print(sorted(os.listdir(O)))

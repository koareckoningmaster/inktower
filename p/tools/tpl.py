# tpl.py : flat gray layout guides (my own drawings), so that every interface part is painted exactly where the game needs it
from PIL import Image,ImageDraw
G=(150,154,160);D=(70,74,80);W=(255,255,255)
def new(w,h):im=Image.new('RGB',(w,h),W);return im,ImageDraw.Draw(im)
def card():
    w,h=1248,1872;im,d=new(w,h);e=w/20.8;x0=(w-20*e)/2;y0=(h-30*e)/2;R=lambda a,b,c,f:(x0+a*e,y0+b*e,x0+c*e,y0+f*e)
    d.rounded_rectangle(R(0,0,20,30),1*e,fill=G);d.rounded_rectangle(R(.95,.95,19.05,14.1),.35*e,fill=W);d.rounded_rectangle(R(.2,13.9,19.8,16.35),.4*e,fill=(196,198,202));d.rounded_rectangle(R(1.1,16.8,18.9,28.9),.5*e,fill=D);im.save('card.png')
def rows(name,n,w,h,bw,bh,slot=0,arrow=0):
    im,d=new(w,h)
    for i in range(n):
        cy=h*(i+.5)/n;x0=(w-bw)/2;x1=x0+bw;y0=cy-bh/2;y1=cy+bh/2
        if arrow:d.polygon([(x0,y0),(x1-bh*.62,y0),(x1,cy),(x1-bh*.62,y1),(x0,y1)],fill=G);d.rectangle((x0+bh*.25,y0+bh*.2,x1-bh*.7,y1-bh*.26),fill=D)
        elif slot:c=bh*1.1;d.rectangle((x0,y0,x1,y1),fill=G);d.rectangle((x0+c,y0+bh*.24,x1-c,y1-bh*.24),fill=W)
        else:d.rounded_rectangle((x0,y0,x1,y1),bh*.12,fill=G);d.rectangle((x0+bh*.3,y0+bh*.16,x1-bh*.3,y1-bh*.22),fill=D)
    im.save(name+'.png')
def grid(name,w,h,c,r,shape,k=.82):
    im,d=new(w,h);cw,ch=w/c,h/r
    for i in range(c*r):
        x=(i%c+.5)*cw;y=(i//c+.5)*ch
        if shape=='round':s=min(cw,ch)*k/2;d.ellipse((x-s,y-s,x+s,y+s),fill=G);q=s*.66;d.ellipse((x-q,y-q,x+q,y+q),fill=D)
        elif shape=='card':hh=ch*k;ww=hh*2/3;d.rounded_rectangle((x-ww/2,y-hh/2,x+ww/2,y+hh/2),ww*.05,fill=G)
        else:s=min(cw,ch)*k/2;d.rounded_rectangle((x-s,y-s,x+s,y+s),s*.08,fill=G);q=s*.86;d.rectangle((x-q,y-q,x+q,y+q),fill=D)
    im.save(name+'.png')
def panel(name,w,h,m,inner):
    im,d=new(w,h);p=w*.03;d.rounded_rectangle((p,p,w-p,h-p),w*.012,fill=G);d.rectangle((p+m,p+m,w-p-m,h-p-m),fill=inner);im.save(name+'.png')
card();rows('bar4',4,2496,1664,2300,170,slot=1);rows('arrow4',4,2496,1664,1500,330,arrow=1);rows('top3',3,2496,1664,2400,190);rows('btn5',5,2496,1664,1560,240);rows('row4',4,2496,1664,1900,330);rows('ban4',4,2496,1664,2300,330)
grid('cell4',2048,2048,2,2,'round');grid('back3',2496,1664,3,1,'card',.9);grid('tile4',2048,2048,2,2,'sq',.86);panel('panel',2496,1664,120,(236,232,222));panel('paneld',2496,1664,110,D)

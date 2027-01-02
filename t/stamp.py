# stamp.py in.mp4 wav name number title subtitle out.mp4 : a title card in front (1.3 s), a small number in the corner
import sys,os,subprocess,glob
from PIL import Image,ImageDraw,ImageFont
name,no,title,sub=sys.argv[1:5];D=f'/home/claude/mov/{name}/';W,H=1600,900
F=lambda n,s:ImageFont.truetype(f'/home/claude/g/app/font/{n}.woff2',s)
def badge():
    im=Image.new('RGBA',(W,H));d=ImageDraw.Draw(im);f=F('dohyeon',56);y=H-96;x=W-96
    d.rectangle([x,y,x+70,y+70],fill=(207,46,42,235));d.text((x+35,y+37),no,font=f,fill=(255,244,238,255),anchor='mm');return im
def card():
    bg=Image.open(sorted(glob.glob(D+'*.jpg'))[2]).convert('RGB').resize((W,H));bg=Image.blend(bg,Image.new('RGB',(W,H),(6,8,12)),.86);d=ImageDraw.Draw(bg);r=Image.new('RGBA',(W,H));q=ImageDraw.Draw(r)
    for dx,c in((-9,(0,214,230,150)),(9,(255,40,52,170)),(0,(255,246,240,255))):l=Image.new('RGBA',(W,H));ImageDraw.Draw(l).text((W/2+dx,H/2-110),no,font=F('dohyeon',330),fill=c,anchor='mm');r=Image.alpha_composite(r,l)
    q=ImageDraw.Draw(r);q.text((W/2,H/2+120),title,font=F('dohyeon',84),fill=(255,255,255,255),anchor='mm');q.text((W/2,H/2+200),sub,font=F('plex400',34),fill=(190,204,208,255),anchor='mm');bg.paste(r,(0,0),r);return bg
badge().save(f'/tmp/{name}_badge.png');card().save(f'/tmp/{name}_card.png')

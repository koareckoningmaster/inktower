# gshow_cut.py : numbers on every clip, one film and one page with all pictures
import json,os,subprocess,sys
import numpy as np
from PIL import Image,ImageDraw,ImageFont
O='/home/claude/mov/gs2/';F='/home/claude/g/fonts/';W,H,FPS=1280,720,24
def font(names,s):
    return ImageFont.truetype('/home/claude/g/app/font/'+('dohyeon' if 'Hyeon' in names[0] else 'plex600')+'.woff2',s)
    for n in names:
        if os.path.exists(F+n):return ImageFont.truetype(F+n,s)
    return ImageFont.load_default(s)
B=lambda s:font(['DoHyeon-Regular.ttf','dohyeon.ttf','IBMPlexSansKR-SemiBold.ttf'],s);T=lambda s:font(['IBMPlexSansKR-Medium.ttf','IBMPlexSansKR-Regular.ttf','IBMPlexSansKR-SemiBold.ttf','DoHyeon-Regular.ttf'],s)
SEC=[('SCREEN',['S']),('COLORS',['C']),('ENEMIES',['E1','E2']),('INTERFACE',['U','L']),('PLACES',['P']),('IN PLAY',['M1','M2'])]
L=[];n=0
for sec,ps in SEC:
    for p in ps:
        f=O+p+'.json'
        if not os.path.exists(f):print('missing',p);continue
        for c in json.load(open(f)):n+=1;c.update(no=n,sec=sec);L.append(c)
def label(c,t):
    im=Image.new('RGBA',(W,H));d=ImageDraw.Draw(im);no=str(c['no']);f=B(46);w=max(74,int(d.textlength(no,font=f))+30);y=H-86
    sub=''
    for a,s in c['subs']:
        if t>=a:sub=s
    name=c['name'];l2=' · '.join(x for x in (sub,c.get('note','')) if x);tw=max(d.textlength(name,font=T(27)),d.textlength(l2,font=T(17)))+34
    d.rectangle([22,y,22+w+tw,y+66],fill=(6,9,13,214));d.rectangle([22,y,22+w,y+66],fill=(207,46,42,255));d.text((22+w/2,y+34),no,font=f,fill=(255,244,238,255),anchor='mm');x=22+w+16
    if l2:d.text((x,y+22),name,font=T(27),fill=(255,255,255,255),anchor='lm');d.text((x,y+49),l2,font=T(17),fill=(176,192,196,255),anchor='lm')
    else:d.text((x,y+34),name,font=T(27),fill=(255,255,255,255),anchor='lm')
    d.text((W-24,H-30),c['sec'],font=B(22),fill=(255,255,255,150),anchor='rm');return im
out=sys.argv[1];ff=None if out=='-' else subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf',sys.argv[3] if len(sys.argv)>3 else '29','-pix_fmt','yuv420p','-movflags','+faststart',out],stdin=subprocess.PIPE)
TH=[];tot=0;ix=[]
for c in L:
    fs=sorted(os.listdir(c['dir']))[:c['n']];first=None;best=(-1,None);cache={};ix.append((c['no'],c['sec'],c['name'],round(tot/FPS,1)))
    for k,fn in enumerate(fs):
        im=Image.open(c['dir']+fn).convert('RGB')
        if im.size!=(W,H):im=im.resize((W,H),Image.LANCZOS)
        s=np.asarray(im.resize((64,36))).astype(int);first=s if first is None else first;v=abs(s-first).mean()-.55*abs(s.mean()-first.mean())
        if v>best[0]:best=(v,im.copy())
        t=k/FPS;key=sum(t>=a for a,_ in c['subs']);cap=cache.get(key) or cache.setdefault(key,label(c,t));im.paste(cap,(0,0),cap);(ff.stdin.write(im.tobytes()) if ff else 0);tot+=1
    TH.append((c,best[1]))
(ff.stdin.close(),ff.wait()) if ff else 0;C=7;w,h=266,150;S=Image.new('RGB',(C*(w+4)+4,-(-len(TH)//C)*(h+26)+4),(14,17,21));d=ImageDraw.Draw(S)
for i,(c,im) in enumerate(TH):x,y=4+(i%C)*(w+4),4+(i//C)*(h+26);S.paste(im.resize((w,h),Image.LANCZOS),(x,y));nw=int(d.textlength(str(c['no']),font=B(17)))+10;d.rectangle([x,y+h,x+nw,y+h+21],fill=(207,46,42));d.text((x+nw/2,y+h+11),str(c['no']),font=B(17),fill='white',anchor='mm');d.text((x+nw+6,y+h+11),c['name'],font=T(14),fill=(226,232,232),anchor='lm')
S.save(sys.argv[2],quality=88);json.dump(ix,open(O+'index.json','w'),ensure_ascii=False);print(len(L),'clips',round(tot/FPS,1),'s',(os.path.getsize(out)//1024 if ff else 0),'KB',S.size)

# mix.py: every sound of the game, built from recordings. Nothing is synthesized; layers, pitch, room and level are set here.
import sys,json,os,subprocess
sys.path.insert(0,'/home/claude/g/sfx')
from mixlib import *
ST={n:[a for a,b in segs(n,**k)] for n,k in dict(slash2={},heavy={},body={},stab=dict(thr=.22,gap=90),shield={},claws={},jaws=dict(thr=.16),silk={},taps=dict(thr=.2),stroke=dict(thr=.2,gap=60,mn=200)).items()}
def tk(n,i,l,pre=0,o=None):
    a=ST[n][i%len(ST[n])]-pre;return norm(fade(cut(n,max(0,a),a+pre+l),.002,o or l*.5))
sl=lambda i,l=.8:tk('slash2',i,l,0,.45);hv=lambda i,l=1.15:tk('heavy',i,l,0,.6);bd=lambda i,l=.36:tk('body',i,l,0,.2);sb=lambda i,l=.2:filt(tk('stab',i,l,0,.1),90)
sh=lambda i,l=.55:tk('shield',i,l,0,.35);cw=lambda i,l=.6:tk('claws',i,l,0,.25);jw=lambda i,l=.75:tk('jaws',i,l,0,.3);sk=lambda i,l=.24:tk('silk',i,l,.11,.14);tp=lambda i,l=.12:filt(tk('taps',i,l,0,.07),110)
sr=lambda i,l=.5:filt(tk('stroke',i,l,0,.12),180);timber=lambda i:norm(fade(cut('woodfall',(.12,4.95)[i%2],(2.55,6.95)[i%2]),.004,1.0))
debris=lambda i:norm(fade(filt(cut('woodfall',(1.3,2.3,6.1,8.1)[i%4],(2.2,3.3,7.2,9.1)[i%4]),350),.02,.5))
wet=lambda i:norm(fade(cut('splat2',(.8,1.25,1.7,5.1,5.75,7.72)[i%6],(1.35,1.85,2.3,5.6,6.3,8.1)[i%6]),.004,.25))
fox=lambda a,l:norm(shape(cut('foxfire',a,a+l),[(0,0),(l*.28,1),(l*.5,.7),(l,0)]))
sigh=lambda a,l:norm(shape(cut('dissolve',a,a+l),[(0,0),(l*.22,1),(l*.55,.6),(l,0)]))
bowl=lambda l=2.4:norm(fade(cut('reveal',.12,.12+l),.02,l*.6))
def pluck(r=1,l=1.1,g=1):x=norm(fade(cut('right',.05,.05+max(l*r,.4)),.0005,l*r*.8,2.2));return pitch(x,r)[:int(l*SR)]*g
low=lambda r=1,l=.9:pitch(norm(fade(cut('wrong',0,l*r),.0005,l*r*.8,2)),r)
OUT={};LV={}
# blows are cut so that the loudest moment comes right after the start: the game plays them at the instant of contact
HIT=dict(slash=34,stab=20,hit=8,smash=34,blade=40,thud=8,boom=30,claw=45,bite=60,whip=36,clash=6,metal=6,block=16,eblock=16,splat=12,splash=40,ink=12,soak=14,grab=60,stamp=8,imprint=8,type=5,tap=5,tick=5)
MAX=dict(gasp=1.3,murmur=1.6,gurgle=1.3,bellow=1.6,growl=1.0,hiss=1.2,toll=5,boss=4.2,bossdie=4.6,lose=5.2,win=4.2,gong=4.2,dark=2.1,groan=2.2,beast=1.8,ghost=1.8,power=1.3,curse=1.4,cast=1.4,foe=1.2,fire=1.5,chest=3.8)
def punch(x,pre):
    e=env(x,4);e=np.convolve(e,np.ones(3)/3,'same');i=int(np.argmax(e>e.max()*.6))*int(SR*.004);a=max(0,i-int(pre*SR/1000));return fade(x[a:],.0025 if pre<12 else .008,.02)
def put(n,L,takes):
    o=[]
    for t in takes:
        t=trim(t)
        if n in HIT:t=punch(t,HIT[n])
        m=MAX.get(n)
        if m and len(t)>m*SR:t=fade(t[:int(m*SR)],.001,m*.45,1.8)
        o.append(to(filt(t,42),L))
    OUT[n]=o;LV[n]=L
R=range
# ---------- hands on paper and wood: the interface
put('tap',-31,[mix((pitch(tp(i),.92+.05*(i%3)),0,0),(filt(sr(i,.09),1200),-20,4)) for i in R(6)])
put('hover',-41,[fade(filt(sr(i,.13)[int(.12*SR*0):],900,7000),.02,.08) for i in R(6)])
put('tick',-36,[pitch(tp(i+2),1.55) for i in R(4)])
put('open',-29,[mix((filt(sr(i,.42),200),0,0),(pitch(old('page',i%3),1.25),-5,30),(pitch(tp(i),.7),-9,300)) for i in R(3)])
put('page',-29,[pitch(old('page',i),1.12) for i in R(3)]+[mix((old('page',1),0,0),(sr(4,.4),-7,60))])
put('map',-26,[mix((pitch(old('page',i),.86),0,0),(pitch(sr(i+3,.55),.8),-3,40),(pitch(tp(i),.6),-6,520)) for i in R(3)])
put('wipe',-25,[mix(*[(pitch(sr(i+j,.55),(.72,.8,.76)[j%3]),-j*1.2,j*85) for j in R(4)],(filt(pitch(sr(i+5,.5),.5),80,900),-2,60)) for i in R(3)])
put('sail',-31,[mix((filt(pitch(wet(i),.62),150,1800),0,0),(pitch(old('page',i%3),1.5),-14,40)) for i in R(3)])
# ---------- cards
ca=lambda i:old('card',i%5)
put('draw',-30,[mix((pitch(ca(i),1.0+.06*(i%3)),0,0),(filt(sr(i,.12),1500),-13,0)) for i in R(6)])
put('pick',-29,[mix((pitch(ca(i),.84),0,0),(pitch(tp(i),.8),-10,20)) for i in R(4)])
put('discard',-36,[filt(pitch(ca(i),.95),200,5000) for i in R(5)])
put('shuffle',-29,[mix(*[(pitch(ca(j+i),1.15+.05*(j%4)),-1-(j%3),j*52+(j%2)*9) for j in R(9)],(old('page',i%3),-12,120)) for i in R(2)])
wh=lambda i:old('whoosh',i%7)
put('play',-26,[mix((pitch(wh(i),.95),0,0),(pitch(ca(i),.8),-3,60),(pitch(tp(i),.55),-7,95)) for i in R(6)])
put('throw',-24,[mix((pitch(wh(i),1.12),0,0),(pitch(sk(i,.12),1.3),-13,10)) for i in R(6)])
put('burn',-25,[mix((pitch(old('fire'),1.3+.12*i),0,0),(filt(debris(i),1800),-13,40),(pitch(old('page',i),1.3),-9,0)) for i in R(3)])
# ---------- answers: a plucked silk string
put('right',-23,[room(mix((pluck(a,.8),-2,0),(pluck(b,1.15),0,95),(pitch(tp(k),1.1),-14,0)),.16) for k,(a,b) in enumerate([(1,4/3),(9/8,1.5),(4/3,16/9)])])
put('won',-21,[room(mix((pluck(1,.7),-3,0),(pluck(4/3,.7),-2,85),(pluck(1.5,.8),-1,170),(pluck(2,1.4),0,255),(bowl(1.8),-15,200)),.2)])
put('wrong',-26,[mix((low(r,.62),0,0),(filt(bd(i,.2),None,420),-6,0),(pitch(tp(i),.5),-8,6)) for i,r in enumerate((1,.94,.89))])
# ---------- stamps and marks
sp=lambda i:old('stamp',i%6)
put('stamp',-21,[mix((sp(i),0,0),(filt(bd(i),None,260),-4,0),(pitch(tp(i),.6),-10,3)) for i in R(6)])
put('imprint',-23,[room(mix((pitch(sp(i),.95),-1,0),(pluck((2,1.5,16/9)[i%3],.9),-9,40),(filt(bd(i),None,240),-6,0)),.2) for i in R(4)])
put('carve',-20,[room(mix((pitch(cw(i,.35),1.5),-7,0),(sb(i+3),-2,210),(sh(i),-9,230),(pluck(1.5,1.2),-9,260),(bowl(1.6),-15,240)),.2) for i in R(2)])
put('type',-25,[mix((old('type',i%7),0,0),(pitch(tp(i),1.25),-9,2)) for i in R(6)])
# ---------- the hero's blows
os1=lambda i:old('slash',i%8);oh=lambda i:old('hit',i%10)
put('slash',-18,[mix((sl(i),0,0),(os1(i+2),-5,0),(filt(bd(i),None,230),-6,26)) for i in R(8)])
put('stab',-19,[mix((sb(i),0,18),(pitch(os1(i),1.35),-7,0),(filt(bd(i+3),None,300),-5,20)) for i in R(8)])
put('hit',-17,[mix((bd(i),0,0),(oh(i),-2,0),(filt(debris(i),900),-19,30)) for i in R(10)])
put('smash',-14.5,[mix((hv(i),0,0),(pitch(bd(i),.72),-2,55),(pitch(oh(i),.7),-5,55),(debris(i),-13,120)) for i in R(5)])
put('blade',-16.5,[mix((pitch(sl(i),.82),0,0),(pitch(hv(i),1.18),-7,20),(filt(bd(i),None,260),-4,45)) for i in R(6)])
put('thud',-17,[mix((pitch(bd(i+4),.88),0,0),(pitch(oh(i+3),.86),-3,4),(filt(sk(i,.2),None,2500),-14,0)) for i in R(7)])
put('boom',-13.5,[room(mix((pitch(hv(i),.66),0,0),(pitch(oh(i),.5),-1,40),(old('drum',i%2),-2,30),(debris(i),-10,170),(timber(1),-13,60)),.2,1.0) for i in R(3)])
put('timber',-15,[mix((timber(i),0,0),(pitch(oh(i),.6),-5,(20,30)[i%2])) for i in R(2)])
# ---------- the enemies' blows
put('claw',-18,[mix((cw(i),0,0),(old('claw',i%6),-5,10),(filt(bd(i),None,240),-8,70)) for i in R(8)])
put('bite',-17,[mix((jw(i),0,0),(old('bite',i%2),-2,(150,230,120,110)[i%4]),(pitch(bd(i),.8),-6,(160,240,130,120)[i%4])) for i in R(4)])
put('whip',-19,[mix((sk(i),0,0),(old('whip',i%4),-8,20),(filt(sr(i,.2),800),-15,0)) for i in R(7)])
put('needle',-21,[mix(*[(pitch(sk(i+j,.2),1.55+.1*j),-j,j*62) for j in R(3)],(pitch(sb(i),1.3),-5,190)) for i in R(5)])
put('clash',-18,[mix((sh(i),0,0),(pitch(old('block',i%2),.9),-6,0),(filt(bd(i),None,300),-6,2)) for i in R(6)])
put('metal',-18,[mix((pitch(sh(i),1.22),0,0),(pitch(sh(i+2),.62),-4,26),(debris(i),-17,60)) for i in R(6)])
put('block',-22,[mix((pitch(sh(i),.7),-3,30),(old('block',i%2),0,0),(filt(pitch(sk(i),.7),None,3000),-5,0)) for i in R(6)])
put('eblock',-23,[mix((pitch(sh(i+1),.58),-2,20),(pitch(old('block',i%2),.8),0,0)) for i in R(4)])
put('break',-18,[mix((old('shatter',i%3),0,0),(sh(i),-7,0),(pitch(bd(i),.9),-6,0)) for i in R(3)])
put('splat',-20,[mix((old('ink',i%5),0,0),(wet(i),-4,10),(filt(bd(i),None,260),-9,0)) for i in R(6)])
put('splash',-18,[mix((wet(i),0,20),(pitch(wet(i+2),.6),-3,40),(pitch(old('ink',i%5),.75),-3,0)) for i in R(5)])
put('ink',-24,[mix((pitch(old('ink',i%5),.9),0,0),(filt(pitch(wet(i),.8),None,2600),-9,50)) for i in R(5)])
put('soak',-27,[filt(pitch(old('ink',i%5),.8),None,2200) for i in R(5)])
put('fire',-19,[mix((fox(1.6+i*.9,1.1),0,0),(pitch(old('fire'),1.0+.1*i),-4,60),(filt(pitch(wh(i),.6),None,1800),-3,0)) for i in R(4)])
put('paper',-21,[mix((pitch(old('page',i%3),1.3),0,0),(pitch(old('page',(i+1)%3),1.55),-3,70),(pitch(sr(i,.4),1.2),-5,20),(pitch(sk(i),1.1),-9,120)) for i in R(5)])
put('grab',-20,[mix((filt(cw(i),None,2600),0,0),(pitch(sk(i),.75),-3,60),(pitch(bd(i),.9),-4,130)) for i in R(4)])
put('dark',-20,[room(mix((pitch(old('curse'),.8+.07*i),-2,0),(pitch(sigh(2+i,1.3),.7),0,0),(filt(pitch(oh(i),.42),None,300),-3,160)),.25,1.0) for i in R(3)])
put('ghost',-21,[room(mix((pitch(old('ghost'),.92+.1*i),0,0),(sigh(1.5+i,1.4),-4,60)),.25,1.0) for i in R(3)])
put('gong',-19,[old('gong')]);put('toll',-16,[mix((pitch(old('bell'),.62),0,0),(pitch(old('gong'),.7),-3,0),(pitch(bd(i),.6),-2,0)) for i in R(2)])
# ---------- voices of beasts, by kind
ro=lambda i:old('roar',i%4)
put('beast',-17,[mix((pitch(ro(i),1.08),0,0),(jw(i,.9),-6,60)) for i in R(4)])
put('growl',-20,[filt(pitch(jw(i,.9),.74),60) for i in R(4)])
put('hiss',-20,[mix((filt(pitch(fox(2+i,1.2),1.5),1500),0,0),(pitch(jw(i,.8),.6),-7,80)) for i in R(3)])
put('groan',-20,[room(mix((pitch(ro(i),.56),0,0),(pitch(sigh(2+i,1.2),.6),-5,0)),.22,1.1) for i in R(3)])
put('gasp',-24,[room(mix((pitch(old('ghost'),1.22+.12*i),0,0),(sigh(1.4+i,.9),-5,30)),.25,1.0) for i in R(3)])
put('murmur',-24,[room(mix((filt(pitch(old('ghost'),.66+.07*i),None,3200),0,0),(pitch(sigh(3+i,1.0),.55),-4,0)),.2,1.0) for i in R(3)])
put('creak',-25,[mix((norm(fade(pitch(cut('chest',a,b),.72),.02,.2)),0,0),(pitch(tp(i),.45),-6,40)) for i,(a,b) in enumerate(((2.85,3.75),(3.7,4.5),(4.4,5.3)))])
put('flare',-24,[mix((fox(1.8+i*1.4,.6),0,0),(pitch(sr(i,.3),1.3),-8,0)) for i in R(4)])
put('gurgle',-21,[room(mix((filt(pitch(wet(i),.5),None,1500),0,0),(pitch(old('ghost'),.95+.1*i),-5,40)),.18,.9) for i in R(3)])
put('bellow',-18,[mix((pitch(ro(i),.8),0,0),(filt(pitch(sh(i),.4),None,1800),-9,30),(pitch(jw(i,.8),.55),-6,0)) for i in R(4)])
put('squeal',-22,[pitch(jw(i,.7),1.75) for i in R(3)])
# ---------- power, mercy, curses
put('heal',-23,[mix((old('heal',i),0,0),(bowl(1.6),-10,0)) for i in R(3)])
put('power',-23.5,[mix((pitch(old('power'),1+.08*i),0,0),(filt(old('drum',i%2),None,900),-7,40),(fox(2+i,1.0),-10,0)) for i in R(3)])
put('curse',-23.5,[mix((pitch(old('curse'),1-.07*i),0,0),(sigh(1.2+i,1.2),-6,0),(filt(pitch(oh(i),.5),None,400),-7,60)) for i in R(3)])
put('cast',-22,[mix((pitch(old('power'),1.2+.08*i),0,0),(sr(i,.5),-7,0),(pluck((.75,2/3)[i%2],.9),-11,60)) for i in R(3)])
put('spell',-22,[room(mix((pitch(bowl(1.6),1.0+.125*i),-2,0),(pluck((1,9/8,4/3)[i],1.0),-6,40),(sr(i,.4),-10,0)),.2) for i in R(3)])
put('energy',-28,[mix((filt(pitch(old('ink',i%5),1.25),200),0,0),(pluck((1.5,16/9)[i%2],.7),-12,30)) for i in R(3)])
put('potion',-24,[mix((pitch(tp(i),1.4),-2,0),(pitch(old('ink',i%5),1.35),0,70),(pitch(old('ink',(i+2)%5),1.15),-3,240),(pluck(2,.8),-15,260)) for i in R(3)])
# ---------- treasure
put('coin',-27,[old('coin',i) for i in R(4)]);put('gold',-23,[mix((old('coin',i),0,0),(pitch(old('coin',(i+1)%4),1.08),-2,95),(pitch(old('coin',(i+2)%4),.94),-3,190),(filt(bd(i),None,300),-15,0)) for i in R(3)])
put('relic',-21,[room(mix((bowl(2.6),0,0),(pluck(1,1.4),-8,60),(pluck(1.5,1.4),-9,200),(pitch(old('page',0),1.4),-15,80)),.22,1.0)])
put('lock',-26,[fade(cut('chest',.72,1.72),.01,.15)]);put('latch',-19,[mix((norm(fade(cut('chest',6.76,7.1),.002,.15)),0,0),(sh(2),-9,0),(filt(bd(1),None,300),-3,0))])
put('chest',-20,[mix((norm(fade(pitch(cut('chest',3.55,5.2),1.7),.01,.2)),-2,0),(norm(fade(cut('chest',7.05,7.75),.003,.35)),-6,820),(shape(bowl(3.4),[(0,0),(.35,1),(3.4,1)]),0,180),(pluck(1,1.4),-9,360),(pluck(4/3,1.4),-8,470),(pluck(1.5,1.4),-8,580),(pluck(2,1.8),-7,690),(pitch(old('page',0),1.4),-9,240),(pitch(old('page',2),1.6),-11,560))])
put('shop',-26,[mix((old('coin',i),0,120),(pitch(tp(i),.62),-3,0),(pitch(old('bell'),1.9)[:int(1.4*SR)]*np.linspace(1,0,int(1.4*SR))**2,-13,60)) for i in R(2)])
# ---------- the course of a fight
dr=lambda i:old('drum',i%2)
put('turn',-24,[mix((pitch(tp(i),.55),-2,0),(pitch(tp(i+1),.72),0,105),(filt(pitch(dr(i),1.3),90,1600),-3,105)) for i in R(3)])
put('foe',-23,[mix((pitch(dr(i),.78),0,0),(filt(pitch(sigh(2+i,1.2),.6),None,1500),-6,0)) for i in R(3)])
put('start',-20,[mix((dr(0),0,0),(pitch(dr(1),1.12),-2,240),(pitch(sl(3),1.05),-9,470)),mix((dr(1),0,0),(pitch(dr(0),1.1),-2,260),(pitch(sl(1),1.0),-9,500))])
put('boss',-14.5,[room(mix((pitch(dr(0),.7),0,0),(pitch(ro(3),.72),-1,260),(pitch(old('gong'),.62),-5,120),(pitch(oh(2),.45),-3,0)),.22,1.2)])
put('die',-20,[room(mix((sigh(1.2+i*.9,1.6),0,0),(old('melt',i%3),-2,40),(wet(i),-7,0),(filt(bd(i),None,300),-5,0)),.2,.9) for i in R(4)])
put('bossdie',-15,[room(mix((pitch(ro(3),.52),0,0),(pitch(hv(1),.55),-1,900),(debris(1),-8,1000),(pitch(old('gong'),.55),-5,880),(sigh(1.5,3.0),-3,700)),.25,1.3)])
put('down',-18,[mix((pitch(old('melt',0),.7),0,0),(low(.8,1.4),-4,0),(pitch(dr(0),.7),-2,60))])
put('win',-17,[room(mix((dr(0),-3,0),*[(pluck(r,1.6-.12*k),-2+(k==5)*2,130*k) for k,r in enumerate((.75,1,9/8,1.5,16/9,2))],(pitch(old('gong'),1.05),-8,640),(pitch(dr(1),1.1),-5,650)),.22,1.1)])
put('lose',-19,[room(mix(*[(pluck(r,1.9),-2-k*.6,330*k) for k,r in enumerate((1,8/9,.75,2/3,.5))],(pitch(old('bell'),.6),-6,1300),(pitch(dr(0),.62),-3,1320)),.28,1.3)])
put('rest',-22,[mix((pitch(old('fire'),.8),-1,0),(old('heal',0),-5,200),(bowl(2.6),-8,150))])
put('whisper',-29,[pitch(old('ghost'),1.05),pitch(old('ghost'),1.2)])
if __name__=='__main__':
    import glob
    for f in glob.glob(D+'out/*'):os.remove(f)
    os.makedirs(D+'out',exist_ok=True);I={};blob=b'';P=[]
    for n,L in OUT.items():
        I[n]=[]
        for i,x in enumerate(L):
            br='96k' if len(x)/SR>.9 else '80k'
            r=subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-c:a','libmp3lame','-b:a',br,'-write_xing','0','-id3v2_version','0','-map_metadata','-1','-f','mp3','-'],input=x.astype('float32').tobytes(),capture_output=True);I[n].append([len(blob),len(r.stdout)]);blob+=r.stdout
        P.append((n,len(L),round(max(len(x) for x in L)/SR,2),round(np.mean([loud(x) for x in L]),1),round(max(np.abs(x).max() for x in L),2)))
    open('/home/claude/g/app/audio/sfx.mp3','wb').write(blob);json.dump(I,open('/home/claude/g/app/data/sfx.json','w'),separators=(',',':'))
    print(len(I),'sounds',sum(map(len,I.values())),'takes',len(blob)//1024,'KB');print(' '.join(f'{n}:{c}x{l}s/{v}/{p}' for n,c,l,v,p in P))

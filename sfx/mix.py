# mix.py: every sound of the game, built from recordings. Nothing is synthesized; layers, pitch, room and level are set here.
# Some names are made twice: the last put() for a name counts. The first tries stay as a record of what was replaced.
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
put('hover',-40,[mix((fade(filt(sr(i,.13),420,3400),.016,.08),0,0),(filt(pitch(tp(i),.8),None,900),-9,6)) for i in R(6)])
put('tick',-36,[pitch(tp(i+2),1.55) for i in R(4)])
put('open',-29,[mix((filt(sr(i,.42),200),0,0),(pitch(old('page',i%3),1.25),-5,30),(pitch(tp(i),.7),-9,300)) for i in R(3)])
put('page',-29,[pitch(old('page',i),1.12) for i in R(3)]+[mix((old('page',1),0,0),(sr(4,.4),-7,60))])
put('wipe',-25,[mix(*[(pitch(sr(i+j,.55),(.72,.8,.76)[j%3]),-j*1.2,j*85) for j in R(4)],(filt(pitch(sr(i+5,.5),.5),80,900),-2,60)) for i in R(3)])
put('sail',-31,[mix((filt(pitch(wet(i),.62),150,1800),0,0),(pitch(old('page',i%3),1.5),-14,40)) for i in R(3)])
# ---------- cards
ca=lambda i:old('card',i%5);wh_=lambda i:old('whoosh',i%7)
put('draw',-31,[mix((filt(pitch(ca(i),.86+.05*(i%3)),110,2600),0,0),(filt(pitch(wh_(i),1.35),180,1500),-7,0),(filt(bd(i,.09),None,320),-12,10)) for i in R(6)])
put('pick',-29.5,[mix((filt(pitch(ca(i),.8),110,3000),0,0),(filt(pitch(tp(i),.7),None,1800),-9,18)) for i in R(4)])
put('discard',-35,[mix((filt(pitch(ca(i),.9),160,2900),0,0),(filt(pitch(wh_(i),1.5),200,1600),-8,0)) for i in R(5)])
put('shuffle',-29,[mix(*[(filt(pitch(ca(j+i),1.0+.05*(j%4)),110,3600),-1-(j%3),j*52+(j%2)*9) for j in R(9)],(old('page',i%3),-12,120)) for i in R(2)])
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
put('type',-24.5,[mix((filt(old('type',i%7),150,4800),0,0),(pitch(tp(i),.95),-6,2),(filt(bd(i,.12),None,420),-7,0)) for i in R(6)])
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
# ---------- one place gives way to the next (wipe.js); recorded for these moments, cut to their length
c3=lambda n,a,b:norm(cut(n,a,b,'raw3'))
MAX.update(w_dawn=4.6,w_climb=5.2,w_slam=3.6,w_gate2=3.4)
put('map',-24,[mix((shape(c3('scroll',2.55,3.42),[(0,0),(.10,.8),(.55,.75),(.66,1),(.87,.9)]),0,0),(fade(c3('scroll',3.28,3.72),.002,.3),-3,690),(pitch(tp(1),.6),-9,20)),mix((pitch(shape(c3('scroll',1.05,1.95),[(0,0),(.12,.9),(.7,.8),(.9,.3)]),1.1),0,0),(pitch(fade(c3('scroll',3.28,3.72),.002,.3),1.12),-4,640)),mix((pitch(old('page',2),.86),0,0),(pitch(sr(5,.55),.8),-3,40),(pitch(fade(c3('scroll',3.30,3.70),.002,.3),.9),-6,600))])
put('w_slam',-13.5,[mix((fade(c3('gate_slam',.03,3.4),.002,1.9,1.6),0,0),(pitch(dr(0),.62),-6,12),(filt(bd(1),None,260),-5,8))])
put('w_gate',-24,[mix((shape(filt(pitch(c3('gate_open',.85,1.75),1.35),90),[(0,0),(.3,.7),(.52,1),(.62,0)]),0,0),(shape(c3('mist',2.4,3.2),[(0,0),(.45,1),(.62,0)]),-8,0))])
put('w_gate2',-18.5,[room(mix((shape(pitch(c3('gate_open',.75,4.3),1.12),[(0,0),(.08,1),(.9,.85),(1.6,.5),(3.1,0)]),0,0),(fade(c3('gate_slam',.14,.9),.004,.5),-13,0),(shape(c3('mist',2.2,4.6),[(0,0),(.7,1),(2.4,0)]),-9,120)),.16,1.1)])
put('w_tear',-20,[mix((shape(pitch(c3('tear',.70+o,1.72+o),1.22),[(0,.9),(.18,.7),(.45,1),(.70,.6),(.84,0)]),0,0),(pitch(old('page',i),.9),-9,360)) for i,o in enumerate((0,.95,1.9))])
put('w_paper',-25,[mix((shape(c3('scroll',a,a+.42),[(0,0),(.2,.6),(.40,1),(.42,0)]),0,0),(pitch(old('page',i),1.05),-4,330),(pitch(tp(i),.6),-6,400)) for i,a in enumerate((.62,1.4,2.05))])
put('w_birds',-21,[shape(c3('birds',a,b),[(0,.2),(.10,1),(.62,.95),(b-a,0)]) for a,b in ((1.93,3.1),(2.72,3.9))])
put('w_birds2',-22,[shape(c3('birds',a,b),[(0,.5),(.12,1),(.45,.7),(b-a,0)]) for a,b in ((3.1,4.35),(2.2,3.4))])
put('w_wave',-17,[shape(c3('wave',a,a+1.9),[(0,0),(.32,.75),(.52,1),(.95,.7),(1.9,0)]) for a in (2.0,3.7)])
put('w_wave2',-22,[shape(filt(c3('wave',a,a+1.6),None,5200),[(0,.55),(.25,1),(.8,.5),(1.6,0)]) for a in (5.4,7.4)])
put('w_cloth',-22,[mix((shape(c3('cloth',a,b),[(0,0),(.08,1),(b-a-.25,.8),(b-a,0)]),0,0),(pitch(sr(i,.4),.75),-12,30)) for i,(a,b) in enumerate(((.34,1.12),(1.10,1.98)))])
put('w_gust',-21,[mix((shape(c3('gust',4.22,5.02),[(0,.4),(.1,1),(.45,.8),(.8,0)]),0,0),(shape(c3('gust',1.38,2.62),[(0,1),(.7,.8),(1.24,0)]),-4,240),(shape(c3('mist',2.6,4.2),[(0,0),(.35,1),(1.6,0)]),-5,0))])
put('w_tags',-29,[mix((shape(c3('gust',4.24,4.74),[(0,0),(.12,1),(.5,0)]),0,0),(old('page',1),-6,40))])
put('w_tag',-24,[mix((pitch(fade(c3('scroll',3.285,3.47),.001,.12),r),0,0),(pitch(old('page',i%3),1.5)[:int(.16*SR)],-7,0),(filt(bd(i),None,500),-11,0)) for i,r in enumerate((1.25,1.4,1.12,1.32))])
put('w_climb',-22,[mix((shape(c3('mist',1.6,5.4),[(0,0),(.7,1),(2.4,.9),(3.8,0)]),0,0),(shape(pitch(c3('climb',2.2,6.8),1.1),[(0,0),(1.2,1),(2.9,.8),(4.1,0)]),-6,0),(fade(c3('climb',6.97,8.25),.002,.8),-9,520),(pitch(fade(c3('climb',8.33,9.8),.002,.9),1.08),-8,1160),(pitch(fade(c3('climb',9.9,11.2),.002,.9),.94),-9,1850),(pitch(fade(c3('climb',12.38,13.9),.002,1.1),1.02),-8,2550),(filt(pitch(timber(0),.7),None,700),-12,60))])
put('w_mist',-26,[shape(c3('mist',a,a+2.0),[(0,0),(.55,1),(1.1,.7),(2.0,0)]) for a in (1.7,3.0)])
put('w_burn',-22,[mix((shape(c3('burnp',.32,1.42),[(0,0),(.16,1),(.6,.9),(1.1,0)]),0,0),(pitch(old('fire'),1.05)[:int(1.1*SR)],-9,60),(shape(c3('gust',4.3,4.9),[(0,0),(.2,1),(.6,0)]),-13,40))])
put('w_ink',-23,[mix((shape(filt(pitch(c3('pour',a,a+.75),.74),None,2600),[(0,0),(.30,.8),(.46,1),(.9,0)]),0,0),(wet(i),-9,330)) for i,a in enumerate((.85,1.8,2.7))])
put('w_ink2',-24,[mix((shape(filt(pitch(c3('pour',a,a+.8),.82),None,3400),[(0,.8),(.2,1),(.9,0)]),-1,0),(pitch(sr(i+2,.5),.8),-3,40)) for i,a in enumerate((3.1,2.2))])
put('w_cuts',-17.5,[mix(*[(pitch(sl((i*3+t)%7,.42),1.12+.09*((i*5+t)%4)),-4-(i%3),28*i) for i in range(8)],(fade(c3('cuts',.62,1.2),.001,.5),-11,0),(filt(bd(t),None,360),-2,345),(fade(c3('gust',4.3,4.8),.004,.35),-6,350)) for t in (0,3)])
put('w_slash',-17,[mix((pitch(sl(i),.88),0,40),(fade(c3('cuts',a,a+.8),.001,.7),-12,40),(pitch(sr(i,.4),.7),-9,110)) for i,a in enumerate((.62,1.67,3.55))])
put('w_drip',-23,[mix((shape(filt(pitch(c3('pour',.8,2.0),.55),None,1100),[(0,0),(.5,.8),(1.3,1),(2.1,0)]),0,0),(old('melt',0),-6,300),(wet(1),-12,760),(wet(3),-13,1080))])
put('w_dawn',-22,[shape(c3('dawn',.06,4.6),[(0,0),(.5,1),(2.2,.8),(4.5,0)])])
# ---------- every creature has a voice of its own. Recorded one by one; the ones marked "from" are built from the others
def V(n,a,l,r=1.,i=.006,f=.35):return pitch(norm(shape(cut('v_'+n,a,a+l,'raw3'),[(0,0),(i,1),(max(i,l-f),1),(l,0)])),r)
def buzz(x,hz=42,d=.8):t=np.arange(len(x))/SR;return x*(1-d+d*np.abs(np.sin(np.pi*hz*t))**1.6)
MAX.update({'v_'+n:1.9 for n in 'water post scare dog wrestler dark exec fox'.split()},v_jangsanbeom=2.2,v_imugi=2.2,v_mukwang=2.5,v_bulgasari=2.2,v_haetae=2.1,v_gangcheori=2.1,v_bell=2.2)
put('v_egg',-24,[room(V('egg',a,1.35,1.02,.09,.6),.2,1.0) for a in (.12,1.25)])
put('v_wisp',-24,[mix((V('wisp',a,1.05,1.12,.03,.5),0,0),(old('burn',0)[:int(.6*SR)],-12,0)) for a in (.30,1.45)])
put('v_water',-22,[V('water',a,1.45,1,.05,.55) for a in (.55,1.35)])
put('v_post',-22,[mix((V('post',a,1.3,.92,.03,.45),0,0),(norm(fade(cut('gate_open',b,b+1.0,'raw3'),.02,.4)),-9,0)) for a,b in ((1.55,1.2),(3.1,2.4))])
put('v_shoe',-24,[V('shoe',a,l,1.06,.01,.25) for a,l in ((.24,.95),(1.18,.98))])
put('v_scare',-24,[mix((V('scare',a,1.15,.96,.03,.4),0,0),(norm(fade(filt(pitch(old('claw',i),.55),None,2400),.01,.3)),-10,60)) for i,a in enumerate((.25,4.55))])
put('v_dog',-19,[V('dog',.19,.86,.92,.004,.2),V('dog',.70,1.05,.9,.004,.3),V('dog',2.74,.62,.9,.004,.25)])
put('v_wrestler',-18.5,[V('wrestler',a,1.45,.94,.02,.55) for a in (.10,3.0)])
put('v_jangsanbeom',-16.5,[V('jang',a,1.9,.93,.03,.8) for a in (.05,1.7)])
put('v_imugi',-18,[V('imugi',a,1.9,.9,.14,.7) for a in (1.95,3.7)])
put('v_noble',-24,[V('noble',a,l,1,.01,.2) for a,l in ((.12,1.02),(1.24,.98))])
put('v_dark',-21,[room(V('dark',a,1.8,.84,.16,.8),.2,1.1) for a in (.15,2.3)])
put('v_rat',-24,[V('rat',.24,.62,.92,.005,.08),mix((V('rat',1.0,.33,.9,.005,.05),0,0),(V('rat',1.42,.38,.95,.005,.06),0,330)),V('rat',1.92,.56,.9,.005,.08)])
put('v_exec',-21,[V('exec',a,1.25,.9,.03,.5) for a in (.56,2.72)])
put('v_jeongisu',-23,[room(V('jeong',a,l,.96,.01,.25),.24,1.2) for a,l in ((.06,1.35),(1.42,1.2))])
put('v_gumiho',-21,[V('fox',1.22,1.05,1.02,.005,.25),V('fox',.32,1.55,1.0,.05,.3)])
put('v_bride',-25,[room(mix((V('egg',a,1.4,1.24,.2,.7),0,0),(V('dark',2.6+a,1.2,1.7,.2,.6),-9,60)),.26,1.2) for a in (.6,1.7)]) # from
put('v_sackman',-23,[mix((V('exec',a,.62,1.16,.02,.25),0,0),(norm(fade(cut('cloth',.34,.8,'raw3'),.01,.2)),-9,40),(filt(bd(i),None,400),-8,120)) for i,a in enumerate((1.05,3.3))]) # from
put('v_tigerghost',-19,[mix((V('jang',a,1.35,1.22,.03,.6),0,0),(V('egg',.2+a*.4,1.2,1.1,.1,.6),-6,0)) for a in (.4,2.2)]) # from
put('v_yeongno',-20,[buzz(mix((V('exec',a,1.15,1.42,.02,.4),0,0),(V('dog',1.15,.6,1.2,.02,.3),-6,60)),46+8*i) for i,a in enumerate((.8,2.9))]) # from
put('v_soldier',-22,[mix((V('exec',a,.55,.86,.02,.22),0,0),(V('wrestler',b,.5,1.05,.02,.25),-9,15),(old('block',i%2)[:int(.5*SR)],-14,30)) for i,(a,b) in enumerate(((.9,.4),(3.6,3.3)))]) # from
put('v_historian',-26,[mix((V('jeong',a,.8,1.16,.01,.3),-2,0),(pitch(old('page',i),.95),-6,90)) for i,a in enumerate((.5,1.9))]) # from
put('v_lady',-25,[room(V('egg',a,1.15,1.36,.16,.6),.28,1.3) for a in (.9,2.0)]) # from
put('v_bell',-19,[room(mix((pitch(old('bell'),.52),0,0),(buzz(V('dark',.6+i,1.6,1.05,.1,.8),9,.5),-8,30)),.2,1.2) for i in R(2)]) # from
put('v_haetae',-18,[mix((V('jang',a,1.6,.80,.03,.7),0,0),(V('wrestler',b,1.2,.72,.03,.6),-4,10),(filt(pitch(debris(i),.6),None,1800),-10,60)) for i,(a,b) in enumerate(((.2,.15),(2.0,3.1)))]) # from
put('v_painter',-25,[mix((V('dark',a,1.2,1.42,.12,.5),0,0),(wet(i),-10,220)) for i,a in enumerate((.9,3.0))]) # from
put('v_bulgasari',-17.5,[mix((V('jang',a,1.8,.68,.05,.8),0,0),(fade(pitch(sh(i),.36),.01,.5),-9,40),(V('wrestler',.2+i*2.9,1.2,.6,.04,.6),-5,0)) for i,a in enumerate((.6,1.9))]) # from
put('v_gangcheori',-18.5,[mix((V('imugi',a,1.8,1.16,.08,.6),0,0),(V('dog',1.2,.5,.8,.02,.3),-8,100),(old('fire'),-12,40)) for a in (2.3,4.1)]) # from
put('v_mukwang',-17,[room(mix((V('jang',a,1.9,.6,.08,.9),0,0),(V('dark',.3+a,1.9,.68,.1,.9),-2,0),(V('exec',b,1.2,.66,.05,.6),-5,60)),.24,1.4) for a,b in ((.1,.6),(1.7,2.8))]) # from
# ---------- 신호 없음: tape, glass, neon, steel. Cut from the recordings in raw4 (sessions4.txt says where each came from)
c4=lambda n,a,b:norm(cut(n,a,b,'raw4'))
def V4(n,a,l,r=1.,i=.01,f=.35):return pitch(norm(shape(cut('v_'+n,a,a+l,'raw4'),[(0,0),(i,1),(max(i,l-f),1),(l,0)])),r)
def crush(x,h=9,q=7):y=np.repeat(x[::h],h)[:len(x)];return np.round(y*q)/q
pk=lambda L:(lambda i:L[i%len(L)])
SW=pk([(4.150,4.25),(4.706,4.79),(4.79,4.90),(2.775,2.86),(3.04,3.12),(7.09,7.17),(7.28,7.36),(1.275,1.36)]);sw=lambda i:filt(fade(c4('u_switch',*SW(i)),.001,.05),170)
PL=pk([(.775,.905),(.912,1.02),(1.022,1.17),(1.275,1.40),(1.42,1.56),(1.87,2.05),(6.67,6.85)]);pl=lambda i:filt(fade(c4('u_plate',*PL(i)),.002,.06),170)
SD=pk([(4.34,4.85),(5.52,5.98),(3.02,3.50),(6.28,6.62)]);sld=lambda i:filt(fade(c4('u_plate',*SD(i)),.05,.16),260)
SP=pk([(.28,.345),(.385,.45),(.478,.57),(.60,.665),(.71,.815),(.92,.98),(1.13,1.195),(1.345,1.40),(1.555,1.615),(1.77,1.83),(1.985,2.045),(2.23,2.30),(2.62,3.0),(4.25,4.62),(5.15,5.50),(6.80,7.14),(7.70,8.06)]);slip=lambda i:fade(c4('glx_slip',*SP(i)),.001,.03)
BA=pk([(1.335,1.50),(2.30,2.52),(2.585,2.76),(2.79,2.95),(3.03,3.25),(3.30,3.50)]);bat=lambda i:filt(fade(c4('u_battery',*BA(i)),.002,.09),300)
rl=lambda l=.75:fade(c4('u_relay',1.335,1.335+l),.001,l*.7);nping=lambda l=1.1:shape(c4('u_neon',.745,.745+l),[(0,1),(.12,.8),(l*.6,.35),(l,0)]);nflick=lambda l=1.1:fade(c4('u_neon',.245,.245+l),.004,l*.6)
boxed=lambda x:filt(filt(x,420,2500),420,2500) # out of a small speaker
HIT.update(chain=14,axe=10,punch=8,zap=6,flame=40,spray=60,h_slap=6,w_glass2=10)
# hands on worn switches, tape decks and thin plastic plates: the cards
put('tap',-31,[mix((filt(sw(i),None,4200),0,0),(filt(pitch(tp(i),.72),None,900),-6,0)) for i in R(7)])
put('hover',-41,[fade(filt(sld(i)[int(.08*SR):int(.23*SR)],420,3400),.02,.09) for i in R(4)])
put('tick',-36,[filt(pitch(sw(i+1),1.3),300,5200) for i in R(5)])
put('open',-28,[mix((filt(fade(c4('u_cassette',a,b),.003,.12),110,6500),0,0),(filt(pitch(tp(i),.6),None,700),-10,int((b-a)*480))) for i,(a,b) in enumerate(((1.80,2.33),(3.05,3.42),(3.69,4.06)))])
put('page',-29,[filt(fade(c4('u_cassette',a,b),.01,.12),130,6000) for a,b in ((.27,.55),(.70,1.06),(2.92,3.20),(5.84,6.12))])
put('wipe',-25,[mix((filt(sld(i),None,5200),0,0),(pitch(wh_(i),.9),-3,0),(filt(fade(c4('u_cassette',1.80,2.33),.003,.12),110,5000),-7,260)) for i in R(3)])
put('draw',-31,[mix((filt(pitch(pl(i),.92+.05*(i%3)),None,5200),0,0),(filt(pitch(sld(i),1.25)[:int(.2*SR)],300,3800),-9,0),(filt(pitch(ca(i),.86),110,2400),-7,0)) for i in R(7)])
put('pick',-29.5,[mix((filt(pl(i+2),None,5000),0,0),(filt(pitch(tp(i),.7),None,1800),-8,14)) for i in R(5)])
put('discard',-35,[mix((filt(sld(i),None,3600),0,0),(filt(pitch(pl(i),.9),None,3200),-6,150)) for i in R(4)])
put('shuffle',-29,[mix(*[(filt(pitch(pl(j+i),1.0+.05*(j%4)),None,5200),-1-(j%3),j*52+(j%2)*9) for j in R(9)],(filt(sld(i),None,3600),-6,60)) for i in R(2)])
put('play',-25.5,[mix((pitch(wh(i),.95),-1,0),(filt(pl(i+2),None,4600),-2,62),(pitch(tp(i),.5),-7,95),(filt(rl(.4),None,700),-9,70)) for i in R(6)])
put('burn',-25,[mix((pitch(old('fire'),1.3+.12*i),0,0),(filt(debris(i),1800),-13,40),(slip(12+i),-10,20),(pitch(sld(i),1.1),-9,0)) for i in R(3)])
put('type',-24.5,[mix((filt(sw(i),200,4600),0,0),(filt(old('type',i%7),200,3600),-5,0),(filt(bd(i,.12),None,420),-8,0)) for i in R(7)])
# answers: one plucked silk string, and a neon tube that catches
put('right',-23,[room(mix((pluck(a,.8),-3,0),(pluck(b,1.15),-1,95),(filt(nping(1.0),300),-11,80)),.16) for a,b in [(1,4/3),(9/8,1.5),(4/3,16/9)]])
put('won',-21,[room(mix((pluck(1,.7),-3,0),(pluck(4/3,.7),-2,85),(pluck(1.5,.8),-1,170),(pluck(2,1.4),0,255),(filt(nping(1.6),300),-10,230),(bowl(1.8),-15,200)),.2)])
put('wrong',-26,[mix((low(r,.62),0,0),(filt(bd(i,.2),None,420),-6,0),(filt(slip(i+4),200,2800),-12,0),(filt(slip(i+4),200,2400),-16,90)) for i,r in enumerate((1,.94,.89))])
# a heavy contactor falls shut: something is settled
put('stamp',-20.5,[mix((pitch(rl(.6),r),0,0),(sp(i),-7,0),(filt(bd(i),None,260),-6,0)) for i,r in enumerate((1,1.08,.93,1.04,.97,1.12))])
put('imprint',-23,[room(mix((pitch(rl(.5),1.1),-2,0),(pluck((2,1.5,16/9)[i%3],.9),-9,40),(filt(nping(.9),300),-8,40),(filt(bd(i),None,240),-7,0)),.2) for i in R(4)])
put('carve',-20,[room(mix((nflick(1.3),-3,0),(sb(i+3),-6,210),(sh(i),-11,230),(pluck(1.5,1.2),-8,260),(nping(1.3),-9,480)),.2) for i in R(2)])
# the hero's and the others' tools
CH=pk([(0,.5),(1.28,1.8),(2.575,3.15),(3.80,4.35),(4.93,5.6),(7.13,7.7)]);put('chain',-18,[mix((fade(c4('ax_chain',*CH(i)),.001,.25),0,0),(filt(bd(i),None,260),-8,6)) for i in R(6)])
put('axe',-16.5,[mix((fade(c4('ax_axe',a,a+.7),.001,.45),0,0),(pitch(sl(i),.8),-10,0),(filt(bd(i),None,240),-5,0)) for i,a in enumerate((1.915,3.765,5.655))])
PU=pk([(1.295,1.64),(1.645,2.2),(3.205,3.8),(4.20,4.56),(4.565,5.2)]);put('punch',-16.5,[mix((fade(c4('ax_punch',*PU(i)),.001,.2),0,0),(bd(i),-5,0)) for i in R(5)])
put('flame',-19,[mix((pitch(fade(c4('ax_flame',.33,.33+l),.004,.55),r),0,0),(pitch(old('fire'),1.0+.1*i),-6,60),(filt(pitch(wh(i),.6),None,1800),-5,0)) for i,(l,r) in enumerate(((1.15,1),(1.0,1.13),(1.25,.9)))])
put('zap',-20,[mix((pitch(fade(c4('w_lamps',.385,.72),.001,.22),r),0,0),(slip(12+i),-4,0),(filt(bd(i),None,300),-7,5)) for i,r in enumerate((1,1.14,.9,1.06))])
put('spray',-23,[mix((filt(fade(c4('u_spray',a,a+.2),.002,.04),300),-6,0),(filt(fade(c4('u_spray',b,c),.01,.1),300),0,130)) for a,(b,c) in ((2.84,(5.695,6.20)),(.92,(6.495,6.87)),(2.36,(7.27,7.75)))])
put('soak',-27,[mix((filt(fade(c4('h_eyes',a,a+.5),.01,.2),700,7000),-2,0),(filt(pitch(old('ink',i%5),.8),None,1800),0,0),(filt(pitch(sld(i),.8),900),-9,0)) for i,a in enumerate((2.0,5.3,5.75,2.25))]) # rust eats
put('break',-18,[mix((fade(c4('w_glass',a,a+.9),.001,.6),0,0),(old('shatter',i%3),-3,0),(sh(i),-8,0),(pitch(bd(i),.9),-6,0)) for i,a in enumerate((2.70,3.36,3.60))])
# power, mercy, curses
put('heal',-23,[mix((old('heal',i),0,0),(bowl(1.6),-10,0),(filt(nping(1.2),300),-15,60)) for i in R(3)])
put('power',-23.5,[mix((pitch(old('power'),1+.08*i),-1,0),(filt(shape(pitch(c4('u_charge',.5,2.2),1.3),[(0,0),(.7,1),(1.2,0)]),250),-7,0),(filt(old('drum',i%2),None,900),-7,40),(fade(c4('u_charge',6.215,6.42),.001,.12),-9,760)) for i in R(3)])
put('curse',-23.5,[mix((pitch(old('curse'),1-.07*i),0,0),(sigh(1.2+i,1.2),-7,0),(boxed(shape(c4('glx_modem',a,a+.55),[(0,0),(.05,1),(.4,.6),(.55,0)])),-15,80),(filt(pitch(oh(i),.5),None,400),-7,60)) for i,a in enumerate((4.72,2.1,6.6))])
put('cast',-22,[mix((pitch(old('power'),1.2+.08*i),0,0),(slip(12+i),-9,0),(sr(i,.5),-9,0),(pluck((.75,2/3)[i%2],.9),-11,60)) for i in R(3)])
put('spell',-22,[room(mix((pitch(bowl(1.6),1.0+.125*i),-3,0),(pluck((1,9/8,4/3)[i],1.0),-6,40),(filt(nping(1.3),300),-8,20)),.2) for i in R(3)])
put('energy',-28,[mix((filt(shape(pitch(c4('u_charge',.46,1.7),1.5+.12*i),[(0,0),(.25,.8),(.6,1),(.8,0)]),300),0,0),(pluck((1.5,16/9)[i%2],.7),-8,180)) for i in R(3)])
put('potion',-24,[mix((fade(c4('u_vial',.765,1.02),.001,.1),-2,0),(filt(fade(c4('u_vial',2.84,3.56),.01,.12),120),0,200),(fade(c4('u_vial',4.14,4.9),.002,.5),-9,820),(pluck(2,.8),-16,280))])
# batteries are money, a steel case is a chest
put('coin',-27,[mix((bat(i),0,0),(filt(bd(i,.1),None,400),-14,0)) for i in R(6)])
put('gold',-23,[mix((bat(i),0,0),(bat(i+2),-2,85),(pitch(bat(i+3),1.08),-3,165),(pitch(bat(i+1),.94),-5,260),(filt(rl(.3),None,500),-13,0)) for i in R(4)])
put('relic',-21,[room(mix((shape(c4('u_case',2.35,5.2),[(0,0),(.12,1),(2.85,0)]),-4,0),(bowl(2.6),-2,0),(pluck(1,1.4),-9,60),(pluck(1.5,1.4),-10,200)),.22,1.0)])
put('lock',-26,[mix((fade(c4('u_case',.02,.50),.003,.1),0,0),(fade(c4('u_case',.86,1.2),.005,.1),-3,470))]);put('latch',-19,[mix((fade(c4('u_case',1.27,1.72),.002,.2),0,0),(sh(2),-13,0),(filt(bd(1),None,300),-5,0))])
put('chest',-20,[mix((norm(fade(pitch(cut('chest',3.55,5.2),1.7),.01,.2)),-8,0),(fade(c4('u_case',1.9,5.0),.05,1.9),-3,570),(shape(bowl(3.4),[(0,0),(.35,1),(3.4,1)]),-2,180),(filt(nflick(1.5),200),-12,340),(pluck(1,1.4),-9,360),(pluck(4/3,1.4),-8,470),(pluck(1.5,1.4),-8,580),(pluck(2,1.8),-7,690))])
put('shop',-26,[mix((nflick(1.2),-5,0),(bat(i),-4,190),(filt(fade(c4('u_cassette',5.83,6.1),.002,.1),110),-8,60)) for i in R(3)])
# the course of a fight
put('turn',-24,[mix((pitch(rl(.4),1.15),-4,0),(filt(pitch(dr(i),1.3),90,1600),-2,105)) for i in R(3)])
put('start',-20,[mix((dr(a),0,0),(pitch(dr(1-a),r),-2,240),(nflick(1.0),-11,190),(pitch(sl(s),1.03),-10,470)) for a,r,s in ((0,1.12,3),(1,1.1,1))])
put('boss',-14.5,[room(mix((pitch(dr(0),.7),0,0),(fade(c4('v_king',.3,3.4),.08,1.7),-2,120),(fade(c4('glx_big',.2,1.5),.002,.9),-9,0),(pitch(old('gong'),.62),-10,120),(pitch(oh(2),.45),-3,0)),.22,1.2)])
put('die',-20,[room(mix((fade(c4('w_lamps',.385,1.3),.001,.7),-8,0),(sigh(1.2+i*.9,1.5),-3,0),(filt(bd(i),None,300),-2,0),(pitch(bd(i+2),.8),-3,190),(debris(i),-13,230),(slip(12+i),-12,60)),.2,.9) for i in R(4)])
put('bossdie',-15,[room(mix((fade(c4('v_king',1.5,4.5),.05,1.8),-3,0),(pitch(hv(1),.55),-1,900),(debris(1),-8,1000),(fade(c4('glx_big',.9,4.2),.05,2.4),-7,620),(filt(shape(c4('glx_tape',8.05,9.45),[(0,.2),(.5,1),(1.4,0)]),120),-6,1500)),.25,1.3)])
put('down',-18,[mix((filt(shape(c4('glx_tape',8.05,9.45),[(0,.4),(.4,1),(1.4,0)]),110),0,0),(low(.8,1.4),-3,0),(pitch(dr(0),.7),-2,60),(slip(13),-10,0))])
put('lose',-19,[room(mix(*[(pluck(r,1.9),-2-k*.6,330*k) for k,r in enumerate((1,8/9,.75,2/3,.5))],(filt(shape(c4('glx_tape',7.6,9.45),[(0,0),(.7,.7),(1.1,1),(1.85,0)]),110),-6,900),(pitch(dr(0),.62),-3,1320)),.28,1.3)])
put('rest',-22,[mix((fade(c4('ax_flame',.33,1.1),.01,.5),-11,0),(pitch(old('fire'),.8),-1,120),(old('heal',0),-6,300),(bowl(2.6),-8,250))])
put('whisper',-29,[V4('chorus',a,1.5,1.05,.2,.6) for a in (1.5,3.6)])
# the signal slips
MAX.update(g_big=2.4,g_scene=.9,g_come=.8,x_loss=1.1,x_slice=1.1,x_circuit=1.6,x_onebit=1.2)
put('g_slip',-25,[mix((slip(j),0,0),(slip(j),-3,g),(slip(j+k),-5,g*2)) for j,g,k in ((0,74,1),(2,92,0),(4,110,1),(6,66,0),(8,70,2),(12,210,1),(14,150,1),(10,68,1))])
put('g_tick',-31,[filt(fade(c4('glx_tick',a,b),.001,.04),250) for a,b in ((.335,.46),(.615,.72),(.74,.90))]+[filt(crush(sw(i),7,9),300,6000) for i in (1,2)])
put('g_come',-24,[mix((fade(slip(j)[::-1],.05,.01),0,0),(slip(j+1),-2,int(len(slip(j))/SR*1000)-10)) for j in (12,13,15)])
put('g_scene',-22,[mix((fade(c4('glx_slip',a,a+.62),.002,.28),0,0),(filt(bd(i),None,200),-5,0),(boxed(shape(c4('glx_modem',4.70,5.2),[(0,0),(.05,1),(.5,0)])),-13,110)) for i,a in enumerate((4.25,6.80,2.62))])
put('g_big',-17,[mix((shape(c4('glx_big',.2,2.0),[(0,1),(.7,.8),(1.8,0)]),0,0),(slip(14+i),-5,0),(slip(14+i),-8,230),(filt(shape(pitch(c4('glx_tape',8.05,9.45),r),[(0,.3),(.4,1),(1.4,0)]),110),-7,420)) for i,r in enumerate((.9,1.1))])
put('x_loss',-19,[mix((boxed(fade(c4('glx_modem',4.72,4.86),.002,.02)),-4,0),(boxed(fade(c4('glx_modem',4.90,5.10),.002,.02)),-3,210),(slip(14+i),0,90),(slip(14+i),-3,480),(filt(bd(i),None,220),-5,0)) for i in R(2)])
put('x_slice',-18,[mix((fade(c4('glx_slip',a,a+.6),.001,.3),0,0),(pitch(sl(i),.7),-5,0),(pitch(sl(i+1),.6),-7,140)) for i,a in enumerate((6.80,7.68))])
put('x_circuit',-20,[mix((filt(shape(c4('glx_tape',a,a+1.3),[(0,0),(.08,1),(.9,.8),(1.3,0)]),110),0,0),(slip(12+i),-8,40),(fade(c4('u_charge',6.0,6.42),.002,.15),-10,900)) for i,a in enumerate((1.0,7.9))])
put('x_onebit',-18,[mix((crush(shape(c4('glx_big',a,a+1.0),[(0,1),(.5,.7),(1.0,0)]),14,3),0,0),(filt(bd(i),None,220),-4,0)) for i,a in enumerate((.25,1.2))])
# one place gives way to the next
MAX.update(w_glass=1.2,w_glass2=2.2,w_lift=1.3,w_lift2=1.9,w_stuck=1.1,w_dark=1.2,w_shut=2.0,w_shut2=1.5,w_train=2.1,w_lamps=1.4,h_jaw=1.1,h_jaw2=1.3,h_hands=1.0,h_maw=1.3,h_maw2=1.1,h_eyes=1.2,h_veins=1.4)
put('w_stuck',-17.5,[fade(c4('w_slats',a,a+1.05),.004,.6) for a in (.42,2.54,4.02)])
put('w_shut',-16,[mix((shape(c4('w_shutter',.02,1.9),[(0,.5),(.25,1),(.9,.6),(1.88,0)]),0,0),(filt(bd(1),None,260),-4,300),(pitch(hv(0),.8),-7,290))]);put('w_shut2',-21,[shape(c4('w_shutter',2.9,4.3),[(0,0),(.2,1),(1.0,.9),(1.4,0)])])
put('w_train',-15.5,[shape(c4('w_train',a,a+2.1),[(0,0),(.30,.7),(.62,1),(1.3,.8),(2.1,0)]) for a in (1.7,2.3)])
put('w_lamps',-22,[mix((fade(c4('w_lamps',.385,1.1),.001,.4),0,0),(pitch(fade(c4('w_lamps',.60,.95),.001,.2),1.2),-4,280),(pitch(fade(c4('w_lamps',7.0,7.4),.001,.25),1.06),-3,560),(pitch(fade(c4('w_lamps',.385,.9),.001,.3),.85),-3,820))])
put('w_dark',-20,[mix((fade(c4('w_lamps',.385,1.5),.001,.8),0,0),(filt(shape(pitch(c4('glx_tape',8.05,9.45),.75),[(0,.2),(.3,1),(1.2,0)]),90,1800),-5,0),(filt(bd(0),None,200),-4,0))])
put('w_glass',-20,[mix((filt(fade(c4('w_glass',.72,1.35),.001,.1),150),0,0),(filt(pitch(c4('w_glass',1.9,2.55),1.15),150),-1,430)),mix((filt(fade(c4('w_glass',1.6,2.45),.001,.1),150),0,0),(filt(fade(c4('w_glass',.72,1.0),.001,.1),150),0,600))])
put('w_glass2',-16.5,[mix((fade(c4('w_glass',2.695,4.9),.001,1.0),0,0),(pitch(bd(2),.8),-6,0),(filt(pitch(old('shatter',0),.8),None,6000),-7,10))])
put('w_lift',-19,[mix((shape(c4('w_lift',.1,1.0),[(0,0),(.08,1),(.9,.2)]),-4,0),(fade(c4('w_lift',3.52,4.25),.01,.3),-2,300),(fade(c4('w_lift',5.30,5.75),.002,.25),0,620))]);put('w_lift2',-18.5,[fade(c4('w_lift',4.78,6.65),.004,.6)])
put('h_jaw',-18,[mix((shape(pitch(c4('h_jaw',a,a+1.0),.9),[(0,0),(.25,.7),(.9,1),(1.1,0)]),0,0),(pitch(ro(1),.6),-7,0)) for a in (.4,2.1)])
put('h_bite',-15,[mix((old('bite',0),0,0),(fade(c4('h_jaw',4.95,5.6),.001,.3),-1,(150)),(fade(c4('ax_axe',3.765,4.3),.001,.3),-4,150),(pitch(bd(1),.7),-3,155))])
put('h_jaw2',-20,[mix((fade(c4('h_jaw',3.35,4.6),.01,.4),0,0),(pitch(ro(2),.55),-9,0))])
put('h_hands',-24,[mix((V4('chorus',2.0,1.0,1.1,.3,.4),0,0),(filt(shape(c4('h_hands',a,a+.9),[(0,0),(.2,1),(.9,0)]),400),-5,0)) for a in (2.75,5.75)])
put('h_slap',-19,[mix((fade(c4('h_hands',a,a+.45),.001,.3),0,0),(filt(bd(i),None,320),-4,0)) for i,a in enumerate((1.50,2.575,3.63,4.56,5.56,6.615))])
put('h_maw',-15,[shape(c4('h_maw',1.6,2.9),[(0,0),(.5,.35),(1.05,1),(1.28,.9),(1.3,0)]),shape(pitch(c4('h_maw',.4,1.9),1.12),[(0,0),(.5,.35),(1.05,1),(1.28,.9),(1.33,0)])])
put('h_maw2',-20,[fade(c4('h_maw',3.86,4.9),.004,.5)])
put('h_eyes',-23,[mix((filt(fade(c4('h_eyes',5.1,6.3),.02,.1),350),0,0),(filt(fade(c4('h_eyes',1.95,2.6),.02,.2),350),-2,100)),mix((filt(fade(c4('h_eyes',1.05,1.6),.005,.1),350),0,0),(filt(fade(c4('h_eyes',5.5,6.3),.02,.1),350),0,380))])
put('h_veins',-21,[shape(pitch(c4('h_veins',a,a+1.5),1.12),[(0,0),(.3,.6),(1.0,1),(1.33,0)]) for a in (1.6,5.1)])
# voices: people, strays, and what speaks through them
MAX.update(v_gumiho=1.9,v_imugi=2.3,v_jeongisu=1.7,v_lady=2.2,v_jangsanbeom=2.2,v_tigerghost=1.7)
put('v_wisp',-22,[mix((filt(V4('crow',a,l,r,.01,.16),300),0,0),(old('burn',0)[:int(.5*SR)],-16,0)) for a,l,r in ((.63,.42,1),(1.06,.66,.96),(1.87,.68,.98),(2.79,.62,.94))])
put('v_post',-21,[mix((pitch(V4('welder',a,.42,1,.03,.15),.62),0,0),(V('wrestler',b,1.2,.8,.05,.6),-3,300),(norm(fade(cut('gate_open',c,c+1.0,'raw3'),.02,.4)),-13,0)) for a,b,c in ((.55,.1,1.2),(1.86,3.0,2.4))])
put('v_scare',-22,[mix((boxed(V('exec',a,.65,1.1,.02,.2)),0,70),(filt(fade(c4('glx_tick',.62,.89),.004,.1),300),-10,0),(filt(slip(i+4),300,3000),-13,690)) for i,a in enumerate((.9,3.6))])
put('v_jangsanbeom',-17,[mix((V4('grief',a,1.5,r,.12,.6),-5,0),(V('jang',b,1.5,.84,.35,.7),0,480)) for a,r,b in ((.5,1.45,.1),(2.6,1.3,1.75))])
put('v_imugi',-17.5,[mix((filt(V4('driver',.31,1.5,r,.02,.8),80),0,0),(V4('driver',4.62,1.25,.92,.05,.6),1,620)) for r in (.9,1.02)])
put('v_dark',-20.5,[mix((V('exec',a,1.3,.72,.03,.6),0,0),(room(V('dark',b,1.5,.84,.16,.7),.2,1.1),-3,0),(fade(c4('ax_chain',4.93,5.6),.002,.4),-15,380)) for a,b in ((.56,.15),(2.72,2.3))])
put('v_tigerghost',-21,[mix((V4('idol',a,l,.62,.01,.2),0,0),(V('noble',b,.95,.82,.01,.25),-4,20)) for a,l,b in ((3.95,1.0,.12),(4.95,1.05,1.24))])
put('v_yeongno',-20,[mix((V('exec',a,1.15,1.42,.02,.4),0,0),(V('dog',1.15,.6,1.2,.02,.3),-8,60),(bat(i),-11,500),(bat(i+2),-12,600)) for i,a in enumerate((.8,2.9))])
put('v_jeongisu',-22.5,[filt(V4('radio',a,l,r,.01,.2),200,4200) for a,l,r in ((.25,1.35,.97),(2.95,1.4,.94),(1.95,.85,1.03))])
put('v_gumiho',-22,[filt(V4('idol',a,l,r,i,.25),200,7000) for a,l,r,i in ((.20,1.35,1,.03),(2.78,1.2,1,.01),(4.0,1.25,1.05,.01))])
put('v_lady',-23,[room(mix((V4('chorus',a,1.6,1.0,.2,.7),0,0),(filt(V4('grief',b,1.2,2.0,.2,.6),300),-13,200)),.25,1.2) for a,b in ((1.55,.6),(4.2,3.0))])
beep=lambda l=.36:(lambda t:fade(np.sin(2*np.pi*1000*t+.35*np.sin(2*np.pi*5.5*t))+.18*np.sin(2*np.pi*2000*t),.004,.01))(np.arange(int(l*SR))/SR)*.5
put('v_haetae',-19,[mix((V('wrestler',a,1.2,.74,.03,.6),0,0),(boxed(beep()),-15,260),(filt(rl(.6),None,1200),-8,620)) for a in (.15,3.1)])
put('v_painter',-24,[mix((V('dark',a,1.0,1.42,.12,.5),0,0),(filt(fade(c4('u_spray',b,b+.7),.003,.15),300),-5,0)) for a,b in ((.9,.54),(3.0,2.36))])
put('v_bulgasari',-17.5,[V4('boar',1.14,1.05,.9,.01,.2),mix((V4('boar',2.42,.5,.8,.01,.2),0,0),(V('wrestler',.2,.8,.6,.04,.4),-6,40)),mix((V4('boar',.66,.52,.84,.03,.15),0,0),(V4('boar',2.5,.42,.74,.02,.2),0,420))])
put('v_gangcheori',-19.5,[mix((V4('welder',a,.34,.8,.03,.1),-1,0),(filt(V('wrestler',b,1.3,.86,.03,.6),None,1900),0,420),(fade(c4('ax_flame',.33,1.1),.02,.5),-11,460)) for a,b in ((1.24,.10),(2.50,3.0))])
put('v_mukwang',-16.5,[room(mix((V4('king',a,2.3,r,.08,1.0),0,0),(V4('chorus',1.6,2.0,.7,.2,.8),-9,100)),.2,1.2) for a,r in ((0,1),(1.9,.88))])
# ---------- the last form of the last boss (recordings l_*)
MAX.update(last_voice=2.3,last_crack=1.0,last_idle=1.6,last_ash=3.4)
import filmsound as FS
put('last_crack',-16,[mix((fade(c4('l_rip1',a,a+.34),.002,.18),0,0),(filt(bd(i),None,260),-6,4)) for i,a in enumerate((2.66,2.84,3.10,3.28))])
put('last_voice',-14.5,FS.voices());put('last_idle',-27,FS.idle());put('last_ash',-23,FS.ash())
# whole scenes, cut to the picture, in two channels
for n,x in(('last_film',FS.master(FS.film())),('last_land',FS.master(FS.land(),-14.)),('last_fall',FS.master(FS.fall(),-15.5))):OUT[n]=[x]
# the last form speaks, he answers, and the camera draws back (amalgam.py)
import amalgam as AM
import giant as GV
for i in(1,2,3):OUT[f'last_say{i}']=[GV.side(i) if GV.choice() else AM.over_out(i,AM.LEVEL[i])]
for k in(1,2):OUT[f'last_vow{k}']=[AM.vow_mix(k)]
OUT['last_wide']=[AM.master(AM.wide(),-15.5)]
MAX.update(last_idle=3.2,last_voice=2.3);put('last_idle',-26,FS.idle()+AM.murmur());put('last_voice',-14.5,FS.voices()+AM.roars())
if __name__=='__main__':
    import glob
    for f in glob.glob(D+'out/*'):os.remove(f)
    os.makedirs(D+'out',exist_ok=True);I={};blob=b'';P=[]
    for n,L in OUT.items():
        I[n]=[]
        for i,x in enumerate(L):
            ch=x.ndim;br='128k' if ch==2 else '80k' if n.startswith('v_') or len(x)/SR<=.9 else '96k'
            r=subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac',str(ch),'-i','-','-c:a','libmp3lame','-b:a',br,'-write_xing','0','-id3v2_version','0','-map_metadata','-1','-f','mp3','-'],input=x.astype('float32').tobytes(),capture_output=True);I[n].append([len(blob),len(r.stdout)]);blob+=r.stdout
        P.append((n,len(L),round(max(len(x) for x in L)/SR,2),round(np.mean([loud(x if x.ndim==1 else x.mean(1)) for x in L]),1),round(max(np.abs(x).max() for x in L),2)))
    open('/home/claude/g/app/audio/sfx.mp3','wb').write(blob);json.dump(I,open('/home/claude/g/app/data/sfx.json','w'),separators=(',',':'))
    print(len(I),'sounds',sum(map(len,I.values())),'takes',len(blob)//1024,'KB');print(' '.join(f'{n}:{c}x{l}s/{v}/{p}' for n,c,l,v,p in P))

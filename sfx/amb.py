# amb.py: the air of each place, woven from the same recordings. Every loop is 18 s long and has no seam.
import sys,os,subprocess,json
sys.path.insert(0,'/home/claude/g/sfx')
from mixlib import *
P=18.0;N=int(P*SR);R=np.random.default_rng(21)
def blank():return np.zeros((2,N))
def add(o,x,t,g=0,pan=0,rev=0,rt=1.6):
    """put a sound at second t; what runs over the end comes in again at the start"""
    if rev:x=room(x,rev,rt,2600)
    x=x*10**(g/20);k=int(t*SR)%N;L,Rr=np.cos((pan+1)*np.pi/4),np.sin((pan+1)*np.pi/4);i=0
    while i<len(x):
        m=min(len(x)-i,N-k);o[0,k:k+m]+=x[i:i+m]*L;o[1,k:k+m]+=x[i:i+m]*Rr;i+=m;k=0
def grains(src,rate,ln,g=0,var=6,lo=None,hi=None,pr=(.8,1.25),spread=.9,swell=None):
    """a cloud of small pieces: src is a list of recordings"""
    o=blank();n=int(P*rate)
    for i in range(n):
        s=src[R.integers(len(src))];l=int(R.uniform(*ln)*SR);a=R.integers(0,max(1,len(s)-l-1));x=pitch(s[a:a+l],R.uniform(*pr));w=np.sin(np.pi*np.linspace(0,1,len(x)))**1.2;t=(i+R.uniform(0,1))/rate;v=g+R.uniform(-var,0)
        if swell:v+=swell*(np.sin(2*np.pi*t/P*2+1)+.6*np.sin(2*np.pi*t/P*5+2))/1.6
        add(o,x*w,t,v,R.uniform(-spread,spread))
    if lo or hi:
        z=np.concatenate([o,o,o],1);z=np.stack([filt(c,lo,hi) for c in z]);o=z[:,N:2*N]
    return o
def save(n,o,L):
    m=o.mean(0);g=10**((L-loud(np.concatenate([m,m[:SR]])))/20);o=o*g;pk=np.abs(o).max()
    if pk>.7:o=np.tanh(o/pk*1.3)/np.tanh(1.3)*.7
    f=np.concatenate([o[:,-int(.25*SR):],o,o[:,:int(.45*SR)]],1);p=f'/home/claude/g/app/audio/amb_{n}.mp3'
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-c:a','libmp3lame','-b:a','96k','-write_xing','0','-id3v2_version','0','-map_metadata','-1',p],input=f.T.astype('float32').tobytes(),check=True);print(n,os.path.getsize(p)//1024,'KB',round(loud(f.mean(0)),1),'peak',round(float(np.abs(f).max()),2))
wetw=[norm(cut('splat2',.95,2.4)),norm(cut('splat2',5.1,7.0)),norm(cut('splat2',7.7,8.4))]
air=[norm(cut('foxfire',2.0,9.0))];brush=[norm(cut('stroke',a+.05,a+.45)) for a in(.18,2.7,4.14,6.05,7.1)];br2=[norm(cut('dissolve',2,8))]
taps=[norm(cut('taps',a,a+.12)) for a in(.39,1.93,3.47,7.17,13.66,15.52,16.83,20.97)];silk=[norm(cut('silk',a-.1,a+.2)) for a in(.79,3.68,4.9,7.31,8.55,10.07)]
creak=[norm(fade(cut('chest',a,b),.02,.15)) for a,b in((2.85,3.9),(3.6,4.7),(4.2,5.3))];page=[old('page',i) for i in range(3)];coin=[old('coin',i) for i in range(4)];crack=[norm(cut('woodfall',a,a+.5)) for a in(2.9,8.3,9.4,10.4,12.8)];fire=[old('fire')]
wind=lambda g,hi,sw,pr=(.42,.6):grains(air,2.2,(2.2,3.4),g,2,60,hi,pr,.7,sw)
def drips(o,n,g,rev=.8,pr=(2.2,3.4)):
    for i in range(n):add(o,pitch(taps[R.integers(8)],R.uniform(*pr)),R.uniform(0,P),g+R.uniform(-7,0),R.uniform(-.9,.9),rev,1.8)
# 1 the drowned alleys: rain on roofs, drips from the eaves, water below
o=grains(wetw,95,(.03,.11),-8,9,700,9000,(1.1,1.9))+grains(brush,14,(.25,.4),-15,4,900,8000,(.9,1.3))+wind(-14,420,5);drips(o,26,-13,.35,(1.4,2.6));save('act1',o,-37)
# 2 the severed market: wind under the awnings, cloth that flaps, wood that gives, a coin somewhere
o=wind(-6,900,7,(.5,.8))+grains(brush,5,(.3,.45),-24,6,500,5000,(.6,.9),swell=4)
for t in(1.2,4.9,5.4,9.8,13.1,16.0):add(o,filt(pitch(silk[R.integers(6)],R.uniform(.42,.6)),None,2200),t,-13+R.uniform(-5,0),R.uniform(-.8,.8),.3)
for t,i in((3.1,0),(8.0,1),(14.6,2)):add(o,filt(pitch(creak[i],.5),None,1600),t,-19,R.uniform(-.9,.9),.35)
add(o,pitch(coin[1],1.1),11.6,-33,.7,.8,1.8);save('act2',o,-37)
# 3 the wordless palace: a big empty hall breathing, far drips, a sheet of paper that slides
o=grains(br2,1.8,(2.5,3.6),-6,2,50,520,(.32,.46),.6,3)+wind(-17,700,4);drips(o,9,-16,1.2)
for t,i in((2.4,0),(10.7,2)):add(o,filt(pitch(page[i],.75),None,3000),t,-24,(-.7,.8)[i//2],.9,2.2)
add(o,filt(pitch(old('gong'),.45),None,700),6.0,-24,0,.8,2.4);save('act3',o,-38)
# the fire
o=grains(fire,9,(.05,.3),-6,9,900,11000,(.8,1.5))+grains(crack,5,(.02,.07),-9,9,1400,None,(1.1,2.2))+grains(fire,3,(.6,1.0),-9,2,60,380,(.4,.6))+wind(-20,380,3);save('rest',o,-34)
# the peddler: rain outside the cloth, a lantern that swings, small things knocking
o=grains(wetw,60,(.03,.1),-14,8,500,3200,(1.0,1.6))+wind(-15,380,4)
for t,i in((1.5,0),(5.8,1),(10.4,0),(15.0,2)):add(o,filt(pitch(creak[i],.8),500,3500),t,-23,.5,.25)
for t in(3.3,7.7,12.2,12.45,16.6):add(o,pitch(taps[R.integers(8)],R.uniform(.7,1.2)),t,-20+R.uniform(-4,0),R.uniform(-.6,.6),.3)
add(o,coin[0],8.9,-31,-.4,.4);save('shop',o,-37)
# the mountain: leaves, wind, a drop
o=grains(brush,16,(.28,.42),-9,6,1200,7000,(.7,1.15),.9,6)+wind(-9,620,6);drips(o,6,-24,.9);save('forest',o,-37)
# under the water and by the well
o=grains(wetw,8,(.4,.9),-7,5,70,620,(.4,.62))+grains(br2,1.6,(2.4,3.4),-10,2,50,420,(.35,.5),.6,3);drips(o,16,-13,1.2,(1.3,2.4));save('water',o,-37)
# the title: high wind, paper, a bell far below
o=wind(-6,1000,7,(.45,.75))
for t,i in((2.0,0),(6.6,1),(12.4,2),(15.5,0)):add(o,filt(pitch(page[i],.9),300,4000),t,-21,R.uniform(-.8,.8),.4)
add(o,filt(pitch(old('bell'),.6),None,900),9.2,-23,-.2,1.0,2.4);save('title',o,-37)

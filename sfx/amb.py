# amb.py: the air of each place: a recorded loop (raw4/a_*) with small things woven in. Every loop is 19 s long and has no seam.
import sys,os,subprocess,json
sys.path.insert(0,'/home/claude/g/sfx')
from mixlib import *
P=19.0;N=int(P*SR);R=np.random.default_rng(21)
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
r4=lambda n,a,b:norm(cut(n,a,b,'raw4'))
def bed(n,g=0):
    """the recorded air, in stereo: the other ear hears the same loop from another moment"""
    z=load(f'raw4/{n}.mp3');X=len(z)-N;x=z[:N].copy();w=np.linspace(0,np.pi/2,X);x[:X]=x[:X]*np.sin(w)+z[N:]*np.cos(w) # its last second runs over its first
    x=x/np.sqrt((x**2).mean())*.1*10**(g/20);y=np.roll(x,int(7.3*SR));return np.stack([x*.86+y*.5,y*.86+x*.5])
def far(x,hi=900,t=2.2):return filt(room(x,.9,t,min(hi*2,2600)),None,hi)
slip=lambda a,b:fade(r4('glx_slip',a,b),.002,.03);horn=r4('v_driver',.35,2.6);lamp=r4('w_lamps',1.2,6.8);relay=r4('u_relay',1.335,2.1);chain=[r4('ax_chain',a,b) for a,b in ((1.28,1.8),(3.8,4.35),(7.13,7.7))];tick=[r4('glx_tick',a,b) for a,b in ((.335,.46),(.615,.72),(.74,.90))]
caw=[r4('v_crow',.63,1.05),r4('v_crow',1.87,2.5)];train=r4('w_train',.3,6.8);dogs=norm(cut('v_dog',.70,1.75,'raw3'))
# 1 the flooded alleys: rain on tin, drips, a loose chain, a stray dog somewhere
o=bed('a_alley');drips(o,22,-16,.35,(1.4,2.6))
add(o,far(dogs,1500),5.2,-15,-.8);add(o,far(pitch(dogs,1.1),1300),6.3,-19,-.8)
for t,i in((2.1,0),(9.4,1),(15.8,2)):add(o,filt(pitch(chain[i],.8),None,2600),t,-25+R.uniform(-3,0),R.uniform(-.8,.8),.35)
add(o,fade(lamp[:int(3*SR)],.5,1.2),11.5,-24,.7);add(o,slip(4.25,4.62),14.6,-33,.7);save('act1',o,-37)
# 2 the market under the ground: dead rails, a tube that buzzes, a train that is not there
o=bed('a_under');drips(o,12,-15,1.0)
add(o,far(train,260,3.0),8.0,-9,-.3);add(o,fade(lamp[:int(4.5*SR)],.3,1.0),1.5,-22,.6);add(o,tick[1],1.45,-25,.6,.3);add(o,tick[2],6.0,-26,.6,.3)
for t,i in((4.2,0),(12.8,1),(17.5,2)):add(o,filt(pitch(creak[i],.5),None,1600),t,-21,R.uniform(-.9,.9),.35)
save('act2',o,-37)
# 3 the hall of machines: a hum that does not stop, relays, something large that turns in its sleep
o=bed('a_server');
for t,g in((2.2,0),(2.45,-4),(7.9,-2),(13.3,-1),(13.5,-5),(18.0,-3)):add(o,pitch(tick[R.integers(3)],R.uniform(.7,1.1)),t,-25+g,R.uniform(-.9,.9),.9,2.2)
add(o,filt(pitch(relay,.8),None,1400),10.2,-21,.5,.9,2.4);add(o,far(r4('v_king',.2,4.4),420,3.0),4.4,-17,-.2);add(o,slip(6.80,7.14),16.2,-36,-.6,.5);save('act3',o,-38)
# the fire in the oil drum
o=bed('a_fire',-2)+grains(fire,6,(.05,.3),-12,9,900,9000,(.8,1.4));save('rest',o,-34)
# the light seller: a tube that hums, a radio between two stations, glass
o=bed('a_shop');add(o,fade(lamp,.6,1.0),.4,-21,-.5);add(o,fade(lamp,.6,1.0),10.0,-23,-.5)
for t,g,l in((3.4,-24,1.3),(12.6,-26,1.6)):add(o,filt(filt(fade(r4('v_radio',.25,.25+l),.3,.5),600,2400),600,2400),t,g,.7,.2)
for t in(6.1,6.28,15.7):add(o,filt(fade(r4('u_vial',4.14,4.5),.002,.2),900),t,-31+R.uniform(-3,0),-.2,.3)
save('shop',o,-37)
# the roofs: wind in the cables, a crow
o=bed('a_roof');add(o,far(caw[0],2200),4.0,-20,.8);add(o,far(caw[1],2000),12.6,-22,-.7);save('forest',o,-37)
# the drowned tunnel, and the telephone with no line
o=bed('a_sub');drips(o,14,-14,1.2,(1.3,2.4));add(o,far(train,200,3.0),9.0,-13,.3);save('water',o,-37)
# the title: a silent city from above, one horn far below
o=bed('a_roof');add(o,far(horn,420,3.2),7.2,-16,-.3);add(o,fade(lamp[:int(3.4*SR)],.4,1.2),13.5,-27,.5);add(o,slip(5.15,5.50),16.6,-34,.5);save('title',o,-37)

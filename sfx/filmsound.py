# filmsound.py: the sound of the film in which the last administrator becomes everybody (app/js/last.js). Cut by hand to its pictures, in two channels.
# Times are seconds after the first picture. Only recordings: cut, turned around, slowed down, torn and laid over each other. mix.py puts the result with the others.
from mixlib import *
# the cuts of the film (CUT in last.js, minus 20.05)
CUTS=dict(hit=0,dark=.31,k1=.47,k1b=1.31,chim=1.80,c1=1.94,muk=2.37,k2=2.48,eun=2.75,k2b=2.85,c2=3.25,k3=3.67,c3=4.50,k4=4.95,c5=5.55,k5=5.90,nat=6.30,c4=6.41,storm=7.10,card=7.57)
r0=lambda n,a,b:norm(cut(n,a,b,'raw'));r2=lambda n,a,b:norm(cut(n,a,b,'raw2'));r3=lambda n,a,b:norm(cut(n,a,b,'raw3'));r4=lambda n,a,b:norm(cut(n,a,b,'raw4'))
rev=lambda x:x[::-1].copy()
def crush(x,h=9,q=7):y=np.repeat(x[::h],h)[:len(x)];return np.round(y*q)/q
def tight(x,th=.5,pre=.004):
    """the blow comes right at the start, whatever leads up to it is cut off"""
    e=env(x,3);i=int(np.argmax(e>e.max()*th))*int(SR*.003);return fade(x[max(0,i-int(pre*SR)):],.0012,.01)
class Tape:
    def __init__(s,T):s.n=int(T*SR);s.x=np.zeros((s.n,2));s.w=np.zeros((s.n,2))
    def put(s,x,t,g=0,p=0,w=0,wide=0):
        """x at t seconds, g dB, p left -1 to right 1, w how much of it goes into the hall, wide: the other ear hears it so many ms later"""
        a=(p+1)*np.pi/4;L,R=np.cos(a)*1.2,np.sin(a)*1.2;k=int(t*SR);v=10**(g/20)
        for c,m,o in((0,L,0),(1,R,int(wide*SR/1000))):
            i=k+o;y=x[:max(0,s.n-i)]*v*m;s.x[i:i+len(y),c]+=y;s.w[i:i+len(y),c]+=y*w
    def out(s,gate=None,t=1.5,dark=3600):
        n=int(t*SR);y=s.x.copy()
        for c in(0,1):
            h=np.random.default_rng(11+c).standard_normal(n)*np.exp(-np.arange(n)/SR*6.9/t);h=filt(h,110,dark);h[:int(.012*SR)]=0;h/=np.sqrt((h**2).sum());y[:,c]+=sg.fftconvolve(s.w[:,c],h)[:s.n]
        if gate:
            for a,b in gate:i,j=int(a*SR),int(b*SR);k=int(.004*SR);y[i:j]=0;y[i-k:i]*=np.linspace(1,0,k)[:,None]
        return y
sub=lambda r=.62,l=.9,hi=150:norm(fade(tight(filt(pitch(r0('drum',.22,.30+l*r*1.2),r),None,hi,3),.35,.002)[:int(l*SR)],.0012,l*.8,1.8))
boomy=lambda i=1,r=.6,l=1.1:norm(fade(tight(pitch(r2('heavy',(.02,2.66,5.7,8.5,11.35)[i],(1.0,3.9,6.6,9.5,12.5)[i]),r),.6)[:int(l*SR)],.001,l*.85,2.))
knock=lambda i=0,l=.3:norm(fade(tight(r2('body',(.10,1.60,3.02,4.55,6.10,7.73,9.48,11.38)[i%8],(.10,1.60,3.02,4.55,6.10,7.73,9.48,11.38)[i%8]+l+.08),.5,.002)[:int(l*SR)],.0008,l*.7))
crack=lambda i,r=1.:fade(tight(pitch(r4('l_rip2',(1.665,1.855,2.07,2.20,2.39,2.49,2.53)[i%7],(1.665,1.855,2.07,2.20,2.39,2.49,2.53)[i%7]+.13),r),.5,.002),.0006,.07)
slip=lambda i,l=.1,r=1.:fade(pitch(r4('glx_slip',(.26,.47,.66,.90,1.13,1.34,1.55)[i%7],(.26,.47,.66,.90,1.13,1.34,1.55)[i%7]+l*r),r),.0006,.012)
def syllable(T,t,lo=1.,g=0):
    """the game drops out for one syllable: a blow, a broken bit of noise, and then nothing, so that the choir stands alone"""
    T.put(sub(.62*lo,.5),t,g+1);T.put(knock(2,.16),t,g-3);T.put(fade(crush(r4('glx_big',.24,.24+.1),int(11/lo),4),.0005,.05),t,g-4,0,0,7)
def gulp(a,b,n='glx_big',s=.25,hp=180):
    """everything is sucked into the next picture: a recording turned around"""
    l=b-a;x=rev(fade(filt(r4(n,s,s+l),hp),.001,l*.97,2.2));return norm(x)
def film():
    C=CUTS;T=Tape(8.0)
    # the last blow goes through him, and the picture tears
    T.put(sub(.7,.6),0,0);T.put(fade(pitch(r3('tear',.66,1.02),.86),.001,.12),0,-3,-.25,.2,9);T.put(slip(0,.3,.82),.01,-5,.3);T.put(shape(pitch(r4('glx_tape',8.3,9.2),1.9),[(0,1),(.3,.5),(.45,0)]),.02,-9,0,.3)
    # dark: one deep blow that rings on
    T.put(boomy(3,.5,.75),C['dark'],-2,0,.45);T.put(sub(.5,.95,110),C['dark'],1)
    # he falls on his knees. The cables above him tighten
    T.put(knock(5,.3),C['k1']+.02,-5,.1,.5);T.put(knock(6,.3),C['k1']+.16,-9,-.1,.5);T.put(fade(pitch(r3('cloth',.42,1.1),.8),.02,.4),C['k1'],-12,.1,.2);T.put(shape(pitch(r4('h_jaw',.9,1.6),.6),[(0,0),(.3,.7),(.9,1),(1.15,0)]),C['k1']+.12,-15,.45,.5,13)
    T.put(shape(pitch(r4('v_grief',.3,1.05),.44),[(0,0),(.25,.8),(.9,1),(1.5,.25),(1.7,0)]),C['k1']+.08,-10,0,.5)
    # closer. Something moves under the robe; for a blink it is himself who kneels there
    T.put(crack(0,.8),C['k1b']+.01,-8,-.15,.4);T.put(crack(3,.7),C['k1b']+.13,-11,.2,.4)
    for a,i in((1.516,2),(1.66,4)):T.put(slip(i,.05,1.2),a,-9,(-.4,.4)[i==4])
    T.put(fade(crush(pitch(r4('v_grief',.3,.45),.9),7,5),.002,.02),1.52,-10,0,0,9)
    T.put(gulp(1.12,C['chim']),1.12,-9,0,0,11)
    syllable(T,C['chim'])
    # his face. He screams, and the scream changes its owner together with the picture
    s=shape(filt(pitch(r4('l_let2',.12,.62),.92),220,2600),[(0,.5),(.06,1),(.40,1),(.43,.6)]);q=fade(crush(filt(pitch(r4('l_let2',.3,.72),1.28),300),5,6),.001,.003)
    for a,b in((.02,.129),(.214,.267),(.397,.43)):T.put(fade(s[int(a*SR):int(b*SR)],.002,.003),C['c1']+a,-5,0,.16,6)
    for a,b in((.129,.214),(.267,.397)):T.put(q[int((a-.129)*SR):int((b-.129)*SR)],C['c1']+a,-4,0,0,10)
    for i,a in enumerate((.03,.14,.22,.31,.36)):T.put(fade(pitch(r2('splat2',.82+.21*i,.90+.21*i),.7),.002,.05),C['c1']+a,-9+i,(-.5,.5)[i%2])
    syllable(T,C['muk'],.9)
    # his back swells. Bones give way, faster and faster
    T.put(shape(pitch(r4('l_cloth1',1.35,1.75),.9),[(0,.3),(.27,1),(.28,0)]),C['k2'],-4,0,.2,12)
    for i,a in enumerate((.02,.10,.165,.215,.25)):T.put(crack(i,.9+.06*i),C['k2']+a,-7+i*.8,(-.4,.35,-.2,.45,0)[i],.25)
    syllable(T,C['eun'],.8)
    # the faces: many people under one cloth, and they want out
    m=r4('l_cloth1',2.45,3.2);m2=r4('l_cloth2',.05,.6);T.put(shape(m,[(0,.35),(.36,1),(.40,0)]),C['k2b'],-2,-.35,.2);T.put(shape(pitch(m2,1.12),[(0,.3),(.36,1),(.40,0)]),C['k2b'],-4,.4,.2);T.put(shape(filt(r3('tear',1.2,1.6),900),[(0,0),(.38,.8),(.4,0)]),C['k2b'],-15,0,0,8)
    for i,a in enumerate((.05,.16,.24,.33)):T.put(fade(pitch(r4('h_hands',(1.49,2.56,3.62,4.55)[i],(1.49,2.56,3.62,4.55)[i]+.16),.8),.001,.1),C['k2b']+a,-8+i,(.5,-.5,.25,-.3)[i],.2)
    # fingers from inside: thread after thread
    for i,a in enumerate((.01,.075,.13,.175,.21,.24,.265,.285,.30)):T.put(fade(pitch(r4('h_jaw',(3.44,3.60,3.68,3.84,3.99,4.20,4.24,4.48,4.78)[i],(3.44,3.60,3.68,3.84,3.99,4.20,4.24,4.48,4.78)[i]+.07),.85),.0006,.04),C['c2']+a,-9+i*.7,(-1)**i*.45,.1)
    T.put(shape(filt(pitch(r0('roar',3.1,3.5),.7),None,700),[(0,.2),(.34,1),(.36,0)]),C['c2'],-9,0,0)
    T.put(gulp(C['c2']+.03,C['k3']-.035,'glx_big',.25,120),C['c2']+.03,-3,0,0,9)
    # END. It breaks out of him
    k=C['k3'];T.put(norm(fade(tight(r3('gate_slam',.02,2.2),.5,.002),.0006,1.4)),k,3,0,.45);T.put(knock(7,.3),k,1);T.put(sub(.46,1.5,120),k,5);T.put(boomy(2,.62,1.2),k,0,0,.3)
    T.put(fade(r4('l_rip2',1.655,2.62),.0006,.1),k+.005,1,-.5,.3);T.put(fade(r4('l_rip1',2.63,3.5),.0006,.2),k+.03,0,.55,.3);T.put(fade(pitch(r3('tear',.66,1.5),.72),.001,.5),k,-5,0,.2,14)
    T.put(fade(filt(r0('shatter',.03,1.3),1400),.001,.8),k+.05,-10,.3,.4,17);T.put(fade(filt(r2('woodfall',.9,1.8),500),.01,.6),k+.12,-13,-.3,.3)
    T.put(shape(filt(pitch(r4('l_scream1',.2,1.6),.5),None,1100),[(0,0),(.25,.3),(.80,1),(.83,0)]),k,-5,0,.2,10)
    # the mouth tears open
    for i,a in enumerate((.0,.07,.15,.21,.29,.34,.39)):T.put(fade(pitch(r4('h_jaw',(4.78,5.0,5.22,5.40,6.20,4.20,5.0)[i],(4.78,5.0,5.22,5.40,6.20,4.20,5.0)[i]+.12),.62),.0006,.08),C['c3']+a,-4+i*.5,(-1)**i*.3,.25)
    T.put(shape(filt(pitch(r0('roar',1.5,2.3),.8),None,1600),[(0,.1),(.40,1),(.44,0)]),C['c3'],-4,0,.15,8);T.put(shape(pitch(r2('splat2',5.1,5.5),.55),[(0,1),(.3,.6),(.44,0)]),C['c3'],-10,0)
    # it crawls out: one hand, the other hand
    for t,p,i in((.015,-.6,1),(.30,.6,4)):
        t+=C['k4'];T.put(boomy(i,.66,.5),t,0,p,.35);T.put(sub(.55,.45),t,0,p*.3);T.put(fade(filt(r2('shield',.02,.5),900),.001,.3),t,-17,p,.5);T.put(knock(3,.2),t,-3,p)
    for i,a in enumerate((.13,.19,.43,.48,.54)):T.put(crack(i+2,.72),C['k4']+a,-6,(.3,-.2,.5,-.5,0)[i],.3)
    T.put(shape(r4('l_lunge1',.02,.62),[(0,0),(.55,1),(.6,0)]),C['k4']+.02,-5,0,.1,14)
    # the phones open their eyes
    T.put(fade(pitch(r4('h_eyes',5.05,6.16),3.1),.002,.01),C['c5'],-1,0,.1,11);T.put(fade(r4('l_phones',.045,.30),.0006,.05),C['c5']+.005,-6,-.5,.1);T.put(fade(pitch(r4('l_phones',.19,.29),1.3),.0006,.04),C['c5']+.16,-6,.6,.1);T.put(shape(pitch(r4('l_phones',1.4,2.3),2.4),[(0,0),(.33,1),(.35,0)]),C['c5'],-7,0,0,9)
    # the wings
    k=C['k5'];w=pitch(r0('whoosh',1.72,2.2),.62);T.put(w,k-.30,1,-.3,.3,18);T.put(pitch(r0('whoosh',6.62,7.0),.5),k-.33,0,.35,.3);T.put(sub(.55,.5),k+.01,0);T.put(fade(r4('l_wings1',2.55,3.1),.004,.12),k,-4,.2,.2,15)
    for a,i in((.136,3),(.288,5)):T.put(slip(i,.055,.9),k+a,-7,(-.3,.3)[i==5])
    syllable(T,C['nat'],.7,1)
    # it screams at you
    a=r4('l_scream1',.04,1.0);b=r4('l_scream2',.335,1.3);y=Tape(1.3);y.put(a,0,0,-.35);y.put(b,0,-2,.45);y.put(filt(pitch(r0('roar',6.2,7.2),.72),None,500),0,0);z=sat(y.x/np.abs(y.x).max(),2.0)
    n=int((C['storm']-C['c4'])*SR);g=np.interp(np.arange(n)/SR,[0,.03,.2,.69],[.5,.9,.82,1.15])[:,None];i=int(C['c4']*SR);T.x[i:i+n]+=z[:n]*g*.95;T.put(sub(.6,.6),C['c4'],0)
    # and is torn to pieces, one for every face it puts on
    for j,(r,h,p) in enumerate(((1.,3,0),(.7,7,-.7),(1.3,4,.7),(.56,10,-.3),(1.6,6,.3))):
        t=C['storm']+j*.094;c=pitch((a if j%2 else b)[int((.3+.1*j)*SR):],r)[:int(.088*SR)];T.put(fade(crush(sat(norm(c),2.4),h,7),.0006,.004),t,-1,p,0,3);T.put(knock(j,.08),t,-4,-p);T.put(slip(j,.07,1.),t,-9,-p)
    # then nothing. Only the choir
    return T.out(gate=[(C['card'],8.0)])[:int(7.62*SR)]
def land():
    """it lands, and the band comes back"""
    T=Tape(3.9);T.put(norm(fade(tight(r3('gate_slam',.02,3.6),.5,.002),.0006,2.6)),0,3,0,.5);T.put(knock(0,.3),0,1);T.put(sub(.44,1.9,115),0,6);T.put(boomy(0,.5,1.6),0,1,-.2,.4);T.put(boomy(4,.56,1.5),.012,0,.3,.4);T.put(fade(filt(r0('shatter',.03,1.4),900),.001,1.0),.02,-9,.4,.4,15);T.put(fade(r2('woodfall',.15,1.9),.002,1.3),.06,-10,-.35,.3)
    a=shape(pitch(r4('l_scream1',.05,2.5),.74),[(0,0),(.12,.5),(.35,1),(1.5,.8),(2.9,0)]);b=shape(pitch(r0('roar',4.45,5.95),.66),[(0,0),(.1,.8),(1.2,1),(2.2,0)]);c=shape(pitch(r4('l_scream2',.34,2.4),.60),[(0,0),(.2,.7),(1.4,.7),(3.2,0)])
    T.put(a,.09,-2,-.3,.25);T.put(b,.06,0,0,.2);T.put(c,.12,-5,.5,.25);w=pitch(r0('whoosh',1.72,2.2),.45);T.put(w,.35,-6,-.5,.3,20);T.put(pitch(r0('whoosh',2.7,3.1),.5),.9,-10,.5,.3,20)
    for i in range(9):T.put(fade(pitch(r2('woodfall',(3.0,3.5,8.1,10.4,11.2,12.7,3.9,9.2,10.9)[i],(3.0,3.5,8.1,10.4,11.2,12.7,3.9,9.2,10.9)[i]+.3),.8),.001,.2),.5+i*.21,-17-i*.8,(-1)**i*.6,.3)
    return T.out(t=2.2)
def fall():
    """the end: its scream is torn into nine pieces, one for every face that shows, then the body bursts, and everybody breathes out while the machines run down"""
    T=Tape(7.0);S=[0,.12,.212,.304,.396,.488,.58,.65,.72,.79];E=S[1:]+[.86];a=r4('l_scream1',.1,3.);b=r4('l_scream2',.34,3.);q=r4('l_lunge2',.3,2.2)
    for j,(u,v) in enumerate(zip(S,E)):
        x=(a,b,q)[j%3];c=pitch(x[int(.18*j*SR):],(.84,1.1,.7,1.3,.6,.95,1.5,.62,1.2,.8)[j])[:int((v-u-.006)*SR)];T.put(fade(sat(norm(c),1.8) if j%3 else crush(sat(norm(c),2.),2+j,8),.0006,.004),u,-2+.12*j,(0,-.6,.6,-.3,.5,0,-.7,.7,-.4,.4)[j],.05,4);T.put(knock(j,.07),u,-5,0)
    T.put(sub(.6,.5),0,1);k=.86;T.put(norm(fade(tight(r3('gate_slam',.02,2.6),.5,.002),.0006,1.9)),k,1,0,.5);T.put(sub(.42,1.6,110),k,4);T.put(boomy(2,.5,1.2),k,-1,0,.4);T.put(fade(r4('l_rip2',1.655,2.62),.0006,.3),k+.004,-3,-.4,.35);T.put(fade(filt(r0('shatter',.03,1.4),900),.001,1.),k+.02,-7,.4,.5,15)
    for i in range(14):T.put(fade(pitch(r0('shatter',(.62,.80,.95,1.05,1.2,1.35,1.62)[i%7],(.62,.80,.95,1.05,1.2,1.35,1.62)[i%7]+.14),.9+.05*i),.0006,.1),k+.25+.11*i+.02*(i%3),-16-i*.7,(-1)**i*.7,.5)
    o=shape(r4('l_let1',1.0,5.4),[(0,0),(.35,.75),(1.1,1),(2.6,.8),(4.35,0)]);o2=shape(filt(pitch(r4('l_let2',1.7,6.4),.86),None,5200),[(0,0),(.5,.6),(1.4,.9),(3.4,.5),(5.0,0)]);T.put(o,k+.12,-2,-.35,.4,16);T.put(o2,k+.2,-5,.4,.4);T.put(shape(pitch(r4('l_cloth2',.05,.75),.62),[(0,0),(.3,1),(1.1,0)]),k+.5,-7,.1,.7)
    w=r4('glx_tape',5.0,9.2);n=len(w);ix=np.cumsum(np.interp(np.arange(int(3.6*SR))/SR,[0,3.6],[1.15,.12]));w=np.interp(ix[ix<n-1],np.arange(n),w);T.put(shape(filt(w,70,1500),[(0,.2),(.4,1),(2.4,.5),(3.5,0)]),k+.1,-8,0,.3,12)
    return T.out(t=2.6,dark=4200)
def voices():
    """how it sounds when it moves: it draws in air with all its mouths, and then it roars. Three ways"""
    air=lambda l:shape(r4('l_lunge1',.02,.02+l),[(0,0),(l*.9,1),(l,.2)])
    a=mix((air(.34),-7,0),(shape(pitch(r0('roar',3.06,3.9),.78),[(0,0),(.03,1),(.45,.8),(1.05,0)]),0,330),(shape(pitch(r4('l_scream1',.06,1.2),.82),[(0,0),(.05,1),(.5,.6),(1.3,0)]),-5,330))
    b=mix((air(.30),-8,0),(shape(pitch(r4('l_lunge2',.12,1.7),.84),[(0,0),(.05,1),(.6,.7),(1.5,0)]),0,290),(shape(pitch(r0('roar',1.5,2.4),.66),[(0,0),(.04,1),(.7,.6),(1.3,0)]),-3,290))
    q=pitch(r4('l_scream2',.34,1.5),.8);p=q[:int(.085*SR)];st=np.concatenate([fade(crush(p,2+3*i,9-i),.0006,.004) for i in range(4)]+[q[int(.085*SR):]]);c=mix((shape(st,[(0,1),(.34,1),(.5,.9),(1.55,0)]),0,0),(shape(pitch(r0('roar',6.1,7.3),.7),[(0,0),(.3,.2),(.4,1),(1.5,0)]),-3,0))
    return [room(x,.14,1.1) for x in(a,b,c)]
def idle():
    """while it stands there: somebody in it, somewhere"""
    return [room(fade(filt(pitch(r4(n,a,b),f),150,3800),.08,.22),.4,1.4) for n,a,b,f in(('l_cloth1',.80,1.28,.80),('l_cloth1',1.30,1.86,.74),('l_cloth1',1.88,2.40,.84),('l_cloth1',2.48,3.0,.70),('l_cloth2',.05,.62,.78),('l_cloth2',1.30,2.0,.82))]
def ash():
    """the old man falls to dust"""
    return [room(mix((shape(pitch(r2('dissolve',1.4,3.6),.72),[(0,0),(.5,1),(1.6,.6),(2.9,0)]),0,0),(shape(filt(r2('splat2',5.3,7.3),1800),[(0,0),(.4,.6),(1.6,.5),(2.0,0)]),-13,150),(shape(pitch(r4('l_let1',2.,3.6),.8),[(0,0),(.6,1),(1.9,0)]),-9,200)),.3,1.8)]
def master(x,rms=-15.,pk=.89):
    """one loudness for the whole thing. Peaks are rounded, never cut; the quiet places stay quiet"""
    x=np.stack([filt(x[:,c],32) for c in(0,1)],1);e=np.sqrt(np.convolve((x**2).mean(1),np.ones(2205)/2205,'same'));l=20*np.log10(np.sqrt((x[e>e.max()*.12]**2).mean()));x=x*10**((rms-l)/20)
    k=64;n=len(x)//k;p=np.abs(x[:n*k]).max(1).reshape(n,k).max(1);p=np.maximum(p,np.roll(p,-1));p=np.maximum(p,np.roll(p,-2));g=np.minimum(1,pk/np.maximum(p,1e-9));r=np.exp(-k/SR/.09);o=np.ones(n);s=1.
    for i in range(n):s=min(g[i],1-(1-s)*r);o[i]=s
    o=np.convolve(np.pad(o,2,mode='edge'),np.ones(5)/5,'valid');return np.clip(x*np.interp(np.arange(len(x)),np.arange(n)*k+k/2,o)[:,None],-.97,.97)
if __name__=='__main__':
    import sys
    f,l,e=master(film()),master(land(),-14.),master(fall(),-15.5)
    for n,x in(('film',f),('land',l),('fall',e)):subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-',f'/tmp/last_{n}.wav'],input=x.astype('<f4').tobytes(),check=True);print(n,round(len(x)/SR,2),'s rms %.1f peak %.2f'%(20*np.log10(np.sqrt((x**2).mean())),np.abs(x).max()))

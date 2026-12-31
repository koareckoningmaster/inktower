# color separation: the hero keeps the red. Everything else that was red gets its own color, places get their own night,
# and backgrounds step back (a little softer, hazier, lower contrast) so figures and cards stand in front of them.
import numpy as np,os,sys,json
from PIL import Image,ImageFilter
from scipy import ndimage as nd
S='/home/claude/g/gpt/src/';A='/home/claude/g/app/img/'
def ss(x,a,b):
    t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
def redmask(a):
    """selective mask: only true red paint (ribbons, strokes, cloth, lamps). Skin, wood, paper and shadow are left alone"""
    r,g,b=a[...,0],a[...,1],a[...,2];mx=a.max(-1);mn=a.min(-1);ch=mx-mn;sat=ch/(mx+4);hue=(g-b)/(ch+1.5)
    m=ss(sat,.44,.64)*ss(ch/255,.045,.12)*(1-ss(hue,.22,.42))*(1-ss(-hue,.30,.55))*(r>=mx-.5)
    return np.clip(nd.gaussian_filter(m.astype('float32'),.7)*1.12,0,1)
def recolor(a,col,k=1,gain=1.0,strict=0):
    """the masked red takes another hue; light, shade and texture stay as painted"""
    m=(redmask(a)*k)[...,None];mn=a.min(-1,keepdims=True);v=a.max(-1,keepdims=True);c=np.array(col,float)[None,None];n=mn+(v-mn)*c*gain
    return a*(1-m)+np.clip(n,0,255)*m
COL={'teal':(.13,.62,.70),'ice':(.30,.70,.95),'amber':(1.0,.62,.18),'gold':(1.0,.74,.28),'violet':(.58,.36,.95),'plum':(.72,.28,.72),'jade':(.20,.72,.48),'orange':(1.0,.45,.10),'red':(1.0,.16,.18),'rose':(1.0,.32,.48),'steel':(.42,.58,.78),'lime':(.62,.80,.22)}
def place(n,col,haze=None,h=0,blur=1.0,dark=.95,sat=1,tintk=0,out=None,gain=1.15,strict=0):
    im=Image.open(S+n+'.png').convert('RGB');im.thumbnail((1536,1536),Image.LANCZOS)
    if blur:im=im.filter(ImageFilter.GaussianBlur(blur))
    a=np.asarray(im).astype('float32')
    if col!='red':a=recolor(a,COL[col],1,gain)
    Image.fromarray(np.clip(a*dark,0,255).astype('uint8')).save(A+f'bg/{out or n}.webp',quality=82,method=6)
ACT={1:('teal',(.115,.175,.205)),2:('amber',(.225,.155,.105)),3:('violet',(.165,.140,.235))}
def places():
    for a,ns in {1:['bg_act1','bg_act1b','bg_act1c','bg_act1_tall','bg_boss_jangsanbeom','bg_boss_imugi'],2:['bg_act2','bg_act2b','bg_act2c','bg_act2_tall','bg_boss_jeongisu'],3:['bg_act3','bg_act3b','bg_act3c','bg_act3_tall','bg_boss_mukwang']}.items():
        for n in ns:place(n,*ACT[a])
    place('bg_boss_gumiho','rose',(.21,.135,.185))
    for n,c,hz,*st in [('sc_rest','orange',(.20,.13,.09)),('sc_shop','gold',(.18,.14,.10)),('sc_chest','gold',(.17,.14,.11)),('sp_mountain','jade',(.10,.16,.13),1),('sp_samsin','rose',(.19,.13,.14),1),('sp_dragonking','ice',(.09,.15,.20)),('sc_defeat','steel',(.10,.12,.16)),('sc_victory','red',(.24,.17,.12))]:place(n,c,blur=0,dark=1.04)
def dawn():
    # the last picture: red night behind the hero, golden morning over the city
    im=Image.open(S+'sc_victory.png').convert('RGB');im.thumbnail((1536,1536),Image.LANCZOS);a=np.asarray(im).astype('float32');g=recolor(a,COL['amber'],1,1.05);H,W=a.shape[:2];x=np.linspace(0,1,W)[None,:,None];w=np.clip((x-.27)/.16,0,1);w=w*w*(3-2*w);a=a*(1-w)+g*w;a=a*1.06
    Image.fromarray(np.clip(a,0,255).astype('uint8')).save(A+'bg/sc_victory.webp',quality=82,method=6)
EVC={'well':'teal','goblin':'amber','robe':'jade','gourd':'gold','tiger':'orange','tray':'red','magpie':'red','mirror':'violet','train':'ice','fortune':'plum','sewing':'red','wall':'orange'}
def events():
    for k,c in EVC.items():
        im=Image.open(S+f'ev_{k}.png').convert('RGB');im.thumbnail((1400,1400),Image.LANCZOS);a=np.asarray(im).astype('float32')
        if c!='red':a=recolor(a,COL[c],1,1.12)
        Image.fromarray(np.clip(a*1.05,0,255).astype('uint8')).save(A+f'bg/ev_{k}.webp',quality=80,method=6)
def cards():
    T=json.load(open('/tmp/ctype.json'));C={'S':'teal','P':'gold','N':'jade','X':'violet','C':'violet'}
    os.makedirs('/home/claude/g/gpt/c0',exist_ok=True)
    for f in sorted(os.listdir(A+'c')):
        n=f[:-5]
        if not os.path.exists('/home/claude/g/gpt/c0/'+f):Image.open(A+'c/'+f).convert('RGB').save('/home/claude/g/gpt/c0/'+f,quality=92,method=4)
        im=Image.open('/home/claude/g/gpt/c0/'+f).convert('RGB');t=T.get(n,'S');a=np.asarray(im).astype('float32')
        if t in C:a=recolor(a,COL[C[t]],1,1.12)
        a=np.clip((a-6)*1.10,0,255);Image.fromarray(a.astype('uint8')).save(A+'c/'+f,quality=84,method=6)
def frames():
    for fr in ['frame_wood','frame_metal','frame_nacre','frame_paper','frame_curse']:
        im=Image.open(A+f'ui/{fr}.webp').convert('RGBA');q=np.asarray(im).astype('float32')
        for t,c,rib in [('A','red',(1.0,.90,.86)),('S','teal',(.80,.97,1.0)),('P','gold',(1.0,.93,.74)),('N','jade',(.84,1.0,.88)),('X','violet',(.90,.86,1.0))]:
            a=q[...,:3].copy();a=recolor(a,COL[c],1,1.15);H,W=a.shape[:2]
            # the name ribbon and the light edges lean toward the type color
            L=a.mean(-1,keepdims=True);k=np.clip((L-90)/110,0,1);tn=np.array(rib)[None,None];a=a*(1-k)+a*tn*k
            # a thin lit line around the whole card in the type color
            al=q[...,3]/255;ed=np.clip(nd.gaussian_filter((al>.5).astype('float32'),2.2),0,1);rim=np.clip((ed-.35)/.4,0,1)*(1-np.clip((ed-.80)/.18,0,1));a=a*(1-rim[...,None]*.75)+np.array(COL[c])[None,None]*235*rim[...,None]*.75
            Image.fromarray(np.dstack([np.clip(a,0,255),q[...,3]]).astype('uint8'),'RGBA').resize((480,720),Image.LANCZOS).save(A+f'ui/{fr}_{t}.webp',quality=88,method=6,alpha_quality=94)
def icons():
    V=(.74,.58,1.0);B=(.50,.74,1.0);R=(1.0,.42,.36);G=(.55,.92,.55);Y=(1.0,.80,.36);O=(1.0,.56,.22);M=(1.0,.48,.78);T=(.45,.90,.90);W=(1.0,.95,.88)
    def at(f,c,r,tints,k=.62,src=None):
        im=Image.open(A+'ui/'+f+'.webp').convert('RGBA') if src is None else src;p='/home/claude/g/gpt/ui0/'+f+'_0.png'
        if not os.path.exists(p):im.save(p)
        q=np.asarray(Image.open(p)).astype('float32').copy();H,Wd=q.shape[:2];ch,cw=H//r,Wd//c
        for i,t in enumerate(tints):
            if t is None:continue
            y,x=(i//c)*ch,(i%c)*cw;a=q[y:y+ch,x:x+cw,:3];L=a.max(-1,keepdims=True);n=np.array(t)[None,None]*L*1.12;q[y:y+ch,x:x+cw,:3]=np.clip(a*(1-k)+n*k+6,0,255)
        Image.fromarray(q.astype('uint8'),'RGBA').save(A+'ui/'+f+'.webp',quality=92,method=6,alpha_quality=96)
    at('icons_status',6,4,[V,R,R,G,V,M,(.8,.7,1),Y,G,Y,B,R,R,O,V,M,T,W,O,R,Y,Y,W,O])
    at('icons_map',4,2,[None,None,O,Y,Y,V,Y,None],.6)
    at('icons_map_2',4,2,[(1,.93,.84),R,Y,O,W,R,Y,W],.4)
# ---- figures: the hero keeps the red; each monster has its own color; everyone gets a bright cut-paper edge
FC={'en_egg':'gold','en_wisp':'ice','en_water':'jade','en_post':'orange','en_scare':'gold','en_dark':'violet','en_shoe':'lime','en_rat':'plum','en_sack':'orange','en_tigerghost':'orange','en_lady':'ice','en_painter':'rose','en_historian':'jade','en_soldier':'ice','en_haetae':'amber','en_bell':'gold','en_noble':'jade','en_bride':'rose','el_dog':'violet','el_exec':'steel','el_bulgasari':'orange','el_gangcheori':'amber','el_wrestler':'amber','el_yeongno':'violet','boss_jangsanbeom':'ice','boss_imugi':'jade','boss_gumiho':'rose','boss_jeongisu':'violet','boss_mukwang':'gold'}
U0='/home/claude/g/gpt/u0/'
def fig(f):
    n=f[:-5];b=n
    for t in ('_attack','_cast','_rage','_windup','_hurt'):b=b.replace(t,'') if not n.startswith('hero') else b
    q=np.asarray(Image.open(U0+f).convert('RGBA')).astype('float32');a=q[...,:3];al=q[...,3]/255;hero=n.startswith('hero');c=COL['red'] if hero else COL[FC[b]]
    m=redmask(a)[...,None]
    if b=='en_wisp': # a ghost flame is all color, so all of it turns blue
        r,g,bl=a[...,0],a[...,1],a[...,2];mx=np.maximum(g,bl);m=nd.gaussian_filter(np.clip(((r-mx)/255-.05)/.15,0,1),.6)[...,None] # loose mask
        cc=np.array(c,float)[None,None];a=a*(1-m)+np.clip(cc*r[...,None]*1.22+mx[...,None]*.42*(1-cc*.4),0,255)*m
    elif hero:a=np.clip(a*(1-m)+a*np.array([1.22,.95,.98])[None,None]*m,0,255)
    else:a=recolor(a,c,1,1.18)
    # lift the darks a touch and add contrast so faces and cloth read at a small size
    x=a/255;x=np.clip(x*1.10+.012,0,1);x=x+(x-.5)*.10*np.clip(x*4,0,1);a=np.clip(x*255,0,255)
    # cut-paper edge
    hard=(al>.45);d=nd.distance_transform_edt(~hard);W=5.2 if n.startswith(('boss_','el_')) else 4.8;rng=np.random.default_rng(len(n));wob=nd.gaussian_filter(rng.standard_normal(al.shape),7);wob=wob/(np.abs(wob).max()+1e-6)*1.5
    ed=np.clip(W+wob-d+.5,0,1);din=nd.distance_transform_edt(hard);inn=np.clip(1-(din-.6)/1.6,0,1)*hard
    grain=nd.gaussian_filter(rng.standard_normal(al.shape),.8);grain=grain/(np.abs(grain).max()+1e-6);pap=np.array([236,226,208],float)*.80+np.array(c,float)*255*.20;edge=np.clip(pap[None,None]*(1+.10*grain[...,None]),0,255)
    out=np.maximum(al,ed);k=np.clip(al,0,1)[...,None]*(1-inn[...,None]*.55);rgb=a*k+edge*(1-k)
    Image.fromarray(np.dstack([np.clip(rgb,0,255),out*255]).astype('uint8'),'RGBA').save(A+'u/'+f,quality=88,method=5,alpha_quality=94);return n
def units():
    import shutil,concurrent.futures as cf
    if not os.path.exists(U0):shutil.copytree(A+'u',U0)
    with cf.ProcessPoolExecutor(4) as ex:list(ex.map(fig,sorted(os.listdir(U0))))
if __name__=='__main__':
    for k in sys.argv[1:]:globals()[k]()

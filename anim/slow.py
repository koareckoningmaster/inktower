# slow.py [names]: the living paintings again, slowed down. Each one begins in stillness, moves calmly once and comes to rest again.
# New pictures between the old ones come from the movement itself (optical flow), so slow is still smooth. -> ../app/img/v/*.mp4 (+ webm for tests), ../app/data/live.json
import sys,json,subprocess,os,numpy as np
sys.path.insert(0,'/home/claude/g/anim');sys.path.insert(0,'/home/claude/g/gpt')
from cut import frames
import live,cv2
cv2.setNumThreads(1)
G='/home/claude/g/';O=G+'app/img/v/';FPS=24
# name: how many times slower, first and last picture used (None: all)
PLAN={'sv_shop':(3.0,None),'sv_rest':(2.0,None),'sv_mountain':(2.6,None),'sv_samsin':(2.8,None),'sv_dragon':(2.4,None),'sv_title':(2.3,None),'sv_title_tall':(2.3,None),'sv_victory':(3.0,(92,161)),'sv_defeat':(2.4,None)}
def between(A,B,fab,fba,t,gx,gy):
    """the picture at time t between A and B"""
    a=cv2.remap(A,gx-t*fab[...,0],gy-t*fab[...,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).astype('float32')
    b=cv2.remap(B,gx-(1-t)*fba[...,0],gy-(1-t)*fba[...,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).astype('float32')
    return a*(1-t)+b*t
def times(n,rate):
    """where each new picture lies among the old ones: the speed swells at the start and dies away at the end"""
    M=int(round((n-1)*rate*FPS/30/.90))+1;x=np.linspace(0,1,2001);up,dn=.10,.14
    v=np.where(x<up,.5-.5*np.cos(np.pi*x/up),np.where(x>1-dn,.5-.5*np.cos(np.pi*(1-x)/dn),1.));s=np.concatenate([[0],np.cumsum((v[1:]+v[:-1])/2)]);s/=s[-1]
    return np.interp(np.linspace(0,1,M),x,s)*(n-1)
def do(n,crf=26):
    rate,cut=PLAN[n];F=frames(G+f'anim/v/{n}.mp4');T=live.tone(F,n);b=live.S[n]['box'];H,W=F.shape[1:3]
    if cut:F=[F[i%(len(F)-1)] for i in range(*cut)]
    f=O+n+'.mp4';rng=np.random.default_rng(3);nz=(rng.random((H,W,1))-.5).astype('float32');fix=lambda a:np.dstack([T[c][a[...,c]] for c in range(3)])
    tab=lambda a:np.dstack([np.interp(a[...,c],np.arange(256),T[c]) for c in range(3)])
    enc=lambda o,args:subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',*args,'-an',o],stdin=subprocess.PIPE)
    col=['-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv']
    P=[enc(f,['-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-preset','slow','-crf',str(crf),'-x264-params','aq-mode=3:aq-strength=1.1','-pix_fmt','yuv420p',*col,'-movflags','+faststart']),
       enc(O+n+'.webm',['-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libvpx-vp9','-crf','36','-b:v','0','-deadline','realtime','-cpu-used','6','-pix_fmt','yuv420p',*col])]
    dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM);gx,gy=np.meshgrid(np.arange(W,dtype='float32'),np.arange(H,dtype='float32'));S=times(len(F),rate);last=-1;g=[cv2.cvtColor(x,cv2.COLOR_RGB2GRAY) for x in F];mv=[]
    for s in S:
        i=min(int(s),len(F)-2);t=float(s-i)
        if i!=last:
            fab=dis.calc(g[i],g[i+1],None);fba=dis.calc(g[i+1],g[i],None);last=i;mv.append(float(np.percentile(np.hypot(fab[...,0],fab[...,1]),99)))
            # where the two directions disagree (sparks, flames), the plain mixture is better than a torn picture
            bx=cv2.remap(fba,gx+fab[...,0],gy+fab[...,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);bad=np.hypot(bx[...,0]+fab[...,0],bx[...,1]+fab[...,1]);keep=1/(1+(cv2.GaussianBlur(bad,(0,0),3)/2.2)**4);keep=keep[...,None];fab=fab*keep;fba=fba*keep
        x=between(F[i],F[i+1],fab,fba,t,gx,gy) if 0<t<1 else F[i].astype('float32')
        y=np.clip(live.look(tab(x),n,b)+.5+nz,0,255).astype('uint8').tobytes()
        for p in P:p.stdin.write(y)
    for p in P:p.stdin.close();p.wait()
    print(n,(W,H),len(S),'pictures',round(len(S)/FPS,1),'s',os.path.getsize(f)//1000,'KB, fastest',round(max(mv),1),'px a picture before',flush=True)
if __name__=='__main__':
    import concurrent.futures as cf
    ids=sys.argv[1:] or list(PLAN)
    with cf.ProcessPoolExecutor(2) as ex:list(ex.map(do,ids))

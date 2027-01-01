# slow.py [names]: the living paintings for the game, slowed down. Each one begins in stillness, moves calmly once and comes to rest again.
# New pictures between the old ones come from the movement itself (optical flow), so slow is still smooth. The tones are brought back to those of the still.
# v/*.mp4 -> ../app/img/v/*.mp4 (+ webm for tests only), ../app/data/live.json
import sys,json,subprocess,os,numpy as np,cv2
from PIL import Image
cv2.setNumThreads(1)
G='/home/claude/g/';O=G+'app/img/v/';os.makedirs(O,exist_ok=True);FPS=24;S={s['id']:s for s in json.load(open(G+'live/scenes.json'))}
# how many times slower than filmed; the case opens at its own speed
RATE={'sv_title':2.2,'sv_shop':2.6,'sv_rest':1.7,'sv_mountain':2.4,'sv_samsin':2.4,'sv_dragon':2.3,'sv_victory':2.2,'sv_defeat':1.9}
def frames(f):
    w,h=map(int,subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=width,height','-of','csv=p=0',f],capture_output=True,text=True).stdout.strip().split(',')[:2])
    return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout,'uint8').reshape(-1,h,w,3)
def tone(F,n):
    """the video service shifts dark paintings a little. The first picture is the same as the still, so its tones tell how to undo that"""
    H,W=F.shape[1:3];st=np.asarray(Image.open(G+f'live/start/{n}_a.png').convert('RGB').resize((W,H),Image.LANCZOS));T=[]
    q=np.concatenate([np.linspace(.5,8,16),np.linspace(9,99,91),[99.4,99.8,99.95]])
    for c in range(3):
        x=np.percentile(F[0][...,c],q);y=np.percentile(st[...,c],q);u,i=np.unique(x,return_inverse=True);y=np.array([y[i==k].mean() for k in range(len(u))]);y=np.maximum.accumulate(y)
        t=np.interp(np.arange(256),np.concatenate([[u[0]-1],u,[256]]),np.concatenate([[max(0,y[0]-1)],y,[max(y[-1],min(255,y[-1]+4))]]));t=np.convolve(np.pad(t,6,'edge'),np.ones(13)/13,'valid');T.append(t.astype('float32'))
    m=(T[0]+T[1]+T[2])/3;w=np.clip((np.arange(256)-30)/45,0,1).astype('float32');return [m*(1-w)+t*w for t in T]
def times(n,rate):
    """where each new picture lies among the old ones: the speed swells at the start and dies away at the end"""
    M=int(round((n-1)*rate*FPS/30/.90))+1;x=np.linspace(0,1,2001);up,dn=.10,.14
    v=np.where(x<up,.5-.5*np.cos(np.pi*x/up),np.where(x>1-dn,.5-.5*np.cos(np.pi*(1-x)/dn),1.));s=np.concatenate([[0],np.cumsum((v[1:]+v[:-1])/2)]);s/=s[-1];return np.interp(np.linspace(0,1,M),x,s)*(n-1)
def do(n,crf=25):
    F=frames(G+f'live/v/{n}.mp4');T=tone(F,n);H,W=F.shape[1:3];H2,W2=H//2*2,W//2*2;f=O+n+'.mp4';nz=(np.random.default_rng(3).random((H,W,1))-.5).astype('float32');ch='chest' in n;fps=30 if ch else FPS
    tab=lambda a:np.dstack([np.interp(a[...,c],np.arange(256),T[c]) for c in range(3)])
    enc=lambda o,args:subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W2}x{H2}','-r',str(fps),'-i','-',*args,'-an',o],stdin=subprocess.PIPE);col=['-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv']
    P=[enc(f,['-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-preset','medium','-crf',str(crf),'-x264-params','aq-mode=3:aq-strength=1.1','-pix_fmt','yuv420p',*col,'-movflags','+faststart']),
       enc(O+n+'.webm',['-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libvpx-vp9','-crf','36','-b:v','0','-deadline','realtime','-cpu-used','7','-pix_fmt','yuv420p',*col])]
    put=lambda x:[p.stdin.write(np.clip(tab(x)+.5+nz,0,255).astype('uint8')[:H2,:W2].tobytes()) for p in P]
    if ch:
        for a in F:put(a)
        N=len(F)
    else:
        dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM);gx,gy=np.meshgrid(np.arange(W,dtype='float32'),np.arange(H,dtype='float32'));L=times(len(F),RATE[n.replace('_tall','')]);last=-1;g=[cv2.cvtColor(x,cv2.COLOR_RGB2GRAY) for x in F];N=len(L);R=lambda A,a,b:cv2.remap(A,a,b,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        for s in L:
            i=min(int(s),len(F)-2);t=float(s-i)
            if i!=last: # where the two directions disagree (sparks, flames), the plain mixture is better than a torn picture
                a=dis.calc(g[i],g[i+1],None);b=dis.calc(g[i+1],g[i],None);last=i;bx=R(b,gx+a[...,0],gy+a[...,1]);bad=np.hypot(bx[...,0]+a[...,0],bx[...,1]+a[...,1]);k=(1/(1+(cv2.GaussianBlur(bad,(0,0),3)/2.2)**4))[...,None];a=a*k;b=b*k
            put(R(F[i],gx-t*a[...,0],gy-t*a[...,1]).astype('float32')*(1-t)+R(F[i+1],gx-(1-t)*b[...,0],gy-(1-t)*b[...,1]).astype('float32')*t if 0<t<1 else F[i].astype('float32'))
    for p in P:p.stdin.close();p.wait()
    print(n,(W2,H2),N,'pictures',round(N/fps,1),'s',os.path.getsize(f)//1000,'KB',flush=True)
if __name__=='__main__':
    import concurrent.futures as cf
    ids=sys.argv[1:] or list(S)
    with cf.ProcessPoolExecutor(2) as ex:list(ex.map(do,ids))
    json.dump({S[n]['pic']:{'f':n,'box':S[n]['box'],'loop':S[n]['loop']} for n in S if os.path.exists(O+n+'.mp4')},open(G+'app/data/live.json','w'))

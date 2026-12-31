# live.py: the living paintings for the game: same colors as the stills, small H.264 files -> ../app/img/v/, list -> ../app/data/live.json
import sys,json,subprocess,os,numpy as np
sys.path.insert(0,'/home/claude/g/anim');sys.path.insert(0,'/home/claude/g/gpt')
from cut import frames
import tint,cv2
cv2.setNumThreads(1)
G='/home/claude/g/';O=G+'app/img/v/';os.makedirs(O,exist_ok=True)
S={s['id']:s for s in json.load(open(G+'anim/scenes.json'))};COL={'sv_rest':'orange','sv_shop':'gold','sv_chest':'gold','sv_defeat':'steel','sv_mountain':'jade','sv_samsin':'rose','sv_dragon':'ice'}
def look(a,n,b):
    a=a.astype('float32')
    if n in COL:return np.clip(tint.recolor(a,tint.COL[COL[n]],1,1.15)*1.04,0,255)
    if n=='sv_victory':
        g=tint.recolor(a,tint.COL['amber'],1,1.05);W=a.shape[1];x=np.linspace(b[0],b[2],W)[None,:,None];w=np.clip((x-.27)/.16,0,1);w=w*w*(3-2*w);return np.clip((a*(1-w)+g*w)*1.06,0,255)
    return a
def tone(F,n):
    """the video service makes dark paintings about ten steps darker. The first picture is the same as the still, so its tones tell how to undo that"""
    from PIL import Image
    H,W=F.shape[1:3];st=np.asarray(Image.open(G+f'anim/start/{n}_a.png').convert('RGB').resize((W,H),Image.LANCZOS));T=[]
    q=np.concatenate([np.linspace(.5,8,16),np.linspace(9,99,91),[99.4,99.8,99.95]])
    for c in range(3):
        x=np.percentile(F[0][...,c],q);y=np.percentile(st[...,c],q);u,i=np.unique(x,return_inverse=True);y=np.array([y[i==k].mean() for k in range(len(u))]);y=np.maximum.accumulate(y)
        t=np.interp(np.arange(256),np.concatenate([[u[0]-1],u,[256]]),np.concatenate([[max(0,y[0]-1)],y,[max(y[-1],min(255,y[-1]+4))]]));t=np.convolve(np.pad(t,6,'edge'),np.ones(13)/13,'valid');T.append(t.astype('float32'))
    # shadows stay neutral: below 30 all colors use the same curve
    m=(T[0]+T[1]+T[2])/3;w=np.clip((np.arange(256)-30)/45,0,1).astype('float32');return [m*(1-w)+t*w for t in T]
def do(n,crf=27):
    F=frames(G+f'anim/v/{n}.mp4');H,W=F.shape[1:3];b=S[n]['box'];f=O+n+'.mp4';T=tone(F,n);rng=np.random.default_rng(3);nz=(rng.random((H,W,1))-.5).astype('float32')
    fix=lambda a:np.dstack([T[c][a[...,c]] for c in range(3)])
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-preset','slow','-crf',str(crf),'-x264-params','aq-mode=3:aq-strength=1.1','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','-movflags','+faststart','-an',f],stdin=subprocess.PIPE)
    N=len(F)-(1 if S[n]['loop'] else 0) # the last picture is the first one again
    for i in range(N):p.stdin.write(np.clip(look(fix(F[i]),n,b)+.5+nz,0,255).astype('uint8').tobytes())
    p.stdin.close();p.wait();print(n,(W,H),N,'frames',os.path.getsize(f)//1000,'KB',flush=True)
if __name__=='__main__':
    import concurrent.futures as cf
    ids=sys.argv[1:] or list(S)
    with cf.ProcessPoolExecutor(2) as ex:list(ex.map(do,ids))
    json.dump({S[n]['pic']:{'f':n,'box':S[n]['box'],'loop':S[n]['loop']} for n in S if os.path.exists(O+n+'.mp4')},open(G+'app/data/live.json','w'))

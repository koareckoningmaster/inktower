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
def do(n,crf=27):
    F=frames(G+f'anim/v/{n}.mp4');H,W=F.shape[1:3];b=S[n]['box'];f=O+n+'.mp4'
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-preset','slow','-crf',str(crf),'-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','-movflags','+faststart','-an',f],stdin=subprocess.PIPE)
    N=len(F)-(1 if S[n]['loop'] else 0) # the last picture is the first one again
    for i in range(N):p.stdin.write(look(F[i],n,b).astype('uint8').tobytes())
    p.stdin.close();p.wait();print(n,(W,H),N,'frames',os.path.getsize(f)//1000,'KB',flush=True)
if __name__=='__main__':
    import concurrent.futures as cf
    ids=sys.argv[1:] or list(S)
    with cf.ProcessPoolExecutor(2) as ex:list(ex.map(do,ids))
    json.dump({S[n]['pic']:{'f':n,'box':S[n]['box'],'loop':S[n]['loop']} for n in S if os.path.exists(O+n+'.mp4')},open(G+'app/data/live.json','w'))

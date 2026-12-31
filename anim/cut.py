# cut.py clip.mp4: takes the green away frame by frame. The art is only black, bone and red, so anything greener than its other two colors is background.
import subprocess,numpy as np,json,sys
from PIL import Image
from scipy import ndimage as nd
def frames(f,size=None):
    p=subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=width,height','-of','csv=p=0',f],capture_output=True,text=True).stdout.strip().split(',')
    w,h=int(p[0]),int(p[1]);r=subprocess.run(['ffmpeg','-v','error','-i',f,'-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    return np.frombuffer(r,'uint8').reshape(-1,h,w,3)
def key(a):
    """a: one RGB frame. returns RGBA floats 0..255, color cleaned of green"""
    a=a.astype('float32');r,g,b=a[...,0],a[...,1],a[...,2]
    e=np.concatenate([a[:14].reshape(-1,3),a[:,:10].reshape(-1,3),a[:,-10:].reshape(-1,3)]);bg=np.median(e,0);ref=bg[1]-max(bg[0],bg[2])
    ex=g-np.maximum(r,b);al=1-np.clip((ex-ref*.06)/(ref*.80),0,1)
    # color without the background that shines through
    k=np.clip(al,.04,1)[...,None];c=(a-(1-al)[...,None]*bg)/k;c=np.clip(c,0,255);lim=np.maximum(c[...,0],c[...,2])*1.02+1;c[...,1]=np.minimum(c[...,1],lim)
    # small holes and dust
    s=al>.5;lab,n=nd.label(nd.binary_dilation(s,iterations=2))
    if n>1:
        sz=nd.sum(np.ones_like(lab),lab,range(1,n+1));small=np.isin(lab,[i+1 for i,q in enumerate(sz) if q<26]);al=np.where(small,0,al)
    al=np.where(al<.05,0,al)
    return np.dstack([c,al*255])
if __name__=='__main__':
    F=frames(sys.argv[1]);out=sys.argv[2];ids=[int(x) for x in sys.argv[3].split(',')];ims=[]
    for i in ids:
        q=key(F[i]);im=Image.fromarray(q.astype('uint8'),'RGBA');ims.append(im)
    W=Image.new('RGBA',(ims[0].width*len(ims)//2,ims[0].height//2),(70,64,74,255));x=0
    for im in ims:
        t=im.resize((im.width//2,im.height//2),Image.LANCZOS);W.alpha_composite(t,(x,0));x+=t.width
    W.convert('RGB').save(out,quality=92);print(len(F),W.size)

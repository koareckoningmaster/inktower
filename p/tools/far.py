# far.py [wide] [tall] : the hall of the last fight from far away. Seedream painted everything around the finished stage (p/raw/far/scale_*.png);
# its middle is the stage itself, smaller. Here the original painting is laid back into that middle, so both show exactly the same place
import cv2,numpy as np,os,sys
from PIL import Image
R='/home/claude/g/p/raw/';A=os.environ.get('OUT','/home/claude/g/app/img/bg/')
# far painting, its horror twin, the stage, size of the stage in it, size in the game
SET={'wide':(os.environ.get('W','scale_w1'),'bg/bg_boss_mukwang',.45,(2304,1536),'bg_boss_mukwang_far'),'tall':(os.environ.get('T','scale_t1'),'tall/bg_boss_mukwang',.5,(1248,1872),'bg_boss_mukwang_far_tall')}
# the same hall as the implant shows it: towers of people, and the face of the AI itself
TWIN={'wide':(('scale_w1h','_h1'),('scale_w1h2','_h2')),'tall':(('scale_t1h_b','_h1'),)}
def fit(F,n):
    cl=cv2.createCLAHE(3,(8,8));g=lambda i:cl.apply(cv2.cvtColor(i,cv2.COLOR_BGR2GRAY));o=cv2.SIFT_create(6000);k1,d1=o.detectAndCompute(g(n),None);k2,d2=o.detectAndCompute(g(F),None)
    m=[p for p,q in cv2.BFMatcher().knnMatch(d1,d2,k=2) if p.distance<.72*q.distance];M,i=cv2.estimateAffinePartial2D(np.float32([k1[x.queryIdx].pt for x in m]),np.float32([k2[x.trainIdx].pt for x in m]),ransacReprojThreshold=4)
    assert i.sum()>300,'the middle has moved';return M
def pyr(a,n):
    G=[a]
    for _ in range(n):G.append(cv2.pyrDown(G[-1]))
    return G
def blend(F,N,m,n=6):
    a,b,k=pyr(F,n),pyr(N,n),pyr(m,n);o=None
    for i in range(n,-1,-1):
        up=(lambda p:cv2.pyrUp(p[i+1],dstsize=(p[i].shape[1],p[i].shape[0]))) if i<n else None
        la,lb=(a[i],b[i]) if i==n else (a[i]-up(a),b[i]-up(b));w=k[i][...,None]
        if i==n:w=w*0 # light and color over large distances stay those of the new painting
        l=la*(1-w)+lb*w;o=l if o is None else cv2.pyrUp(o,dstsize=(l.shape[1],l.shape[0]))+l
    return o
for t in sys.argv[1:] or ['wide','tall']:
    f,near,s,size,out=SET[t];F=cv2.imread(R+'far/'+f+'.png');N=cv2.imread(R+near+'.png');H,W=F.shape[:2];w,h=round(W*s),round(H*s);n=cv2.resize(N,(w,h),interpolation=cv2.INTER_AREA);M=fit(F,n)
    L=cv2.warpAffine(n,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT).astype('float32');e=46;k=np.zeros((h,w),'float32');k[e:-e,e:-e]=1;k=cv2.GaussianBlur(k,(0,0),e*.42);k=cv2.warpAffine(k,M,(W,H))
    o=np.clip(blend(F.astype('float32'),L,k),0,255).astype('uint8')
    # where the stage sits, as parts of the whole painting: x, y of its corner and its size
    print(t,f,'stage at',round(M[0,2]/W,4),round(M[1,2]/H,4),'size',round(w*np.hypot(M[0,0],M[1,0])/W,4),'mean',F.mean().round(1),o.mean().round(1))
    Image.fromarray(o[...,::-1]).resize(size,Image.LANCZOS).save(A+out+'.webp',quality=88,method=6)
    for h,e_ in TWIN[t]:Image.open(R+'far/'+h+'.png').convert('RGB').resize((round(size[0]*.625),round(size[1]*.625)) if t=='wide' else (1080,1620),Image.LANCZOS).save(A+out+e_+'.webp',quality=76,method=6)
    print('  ',os.path.getsize(A+out+'.webp')//1024,'KB')

import numpy as np
from PIL import Image,ImageFilter,ImageEnhance
from scipy import ndimage as nd
S='src/';O='/home/claude/g/app/img/ui/';rng=np.random.default_rng(5)
def noise(h,w,s,seed):
    r=np.random.default_rng(seed);g=r.standard_normal((int(h/s)+3,int(w/s)+3));z=nd.zoom(g,(h/(g.shape[0]-2),w/(g.shape[1]-2)),order=3)[:h,:w];return z/np.abs(z).max()
# wax seal from the card back
b=Image.open(S+'card_back.png').convert('RGB');a=np.asarray(b).astype('float32');H,W=a.shape[:2]
yy,xx=np.mgrid[0:H,0:W];sub=(a[...,0]>84)&(a[...,0]>a[...,1]*2.4)&(np.hypot(xx-W*.492,yy-H*.49)<W*.2);ys,xs=np.where(nd.binary_opening(sub,iterations=2));cx,cy=(np.percentile(xs,1)+np.percentile(xs,99))/2,(np.percentile(ys,1)+np.percentile(ys,99))/2;rad=max(np.percentile(xs,99)-np.percentile(xs,1),np.percentile(ys,99)-np.percentile(ys,1))/2*1.045
ang=np.arctan2(yy-cy,xx-cx);R0=rad*(1+.018*np.sin(ang*7+1)+.013*np.sin(ang*13+2));m=np.hypot(xx-cx,yy-cy)<R0;print('seal',cx,cy,rad)
al=np.clip(nd.gaussian_filter(m.astype('float32'),1.6)*1.4-.2,0,1);p=8;x0,x1,y0,y1=int(cx-rad-p),int(cx+rad+p),int(cy-rad-p),int(cy+rad+p);wax=Image.fromarray(np.dstack([a,al*255]).astype('uint8')[y0:y1,x0:x1],'RGBA');wax.resize((256,256),Image.LANCZOS).save(O+'wax.webp',quality=92,alpha_quality=95);print('wax',wax.size)
# black version for the energy jar and piles
g=np.asarray(wax.resize((320,320),Image.LANCZOS)).astype('float32');L=g[...,:3].mean(-1,keepdims=True);dark=np.clip(L*np.array([.62,.58,.6])+4,0,255);Image.fromarray(np.dstack([dark,g[...,3:]]).astype('uint8'),'RGBA').save(O+'wax_dark.webp',quality=92,alpha_quality=95)
# plate from the metal frame
f=Image.open(S+'frame_metal.png').convert('RGB');q=np.asarray(f).astype('float32');H,W=q.shape[:2];Y0,Y1,X0,X1=int(H*.455),int(H*.545),int(W*.16),int(W*.845);r=q[Y0:Y1,X0:X1];lum=r.mean(-1);pm=nd.binary_fill_holes(nd.binary_opening(lum>74,iterations=3));lab,k=nd.label(pm);sz=nd.sum(pm,lab,range(1,k+1));pm=nd.binary_dilation(lab==int(np.argmax(sz))+1,iterations=5);ys,xs=np.where(pm);al=np.clip(nd.gaussian_filter(pm.astype('float32'),1.4)*1.3-.15,0,1);pl=Image.fromarray(np.dstack([r,al*255]).astype('uint8')[ys.min():ys.max()+1,xs.min():xs.max()+1],'RGBA');print('plate',pl.size);pl.resize((round(pl.width*96/pl.height),96),Image.LANCZOS).save(O+'plate.webp',quality=92,alpha_quality=95)
# paper sheet with torn edges
mp=Image.open(S+'sc_map.png').convert('RGB').crop((300,210,1240,800)).resize((960,602),Image.LANCZOS);t=np.asarray(mp).astype('float32');h,w=t.shape[:2];yy,xx=np.mgrid[0:h,0:w];d=np.minimum(np.minimum(xx,w-1-xx),np.minimum(yy,h-1-yy)).astype('float32');e=d-13-noise(h,w,38,1)*7-noise(h,w,9,2)*4.5;al=np.clip(e,0,1);t=t*1.03;sh=np.clip(1-d/70,0,1)**2;t*=(1-sh[...,None]*.24);rim=np.clip(1-e/3.2,0,1)*al;t=t*(1-rim[...,None]*.5)+np.array([250,243,230])*rim[...,None]*.5;Image.fromarray(np.dstack([np.clip(t,0,255),al*255]).astype('uint8'),'RGBA').save(O+'sheet.webp',quality=86,alpha_quality=92)
Image.fromarray(np.clip(t[60:-60,80:-80],0,255).astype('uint8')).resize((640,386),Image.LANCZOS).save(O+'paper.webp',quality=82)
# dark board: corners and edges of the metal frame around its text panel
F=Image.open(S+'frame_metal.png').convert('RGB').resize((640,960),Image.LANCZOS);K=112;C=np.zeros((K*3,K*3,3),'float32');fa=np.asarray(F).astype('float32');panel=np.asarray(F.crop((70,560,570,880)).resize((K*3,K*3),Image.LANCZOS)).astype('float32');C[:]=panel*.92
def put(src,y,x):
    s=src.astype('float32');C[y:y+s.shape[0],x:x+s.shape[1]]=s
bot=960;B=46
tl=fa[bot-K:bot,0:K][::-1];tr=fa[bot-K:bot,640-K:640][::-1];bl=fa[bot-K:bot,0:K];br=fa[bot-K:bot,640-K:640]
put(tl,0,0);put(tr,0,K*2);put(bl,K*2,0);put(br,K*2,K*2)
edge=np.asarray(Image.fromarray(fa[bot-K:bot,118:200].astype('uint8')).resize((K,K),Image.LANCZOS));put(edge,K*2,K);put(edge[::-1],0,K)
side=np.asarray(Image.fromarray(fa[600:840,0:K].astype('uint8')).resize((K,K),Image.LANCZOS));put(side,K,0);side=np.asarray(Image.fromarray(fa[600:840,640-K:640].astype('uint8')).resize((K,K),Image.LANCZOS));put(side,K,K*2)
n=K*3;yy,xx=np.mgrid[0:n,0:n];R=20;dx=np.maximum(np.maximum(R-xx,xx-(n-1-R)),0);dy=np.maximum(np.maximum(R-yy,yy-(n-1-R)),0);al=np.clip(R-np.hypot(dx,dy)+.5,0,1);Image.fromarray(np.dstack([np.clip(C,0,255),al*255]).astype('uint8'),'RGBA').save(O+'board.webp',quality=90,alpha_quality=95)
# banner stroke from the straight-thrust effect
fx=Image.open(S+'fx_slash.png').convert('L');w3,h2=fx.width//3,fx.height//2;z=fx.crop((w3+6,6,w3*2-6,h2-6)).rotate(45,resample=Image.BICUBIC,expand=True);za=np.asarray(z).astype('float32');rows=za.mean(1);cy=int(np.argmax(nd.gaussian_filter(rows,3)));cols=np.where(za[cy-6:cy+7].max(0)>60)[0];st=z.crop((cols.min(),cy-26,cols.max(),cy+27)).resize((1200,260),Image.BICUBIC);v=np.asarray(st).astype('float32')/255;v=np.clip(np.maximum(v,v[:,::-1]*.96)*1.5,0,1);hh,ww=v.shape;yy,xx=np.mgrid[0:hh,0:ww];core=np.exp(-((yy-hh/2)/(hh*.25))**6)*np.clip(np.minimum(xx,ww-xx)/(ww*.3),0,1)**.6;gr=nd.gaussian_filter(np.random.default_rng(4).standard_normal((hh,ww)),(1.3,46));gr/=gr.std();al=np.clip(np.maximum(v,core*(.93+gr*.13))-np.clip(gr-1.1,0,2)*.28*(1-core*.5),0,1);c=np.stack([112+gr*13,14+gr*4,23+gr*5],-1);Image.fromarray(np.dstack([np.clip(c,0,255),al*255]).astype('uint8'),'RGBA').save(O+'banner.webp',quality=88,alpha_quality=92)
# red ring and slash marks for right and wrong answers (Korean teachers circle what is right)
sl=Image.open(S+'fx_slash.png').convert('L');w3,h2=sl.width//3,sl.height//2
for nme,(cx_,cy_),col in [('ring',(2,1),(176,24,34)),('cut',(1,0),(176,24,34))]:
    z=np.asarray(sl.crop((cx_*w3+8,cy_*h2+8,(cx_+1)*w3-8,(cy_+1)*h2-8)).resize((300,300),Image.LANCZOS)).astype('float32');al=np.clip((z-14)/150,0,1);Image.fromarray(np.dstack([np.full_like(z,col[0]),np.full_like(z,col[1]),np.full_like(z,col[2]),al*255]).astype('uint8'),'RGBA').save(O+nme+'.webp',quality=88,alpha_quality=92)
S2=Image.new('RGB',(1500,900),(70,60,60));
for n,(x,y),sz in [('wax',(10,10),(200,200)),('wax_dark',(220,10),(200,200)),('plate',(440,30),None),('sheet',(10,230),(640,400)),('board',(670,230),(400,400)),('banner',(10,650),(1000,220)),('ring',(1100,20),(200,200)),('cut',(1290,20),(200,200)),('paper',(1100,240),(380,230))]:
    im=Image.open(O+n+'.webp').convert('RGBA');im=im.resize(sz) if sz else im;S2.paste(im,(x,y),im)
S2.save('ui.png')

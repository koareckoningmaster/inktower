import subprocess,numpy as np,json,os,glob
SR=11025
def rd(f):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32)
NAMES={'title':['묵탑','Ink Tower'],'map':['먼 길','The Long Road'],'map2':['물 위의 길','A Road on the Water'],'map3':['검은 계단','Black Stairs'],'calm':['불 옆에서','By the Fire'],'calm2':['이름 없는 밤','A Night without a Name'],'calm3':['새벽 전','Before Dawn'],'shop':['보부상','The Peddler'],'shop2':['빈 장터','The Empty Market'],'spirit':['산신령','The Mountain Spirit'],'defeat':['다시 조용한 탑','The Tower Is Silent Again'],'victory':['새벽','Dawn'],'a1a':['신발 도둑','The Shoe Thief'],'a1b':['검은 물','Black Water'],'a1c':['젖은 골목','Wet Alleys'],'a1d':['물 밑의 발소리','Footsteps under Water'],'a2a':['탈놀이','Mask Play'],'a2b':['끊어진 장터','The Severed Market'],'a2c':['굿판','The Ritual'],'a2d':['각시와 양반','The Bride and the Nobleman'],'a3a':['검은 옥좌','The Black Throne'],'a3b':['말 없는 궁','The Wordless Palace'],'a3c':['빈 궁의 비','Rain in the Empty Palace'],'a3d':['빈 옥좌','The Empty Throne'],'elite1':['강적','A Strong Enemy'],'elite2':['칼춤','Sword Dance'],'elite3':['삼목구','The Three-Eyed Dog'],'boss1':['우두머리','The Head of the Hall'],'boss2':['꼬리 아홉','Nine Tails'],'final':['묵왕','The King of Silence']}
res={}
for f in sorted(glob.glob('out/*.mp3')):
    k=os.path.basename(f)[:-4];x=rd(f);d=len(x)/SR
    hop=SR//4;n=len(x)//hop;lv=20*np.log10(np.array([np.sqrt(np.mean(x[i*hop:(i+1)*hop]**2)+1e-9) for i in range(n)]));sm=np.convolve(lv,np.ones(12)/12,'same');med=np.median(sm)
    ok=np.where(sm>med-6.5)[0];end=min(d-1,(ok.max()+1)/4+1.5)
    N=1024;H=256;S=np.abs(np.fft.rfft(np.lib.stride_tricks.sliding_window_view(x,N)[::H]*np.hanning(N),axis=1));L=np.log1p(30*S);on=np.maximum(0,np.diff(L,axis=0)).sum(1);fr=SR/H
    # how much the sound changes between the 6 seconds before and after each moment
    B=np.array([L[:,a:b].mean(1) for a,b in [(1,6),(6,14),(14,30),(30,60),(60,120),(120,260),(260,512)]]).T;w=int(6*fr);cs=np.vstack([np.zeros(B.shape[1]),np.cumsum(B,0)]);nov=np.zeros(len(B))
    for i in range(w,len(B)-w):nov[i]=np.abs((cs[i+w]-cs[i])-(cs[i]-cs[i-w])).sum()/w
    pts=[];o=np.argsort(-nov)
    for i in o:
        t=i/fr
        if t<8 or t>d*.62 or any(abs(t-p)<18 for p in pts):continue
        a,b=max(0,i-int(.4*fr)),i+int(.4*fr);j=a+int(np.argmax(on[a:b]));pts.append(round(j/fr-.04,2))
        if len(pts)>=3:break
    st=sorted([0]+pts) if k not in('title','victory','defeat') else [0]
    res[k]={'f':k+'.mp3','ko':NAMES[k][0],'en':NAMES[k][1],'st':st,'end':round(end,1)}
    if k in('defeat',):res[k]['once']=1
    print(k.ljust(8),'%.0f'%d,st,'end',round(end,1))
pools={'title':['title'],'map':['map','map2','map3'],'calm':['calm','calm2','calm3'],'shop':['shop','shop2'],'spirit':['spirit','calm2'],'act1':['a1a','a1b','a1c','a1d'],'act2':['a2a','a2b','a2c','a2d'],'act3':['a3a','a3b','a3c','a3d'],'elite':['elite1','elite2','elite3'],'boss':['boss1','boss2'],'final':['final'],'victory':['victory'],'defeat':['defeat']}
json.dump({'songs':res,'pools':pools},open('/home/claude/g/app/data/songs.json','w'),ensure_ascii=False,separators=(',',':'))

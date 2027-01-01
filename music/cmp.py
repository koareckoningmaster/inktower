# cmp.py ids...: measures songs so takes can be compared with the ones the user chose by ear. One json and one picture per song in cmp/
import sys,json,os,numpy as np,librosa,warnings;warnings.filterwarnings('ignore')
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
SR=22050;H=512
def go(s):
    x,_=librosa.load(f'new/{s}.mp3',sr=SR,mono=False);x=np.atleast_2d(x);y=x.mean(0);d=len(y)/SR;side=(x[0]-x[-1])/2
    S=np.abs(librosa.stft(y,n_fft=2048,hop_length=H));P=S**2;f=librosa.fft_frequencies(sr=SR,n_fft=2048);R={}
    R['dur']=round(d,1);e=P.sum(0)+1e-9;tot=P.sum(1);T=tot.sum()
    for n,a,b in [('sub',20,60),('low',60,150),('lmid',150,500),('mid',500,2000),('pres',2000,6000),('air',6000,11000)]:R[n]=float(10*np.log10(tot[(f>=a)&(f<b)].sum()/T+1e-9))
    db=10*np.log10(e);sm=np.convolve(db,np.ones(130)/130,'same');R['lra']=float(np.percentile(sm,92)-np.percentile(sm,12))
    # tears: the level falls by 15 dB and more within a tenth of a second and comes back soon
    fr=SR/H;med=librosa.util.fix_length(np.array([np.median(db[max(0,i-22):i+22]) for i in range(len(db))]),size=len(db));low=(db<med-15);gaps=0;i=0;gl=[]
    while i<len(low):
        if low[i]:
            j=i
            while j<len(low) and low[j]:j+=1
            if (j-i)/fr>.05 and i>fr*2 and j<len(low)-fr*6:gaps+=1;gl.append(round(i/fr,1))
            i=j
        i+=1
    R['gaps']=gaps;R['gapt']=gl[:40]
    R['flat']=float(np.median(librosa.feature.spectral_flatness(S=S)));R['cent']=float(np.median(librosa.feature.spectral_centroid(S=S,sr=SR)))
    hS,pS=librosa.decompose.hpss(S,margin=1.0);R['harm']=float(10*np.log10((hS**2).sum()/((pS**2).sum()+1e-9)))
    on=librosa.onset.onset_strength(y=y,sr=SR,hop_length=H);ac=librosa.autocorrelate(on-on.mean(),max_size=int(fr*2.2));ac/=ac[0]+1e-9;a=int(fr*.3);k=a+int(np.argmax(ac[a:]));R['pulse']=float(ac[k]);R['bpm0']=round(60*fr/k,1)
    o=librosa.onset.onset_detect(onset_envelope=on,sr=SR,hop_length=H);R['ons']=round(len(o)/d,2)
    # one clear line: how far the strongest tone stands over the rest between 200 and 2500 Hz, and how often it glides
    C=np.abs(librosa.cqt(librosa.istft(hS*np.exp(1j*np.angle(librosa.stft(y,n_fft=2048,hop_length=H))),hop_length=H),sr=SR,hop_length=H,fmin=196,n_bins=36*4,bins_per_octave=36));top=C.max(0);R['line']=float(np.median(20*np.log10(top/(np.median(C,0)+1e-6)+1e-6)))
    p=C.argmax(0);dp=np.abs(np.diff(p));loud=top[1:]>np.median(top)*.6;R['glide']=float(((dp>0)&(dp<4)&loud).sum()/max(1,loud.sum()));R['hold']=float(((dp==0)&loud).sum()/max(1,loud.sum()))
    ch=librosa.feature.chroma_cqt(C=C,sr=SR,bins_per_octave=36,fmin=196).mean(1);M=np.array([6.35,2.23,3.48,2.33,4.38,4.09,2.52,5.19,2.39,3.66,2.29,2.88]);m=np.array([6.33,2.68,3.52,5.38,2.6,3.53,2.54,4.75,3.98,2.69,3.34,3.17]);N='C C# D D# E F F# G G# A A# B'.split();best=max((np.corrcoef(np.roll(t,i),ch)[0,1],N[i]+q) for t,q in((M,''),(m,'m')) for i in range(12));R['key']=best[1];R['keyc']=float(best[0])
    R['wide']=float(20*np.log10((np.sqrt((side**2).mean())+1e-9)/(np.sqrt((y**2).mean())+1e-9)));R['crest']=float(20*np.log10(np.abs(y).max()/(np.sqrt((y**2).mean())+1e-9)))
    R['clip']=int((np.abs(x)>.999).sum());R['start']=float(np.argmax(sm>np.median(sm)-8)/fr);tail=sm[-int(fr*12):];R['tail']=float(tail[:int(fr*2)].mean()-tail[-int(fr*2):].mean())
    json.dump(R,open(f'cmp/{s}.json','w'))
    ml=librosa.power_to_db(librosa.feature.melspectrogram(S=P,sr=SR,n_mels=160,fmax=10000),ref=np.max);fig=plt.figure(figsize=(16,2.5),dpi=100);ax=fig.add_axes([0,0,1,1]);ax.imshow(ml[:,::2],origin='lower',aspect='auto',cmap='magma',vmin=-62,vmax=-4,extent=[0,d,0,160]);ax.set_xticks(range(0,int(d),10));ax.tick_params(colors='w',direction='in',pad=-14,labelsize=7);ax.set_yticks([]);ax.text(.5,148,s,color='w',fontsize=11);fig.savefig(f'cmp/{s}.png');plt.close(fig)
    print(s,round(d),'s',R['key'],R['bpm0'],'gaps',gaps,flush=True)
for s in sys.argv[1:]:
    if not os.path.exists(f'cmp/{s}.json'):go(s)

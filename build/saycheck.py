# saycheck.py: measures every recorded line: does it decode, how loud, how fast, silence at the ends
import json,os,re,subprocess,sys,numpy as np,concurrent.futures as cf
L=json.load(open('saytts.json'));D=sys.argv[1] if len(sys.argv)>1 else 'say';sr=24000
def syl(t):return max(1,len(re.findall('[가-힣]',t)))
def one(q):
    r=subprocess.run(['ffmpeg','-v','error','-i',f"{D}/{q['k']}.mp3",'-f','f32le','-ar','24000','-ac','1','-'],capture_output=True);x=np.frombuffer(r.stdout,'<f4')
    if len(x)<1200:return q['k'],'EMPTY',0,0,0,0
    e=np.abs(x);i=np.where(e>max(.012,e.max()*.03))[0];st=len(re.findall(r'[.?!,]\s',q['t']));w=max(.05,(i[-1]-i[0])/sr-.28*st);n=syl(q['t']);rms=float(np.sqrt((x[e>.01]**2).mean()))
    return q['k'],n,round(n/w,2),round(rms,3),round(i[0]/sr,2),round((len(x)-i[-1])/sr,2)
with cf.ThreadPoolExecutor(2) as ex:R=list(ex.map(one,L))
bad=[r for r in R if r[1]=='EMPTY'];print(len(R),'lines, empty',len(bad),bad[:5]);A=np.array([r[1:] for r in R if r[1]!='EMPTY'],float)
for a,b in((1,1),(2,2),(3,4),(5,9),(10,24),(25,400)):
    v=A[(A[:,0]>=a)&(A[:,0]<=b)];print(f'{a}-{b} syllables: {len(v)} lines, syllables a second median {np.median(v[:,1]):.2f}, slowest {np.percentile(v[:,1],2):.2f}, fastest {np.percentile(v[:,1],98):.2f}')
print('loudness',np.percentile(A[:,2],[1,50,99]),'lead',np.percentile(A[:,3],[50,99]),'tail',np.percentile(A[:,4],[50,99]))
T={q['k']:q['t'] for q in L};S=sorted((r for r in R if r[1]!='EMPTY'),key=lambda r:r[2]);print('slowest',[(r[0],r[2],T[r[0]][:24]) for r in S[:8]]);print('fastest',[(r[0],r[2],T[r[0]][:24]) for r in S[-12:]]);print('quiet',[(r[0],r[3]) for r in sorted(R,key=lambda r:r[3])[:6]])

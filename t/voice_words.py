import sys;sys.path.insert(0,'/tmp')
ARGS=sys.argv[1:] or [9,10,11,12,13,14]
from grid import *
from scipy.io import wavfile
db=lambda x:round(float(20*np.log10(np.sqrt((x**2).mean())+1e-6)),1)
for o in [int(a) for a in ARGS]:
    V=[]
    for i in(1,2,3):
        y=wavfile.read(f'/tmp/am2/o{o}_{i}.wav')[1]/32768;t=free(y);V.append(C.hear(y));print('V',o,i,round(min(1,dist(J(t),J(TX[i]))/len(J(TX[i]))),2),t,'side',db((y[:,0]-y[:,1])/2),flush=True)
    print('V',o,{k:round(float(np.mean([v[k] for v in V])),2) for k in('scary','many','possessed','glitch')},flush=True)

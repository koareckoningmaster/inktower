# need.py: which start and end pictures still have to go to the video service. Same picture = one upload.
import json,hashlib,os,shutil,sys
G='/home/claude/g/anim/';R='/home/claude/animrepo/s/';C=json.load(open(G+'clips.json'));MF=G+'media.json';M=json.load(open(MF)) if os.path.exists(MF) else {}
def hh(f):return hashlib.sha1(open(f,'rb').read()).hexdigest()[:10]
if __name__=='__main__':
    os.makedirs(R,exist_ok=True);need=[]
    for c in C:
        if len(sys.argv)>1 and c['id'] not in sys.argv[1:]:continue
        for p in 'ab':
            f=G+f"start/{c['id']}_{p}.png";h=hh(f)
            if h not in M and h not in need:need.append(h);shutil.copy(f,R+h+'.png')
    json.dump(need,open(G+'need.json','w'));print(len(need),'pictures to send');print(' '.join(need))

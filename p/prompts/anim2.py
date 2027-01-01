# anim2.py out.json group=fig:move,... : a sheet of six key drawings from the finished figure
import sys,json
from moves import M
ids={}
for l in open('ids.txt'):
    a=l.split()
    if len(a)==2:ids[a[0]]=a[1]
HERO='8d85a7ca-be64-43c9-b0bd-a9fa1bef3cfe'
def head(right):return ("Key drawings for the animation of a 2D game. The same character as in the reference picture is painted six times in one picture, in an even grid of 3 columns and 2 rows with wide empty space between the drawings, so that nothing touches or overlaps. Every drawing shows exactly the same character: the same face, the same body, the same clothes, the same colors, the same weapon with the same size and the same crisp painting style as in the reference picture, always the complete body from head to feet and the complete weapon with empty space around it, always at exactly the same size, always seen from the same side and facing "+("RIGHT" if right else "LEFT")+", always with the feet on the same ground line in its row. Natural anatomy, strong, clear, dynamic poses with real weight. Every drawing holds exactly the same number of weapons as the reference picture, never a second or doubled blade, no afterimages. Only the character itself is painted: no motion lines, no white swirls or arcs, no speed streaks, no breath, no dust, no spray, no sparks, no ground, no shadow, no flying pieces, no numbers, no text, no frames. Transparent background. In reading order: ")
HX={'hero':" He has only one single knife. His black hood always stays on his head. "}
def one(k):
    i=k.split(':')[0];h=i=='hero';return {'model':'seedream_5_5','resolution':'2k','background':'transparent','use_unlim':False,'aspect_ratio':'3:2','prompt':head(h)+HX.get(i,'')+M[k],'medias':[{'value':HERO if h else ids['real/'+i],'role':'image_references'}],'use_case':'characters'}
if __name__=='__main__':
    L=sys.argv[2].split(',') if len(sys.argv)>2 and sys.argv[2]!='all' else list(M)
    out={}
    for n,k in enumerate(L):out.setdefault('g%02d'%(n//12),[]).append({'index':n%12,'params':one(k)})
    json.dump(out,open(sys.argv[1],'w'));print({k:[L[i*12+j] for j in range(len(v))] for i,(k,v) in enumerate(out.items())})

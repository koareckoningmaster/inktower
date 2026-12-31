import json,sys
from PIL import Image,ImageDraw
A='/home/claude/g/app/img/';U=json.load(open(A+'units.json'));P=json.load(open('pose1.json'))
def draw(rows,out,hh=250,cols=2):
    cells=[]
    for b in rows:
        names=[b]+[n for n in P if (n.rsplit('_',1)[0]==b or (b=='hero_idle' and n.startswith('hero_'))) and n in U]
        W=0;ims=[]
        for n in names:
            w,h,fx,gap,sc=U[n];k=hh/(U[b][1]/U[b][4])*(P.get(n,1));sw,sh=int(w/sc*k),int(h/sc*k);im=Image.open(A+f'u/{n}.webp').convert('RGBA').resize((max(1,sw),max(1,sh)));ims.append((im,int(fx/sc*k),int(gap/sc*k),n));W+=sw+14
        T=max(i[0].height for i in ims)+16;c=Image.new('RGB',(W,T),(112,112,118));d=ImageDraw.Draw(c);x=0
        for im,fx,gap,n in ims:c.paste(im,(x,T-im.height+gap-2),im);d.text((x+3,2),n.split('_')[-1]+' '+str(P.get(n,1)),fill=(255,30,30));x+=im.width+14
        cells.append(c)
    CW=max(c.width for c in cells);y=0;rowsH=[]
    for i in range(0,len(cells),cols):rowsH.append(max(c.height for c in cells[i:i+cols]))
    S=Image.new('RGB',(CW*cols,sum(rowsH)))
    for i,c in enumerate(cells):S.paste(c,((i%cols)*CW,sum(rowsH[:i//cols])))
    S.thumbnail((1590,2200));S.save(out,quality=86);print(S.size)
if __name__=='__main__':draw(sys.argv[2].split(','),sys.argv[1],int(sys.argv[3]),int(sys.argv[4]))

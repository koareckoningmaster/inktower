# tall.py out.json group=scene,... : the same place as an upright picture for phones. scene@tallbase:widetwin = its horror twin
import sys,json
ids={}
for l in open('scenes.txt'):
    a=l.split()
    if len(a)==2:ids[a[0]]=a[1]
F=("The reference picture shows a place in a dark card game. Paint exactly the same place again as a tall, upright picture for a phone: the same painting style, the same brushwork, the same light, the same colors, the same things and the same people in the same clothes. The camera stands in the same direction, only the format is different: there is more to see above (more height, more haze, more sky or ceiling) and more ground below, while the things at the far left and right edges move closer to the middle or are cut off. The painting fills the whole tall picture up to all four edges, no black bars, no frame, no writing. ")
G="We stand on the ground of this place ourselves: from the middle of the picture down to its lower edge there is one broad, completely flat, empty floor where fighters will stand. No people. "
W={'sc_rest':"The burning barrel and the chair with his red coat and his jaw mask stand complete in the middle of the lower half. ",'sc_shop':"The hooded peddler and his frame full of lamps sit complete in the middle of the picture, the patchwork lies in front of him. ",'sc_chest':"The flight case stands complete in the middle of the picture on its concrete step. ",
'sp_mountain':"The old man with the cat, the axe in the stump and the cable car are complete in the picture, the old man a little above the middle. ",'sp_samsin':"The knitting grandmother sits complete a little above the middle of the picture under the hanging socks. ",'sp_dragonking':"The old diver on the bench sits complete a little above the middle of the picture in the shaft of light. ",
'sc_victory':"The hero stands complete on his steel platform beside the antenna in the lower half, above him the wide evening sky, below him the city. ",'sc_defeat':"The puddle with the jaw mask, the strip of red cloth and the glass tube lies in the middle of the picture. ",'style_key':"The hero stands complete on the edge of the roof in the lower third, seen from behind. The transmission tower with its violet light stands complete in the upper third against the dark, calm sky. ",'hero_portrait':"The hero is shown from the hips up in the middle of the picture. "}
T="Edit the first reference picture. Keep its composition, the place and size of everything, its light and its painting style exactly as they are, so that the new picture fits exactly over the old one. The second reference picture shows what a rogue AI makes of the same place in a nightmare: paint the same horror into the first picture, the same people, faces, hands, hair and cables in the matching places. Serious, cold, quiet horror. The picture itself is whole: no black holes, no cut-out pieces. No blood, no writing, no frame."
if __name__=='__main__':
    out={}
    for g in sys.argv[2:]:
        k,l=g.split('=');R=[]
        for n,x in enumerate(l.split(',')):
            i,_,j=x.partition('@');m=j.split(':') if j else [ids[i]];p=T if j else F+(G if i.startswith('bg_') else W.get(i,''))
            R.append({'index':n,'params':{'model':'seedream_5_5','resolution':'1.5k','use_unlim':False,'aspect_ratio':'2:3','prompt':p,'medias':[{'value':v,'role':'image_references'} for v in m],'use_case':'edit' if j else 'illustration'}})
        out[k]=R
    json.dump(out,open(sys.argv[1],'w'));print({k:len(v) for k,v in out.items()})

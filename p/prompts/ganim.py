# ganim.py out.json group=sheetjob:ghostjob,... : paints a machine ghost onto a finished sheet of six drawings
import sys,json
P=("Edit the first reference picture, a sheet with six drawings of the same person for a game animation. Keep every one of the six drawings exactly where it is, at exactly the same size, in exactly the same pose, with the same weapon in the same place, so that the new sheet fits exactly over the old one. Keep the painting style. Only the person changes: in all six drawings the person has become the creature from the second reference picture, with the same head, the same body, the same clothes, the same colors, the same cables and the same pitch-black gaps with red and cyan edges as there. All six drawings show the same creature. The second picture is only the pattern for its look, not for its pose. "
"Always the complete body from head to feet. Transparent background with nothing else in it: no ground, no shadow, no motion lines, no numbers, no text, no frames.")
out={}
for g in sys.argv[2:]:
    k,l=g.split('=');out[k]=[{'index':n,'params':{'model':'seedream_5_5','resolution':'2k','background':'transparent','use_unlim':False,'aspect_ratio':'3:2','prompt':P,'medias':[{'value':v,'role':'image_references'} for v in x.split(':')],'use_case':'edit'}} for n,x in enumerate(l.split(','))]
json.dump(out,open(sys.argv[1],'w'));print({k:len(v) for k,v in out.items()})

s=open('scn.js').read()
s=s.replace("const fix=t=>","""const HE=' The hero from the reference picture stands in front of it, small and seen from behind: black hood up, his long oxblood-red leather coat clearly red in the light, the knife at his side. He is the only person in the picture.';
const FX={ev_well:HE,ev_gourd:HE,ev_train:HE,ev_wall:HE+' He holds the hand lamp.'};
B.ev_mirror.body=B.ev_mirror.body.replace('stands the hooded hero','stands the hero from the reference picture in his long oxblood-red coat, which is clearly red');
B.ev_tray.body+=' There is no person in the picture, and the walls are completely bare: no writing, no posters, no letters.';
for(const k in FX){B[k].body+=FX[k];B[k].ref='style_key and hero_idle'}
A.push({id:'story_7',size:'1536',ref:'hero_idle',body:'Close view. Three short pieces of thin neon sign tube, each bent into a different simple curve and glowing bright red, are fixed side by side on a small wire frame that stands on a dark workbench like a tiny sign. Close behind it, a little out of focus, the hero from the reference picture bends down and looks at them, the red light on his bone-white jaw mask and in his dark eyes. No writing.'});
B.story_7=A[A.length-1];
const fix=t=>""",1)
open('scn.js','w').write(s)

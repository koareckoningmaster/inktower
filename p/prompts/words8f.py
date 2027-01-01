import json
src=open('words8.py').read().split("W=[x.strip()")[0];exec(src)
def q(n,L,ar):return {'index':n,'params':{'model':'seedream_5_5','resolution':'1.5k','use_unlim':False,'aspect_ratio':ar,'prompt':P(L,'4 pictures of exactly the same size, 2 side by side and 2 rows'),'medias':[{'value':v,'role':'image_references'} for v in (A,B,C)],'use_case':'illustration'}}
F1=["Behind a desk an old examiner hands a man a paper with a red wax seal and shakes his hand; the tired man lets out his breath in relief. Amber.",
"A man sleeps deep under his blanket in a narrow bed while harsh noon light falls across his face; an old alarm clock without numbers rings on the crate beside him. Yellow light, blue shadow.",
"A hand picks up a lost leather wallet from the wet pavement, very close. Amber reflections.",
"The front desk of an old police station: an officer in a dark blue uniform with a cap sits behind it under a green lamp, prison bars in the background."]
F2=["An old woman stands in her front door at night, a man out of breath holds out to her the handbag she has lost. Magenta light from the street.",
"One picture divided down the middle, the same chopping board twice: on the left a clumsy hand with bandaged fingers, a knife and thick, crooked lumps of radish; on the right the same hand with the knife and one neat row of thin, perfectly even slices. Amber.",
"One huge ringed planet and a broken moon fill a sky full of stars, far below them stands the tiny figure of an astronaut, seen from behind. Deep blue and violet.",
"An old man stands very straight and lays his hand on the shoulder of his grown daughter; a big round gold medal on a red ribbon hangs on her chest and catches the light. Orange."]
G=["Hands lower big clay jars of food into a hole in the ground to keep them for the winter, earth heaped up beside it.",
"A woman shakes her head and holds her arm protectively in front of her friend, while a stranger with an outstretched finger accuses him.",
"One picture divided down the middle, the same strong man twice: on the left he trains alone at night with heavy ropes, on the right he stands as the winner of a fight in a ring, one fist raised. Nobody speaks.",
"Very close: a hand with a thick red pencil has crossed out one single box of a completely empty hand-drawn grid of boxes on paper. Nothing at all is written in the boxes or above them."]
json.dump({'a':[q(0,F1,'4:3'),q(1,F2,'4:3'),q(2,G,'3:2')]},open('w8f.json','w'));print('ok')

const {A,STYLE}=require('./art2.js');const fs=require('fs');const cp=require('child_process');
const root='/home/claude/g/art2/pack/Ink Tower Art Pack 2';fs.rmSync(root,{recursive:true,force:true});fs.mkdirSync(root+'/refs',{recursive:true});
const refs=new Set();const att=x=>x.ref.split(',').map(s=>s.trim()).filter(Boolean);A.forEach(x=>att(x).forEach(r=>refs.add(r)));
for(const r of refs)if(!fs.existsSync('/home/claude/g/gpt/src/'+r+'.png'))console.log('NO REF',r);
const full=x=>`${x.dir.startsWith('7')&&/frame_/.test(x.id)?STYLE.replace('No text, letters, numbers or logos anywhere.','No text, letters, numbers or logos.'):STYLE}\n\nTHIS IMAGE: ${x.body}\n\nSize: ${x.size}.${x.tr?' Transparent background PNG.':''}`;
let csv='order,file,folder,what it is,size,transparent,attach\n',all='# Ink Tower, pack 2: every image prompt\n\n',n=0;const k={};
A.forEach(x=>{n++;k[x.dir]=(k[x.dir]||0)+1;fs.mkdirSync(`${root}/${x.dir}`,{recursive:true});const nn=String(k[x.dir]).padStart(2,'0'),a=att(x).map(r=>'refs/'+r+'.png').join(', ');
 fs.writeFileSync(`${root}/${x.dir}/${nn} ${x.id}.txt`,'\ufeff'+`SAVE AS: ${x.id}.png\nSIZE: ${x.size}${x.tr?'\nBACKGROUND: transparent PNG':''}\nATTACH: ${a}\nFOR: ${x.name}\n\n----- PROMPT -----\n\n${full(x)}\n`);
 csv+=[n,x.id+'.png',x.dir,'"'+x.name.replace(/"/g,'""')+'"','"'+x.size+'"',x.tr?'yes':'no','"'+a.replace(/, /g,' + ')+'"'].join(',')+'\n';all+=`## ${n}. ${x.id}.png\n\n${x.name}\n\nSize: ${x.size}${x.tr?', transparent background':''}. Attach: ${a}\n\n${full(x)}\n\n---\n\n`});
fs.writeFileSync(root+'/shot_list.csv','\ufeff'+csv);fs.writeFileSync(root+'/ALL PROMPTS.md',all);fs.writeFileSync(root+'/STYLE.txt','\ufeff'+STYLE+'\n');
fs.writeFileSync(root+'/PASTE THIS FIRST.txt','\ufeff'+`This is pack 2 for my game Ink Tower (묵탑). You already made pack 1 (the V3 set) and I love it. The attached zip has STYLE.txt, shot_list.csv, one prompt file per image in ten numbered folders, and a "refs" folder with your own V3 images.

Please work like this:

1. Unzip it and read STYLE.txt and shot_list.csv.
2. The look is locked. Do not change it. For every image, open the reference files named on its ATTACH line first and match them exactly.
3. Make every image in shot_list.csv, in order, with the prompt text word for word, at the size it gives, with a real transparent background where the list says yes.
4. Folders 1, 2 and 4 are for animation. The character must be the SAME one as in its reference: same face, clothes, colors, weapon and line work, facing the same way, same body size, feet on the same line. Only the pose changes. Nothing may be cropped. Leave a clear margin on every side.
5. Folder 3 is animation too: six frames of one effect per sheet, in order, centered in each panel, on flat pure black.
6. Never put letters, numbers or Hangul in any image. The game adds all text itself.
7. Everything must read as Korean. If anything looks Japanese or Chinese, redo it before you go on.
8. When a folder is finished, give me a zip of it, with every file named exactly as in shot_list.csv. Then go on with the next folder.

Start with folder 1.
`);
fs.writeFileSync(root+'/START HERE.txt','\ufeff'+`INK TOWER ART PACK 2 (${A.length} images)

HOW TO USE IT
1. Open a new ChatGPT chat (or the one that made pack 1) and upload this whole zip.
2. Paste the text from "PASTE THIS FIRST.txt" and send it.
3. Send me each finished zip whenever you like, in any order. The game uses whatever has arrived.

THE FOLDERS, MOST USEFUL FIRST
${Object.keys(k).map(d=>d+': '+k[d]+' images').join('\n')}

1 to 4 are the animation: poses and effects. 5 is new battlefields, boss arenas and phone-shaped backgrounds.
6 and 9 are for your Korean: a picture for every grammar point and for the first 216 new words.
You can stop after any folder.

IF CHATGPT DRIFTS
Attach the reference image again and paste that one prompt file. Every file works on its own.
`);
fs.writeFileSync('refs.json',JSON.stringify([...refs]));console.log(n,k,refs.size,'refs');

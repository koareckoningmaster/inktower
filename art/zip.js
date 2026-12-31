const {A,STYLE}=require('./art.js');const fs=require('fs'),path=require('path');
const root='/home/claude/g/art/pack/Ink Tower ChatGPT Art Pack';for(const f of Object.values({1:'1 Start here',2:'2 Enemies',3:'3 Card pictures',4:'4 Places spirits icons events',5:'5 Interface effects story'}))fs.rmSync(root+'/'+f,{recursive:true,force:true});fs.mkdirSync(root+'/guides',{recursive:true});
const F={1:'1 Start here',2:'2 Enemies',3:'3 Card pictures',4:'4 Places spirits icons events',5:'5 Interface effects story'};
const guide=x=>/^cards_|^fx_/.test(x.id)?'grid_6_panels.png':/^relics|^icons_status/.test(x.id)?'grid_24_icons.png':x.id==='potions'?'grid_16_icons.png':x.id==='icons_map'?'grid_8_icons.png':/^events|^story/.test(x.id)?'grid_4_scenes.png':/^bg_/.test(x.id)?'stage_layout.png':/^frame|^card_back/.test(x.id)?'card_layout.png':/^(en_|el_|boss_)/.test(x.id)?'figure_facing_left.png':/^hero_(idle|guard|attack)/.test(x.id)?'figure_facing_right.png':'';
const att=x=>{const r=/^nothing/.test(x.ref)?[]:x.ref.split(' and ').map(s=>s.trim()+'.png');const g=guide(x);return ['guides/palette.png',...r,...(g?['guides/'+g]:[])]};
const sty=x=>/^frame|^card_back/.test(x.id)?STYLE.replace('No text, letters, numbers, logos, frames or borders anywhere.','No text, letters, numbers or logos anywhere.'):STYLE;
const full=x=>`${sty(x)}\n\nTHIS IMAGE: ${x.body}\n\nSize: ${x.size}.${x.tr?' Transparent background PNG.':''}${/^nothing/.test(x.ref)?'':' Match the look of style_key.png exactly.'}${guide(x)?' The layout guide shows only positions and spacing: do not draw its lines, numbers or words.':''}`;
let csv='order,file,folder,what it is,size,transparent,attach\n',all='# Ink Tower: every image prompt\n\n';let n=0,k={};
A.forEach(x=>{n++;const d=F[x.batch];k[x.batch]=(k[x.batch]||0)+1;fs.mkdirSync(`${root}/${d}`,{recursive:true});const nn=String(k[x.batch]).padStart(2,'0');
 const t=`SAVE AS: ${x.id}.png\nSIZE: ${x.size}${x.tr?'\nBACKGROUND: transparent PNG':''}\nATTACH: ${att(x).join(', ')}\nFOR: ${x.name}\n\n----- PROMPT -----\n\n${full(x)}\n`;fs.writeFileSync(`${root}/${d}/${nn} ${x.id}.txt`,'\ufeff'+t);
 csv+=[n,x.id+'.png',d,'"'+x.name.replace(/"/g,'""')+'"','"'+x.size+'"',x.tr?'yes':'no','"'+att(x).join(' + ')+'"'].join(',')+'\n';all+=`## ${n}. ${x.id}.png\n\n${x.name}\n\nSize: ${x.size}${x.tr?', transparent background':''}. Attach: ${att(x).join(', ')}\n\n${full(x)}\n\n---\n\n`});
fs.writeFileSync(root+'/shot_list.csv','\ufeff'+csv);fs.writeFileSync(root+'/ALL PROMPTS.md',all);fs.writeFileSync(root+'/STYLE.txt','\ufeff'+STYLE+'\n');
fs.writeFileSync(root+'/PASTE THIS FIRST.txt','\ufeff'+`You are making the art for my game, Ink Tower (묵탑), a dark Korean deckbuilder. The attached zip has everything: STYLE.txt, shot_list.csv, one prompt file per image in five numbered folders, and layout guides.

Please work like this:

1. Unzip it and read STYLE.txt and shot_list.csv.
2. Make style_key.png first, using "1 Start here/01 style_key.txt". Show it to me and wait. I will ask for changes until I approve it.
3. After I approve it, use style_key.png as the style reference for every other image. The colors, line weight and texture must match it.
4. Then go down shot_list.csv in order, one image per turn. Use the prompt text in that image's file word for word, at the size it gives, with a transparent background where the list says yes.
5. The files in "guides" only show positions and spacing. Never draw their lines, numbers or words.
6. For hero_attack, hero_guard, hero_portrait, sc_victory and sc_defeat, also use the finished hero_idle.png, so it is clearly the same person in the same clothes.
7. Never put letters, numbers or Hangul in any image. The game adds all text itself.
8. Everything must read as Korean. If anything looks Japanese or Chinese, redo it before showing me.
9. Say the file name with each image. When I say "next", make the next one. When a folder is finished, give me a zip of its images, each named exactly as in shot_list.csv.

Start with style_key.png now.
`);
fs.writeFileSync(root+'/START HERE.txt','\ufeff'+`INK TOWER ART PACK (${A.length} images)

HOW TO USE IT
1. Open a new ChatGPT chat and upload this whole zip.
2. Paste the text from "PASTE THIS FIRST.txt" and send it.
3. Redo style_key until you love it. Everything else copies its look.
4. Then keep saying "next".

IF CHATGPT FORGETS THE STYLE
Attach style_key.png again and paste the next prompt from its own .txt file. Every prompt file works on its own.

WHICH ONES MATTER MOST
Folder 1 changes the whole game (12 images). Then 2, 3, 4 and 5.
You can stop after any folder. The game uses stand-in art for anything missing.

SENDING THEM BACK
Drop the images or ChatGPT's zips into our chat, in any order. Exact file names help, but I can sort them if they get lost.
`);
console.log(n,k);

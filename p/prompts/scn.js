// scn.js out.json model group=id,id ... : places, scenes, card sheets and icons from w2/art1.js as orders for the painter
const {A,sty}=require('./art1.js');const B=Object.fromEntries(A.map(x=>[x.id,x]));const H='8d85a7ca-be64-43c9-b0bd-a9fa1bef3cfe',out={};
const M={gpt:{model:'none',resolution:'2k',quality:'medium',output_format:'png',use_unlim:false},s5:{model:'seedream_5_5',resolution:'1.5k',use_unlim:false},sd:{model:'seedream_v4_5',quality:'basic',use_unlim:true}}[process.argv[3]];
const R=x=>x.size.startsWith('1536')?'3:2':x.size.startsWith('1024×1536')?'2:3':'1:1';
const HE=' The hero from the reference picture stands in front of it, small and seen from behind: black hood up, his long oxblood-red leather coat clearly red in the light, the knife at his side. He is the only person in the picture.';
const FX={ev_well:HE,ev_gourd:HE,ev_train:HE,ev_wall:HE+' He holds the hand lamp.'};
B.ev_mirror.body=B.ev_mirror.body.replace('stands the hooded hero','stands the hero from the reference picture in his long oxblood-red coat, which is clearly red');
B.ev_tray.body+=' There is no person in the picture, and the walls are completely bare: no writing, no posters, no letters.';
for(const k in FX){B[k].body+=FX[k];B[k].ref='style_key and hero_idle'}
A.push({id:'story_7',size:'1536',ref:'hero_idle',body:'Close view. Three short pieces of thin neon sign tube, each bent into a different simple curve and glowing bright red, are fixed side by side on a small wire frame that stands on a dark workbench like a tiny sign. Close behind it, a little out of focus, the hero from the reference picture bends down and looks at them, the red light on his bone-white jaw mask and in his dark eyes. No writing.'});
B.story_7=A[A.length-1];
const fix=t=>t.replace(/the attached hero_idle\.png|hero_idle\.png/g,'the reference picture').replace(/, except where THIS IMAGE asks for them/,'');
for(const g of process.argv.slice(4)){const [k,l]=g.split('=');out[k]=l.split(',').map((id,i)=>{const x=B[id];if(!x)throw id;const h=/hero_idle/.test(x.ref);return {index:i,params:{...M,...(M.resolution&&/^(cards|relics|potions|icons|words|grammar)/.test(id)?{resolution:'2k'}:{}),aspect_ratio:R(x),prompt:fix(`${sty(x)}\n\nTHIS IMAGE: ${x.body}`),...(h?{medias:[{value:H,role:'image_references'}]}:{}),use_case:/^bg/.test(id)?'places':/^(relics|potions|icons)/.test(id)?'other':'illustration'}}})}
require('fs').writeFileSync(process.argv[2],JSON.stringify(out));console.log(Object.entries(out).map(([k,v])=>k+':'+v.length).join(' '),JSON.stringify(out).length);

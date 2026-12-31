// story.js: collects every spoken line of the story, gives it a speaker, writes story.json (for tts.py) and ../app/data/lines.json (text -> clip)
const fs=require('fs'),A='/home/claude/g/app/js/';const src=f=>fs.readFileSync(A+f+'.js','utf8');
const items=src('items'),rooms=src('rooms'),pages=src('pages');const L=[],seen=new Map();
// v voice, s speed, p pitch, r room
const CAST={n:{v:'F2',s:.93},mountain:{v:'M5',s:.9,p:.88,r:.12},samsin:{v:'F3',s:.88,p:.87},dragon:{v:'M2',s:.92,p:.79,r:.3},peddler:{v:'M3',s:.96,p:.96},well:{v:'F5',s:.9,p:1.04,r:.5},tiger:{v:'M5',s:.9,p:.74,r:.1},fortune:{v:'F3',s:.9,p:.95,r:.1},hero:{v:'M1',s:.92,p:.97}};
const add=(t,who)=>{t=t.trim();if(!t||seen.has(t))return;const k='st_'+String(L.length).padStart(3,'0');seen.set(t,k);L.push({k,t,who,...CAST[who]})};
const strs=(s,re)=>[...s.matchAll(re)].map(m=>m[1]);
// spirits
const sp=items.slice(items.indexOf('MT.SPIRITS={'),items.indexOf('things that happen in'));
sp.split('\n').forEach((l,i)=>{const w=/sp_mountain/.test(l)?'mountain':/sp_samsin/.test(l)?'samsin':/sp_dragonking/.test(l)?'dragon':null;if(!w)return;const a=l.indexOf('say:['),b=l.indexOf('gifts:');strs(l.slice(a,b),/\['([^']+)','/g).forEach(t=>add(t,w))});
add('먼저 네 상처를 고쳐 주마.','samsin');add('먼저 네 상처를 고쳐 주마.','dragon');
// events: descriptions and results; speech goes to the one who speaks
const ev=items.slice(items.indexOf('MT.EVENTS=['));const E=ev.split(/\n\{id:'/).slice(1);for(const e of E){const id=e.slice(0,e.indexOf("'"));const who={well:'well',tiger:'tiger',fortune:'fortune'}[id];const tx=e.slice(e.indexOf('tx:['),e.indexOf('\n'));strs(tx,/\['([^']+)','/g).concat(strs(e,/return \['([^']+)','/g)).forEach(t=>add(t,/^“.*”$/.test(t)&&who?who:'n'))}
// the wall, the pictures, the memories
strs(rooms.slice(rooms.indexOf('MT.rm.wall='),rooms.indexOf('MT.pages=')),/\['([^']+\.)','/g).forEach(t=>add(t,'n'));
strs(rooms.slice(rooms.indexOf('const INTRO='),rooms.indexOf('MT.intro4=')),/\[\d,'([^']+)','/g).forEach(t=>add(t,'n'));add('탑이 무너지고, 잃어버린 말들이 도시로 돌아왔다.','n');
strs(pages.slice(pages.indexOf('MT.MEM=['),pages.indexOf('MT.newPages')),/tx:'([^']+)'/g).forEach(t=>add(t,'hero'));
// the peddler
const pd=rooms.slice(rooms.indexOf('const HAWK='),rooms.indexOf('/*hawk*/'));strs(pd,/\['([^']+)','/g).forEach(t=>add(t,'peddler'));
fs.writeFileSync('story.json',JSON.stringify(L,null,0));fs.writeFileSync('/home/claude/g/app/data/lines.json',JSON.stringify(Object.fromEntries([...seen])));
console.log(L.length,'lines',L.reduce((a,l)=>(a[l.who]=(a[l.who]||0)+1,a),{}));

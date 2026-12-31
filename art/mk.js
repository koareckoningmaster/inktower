const {A,STYLE}=require('./art.js');const fs=require('fs');
const esc=s=>s.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;');
const B={1:['Start here','These 12 change the look of the whole game. Make the key art first, then attach it to every prompt after it so everything matches.'],2:['Enemies','One monster per image, all with a transparent background.'],3:['Card pictures','Six cards per image. I cut the panels apart for you.'],4:['Places, spirits, icons and events','Scenes and small objects.'],5:['Interface, effects and story','Card frames, small icons, slashes and story scenes. These can come last.']};
const item=x=>`<li id="${x.id}"><label class="tick"><input type="checkbox" id="c_${x.id}"><span class="sr">Done: ${esc(x.name)}</span></label>
<div class="what"><h3>${esc(x.name)}</h3><p class="meta"><b>${x.id}.png</b> · ${x.size}${x.tr?' · transparent background':''} · attach: ${esc(x.ref)}</p><p class="body">${esc(x.body).replace(/\n/g,'<br>')}</p></div>
<button class="copy" data-id="${x.id}">Copy prompt</button></li>`;
const data=Object.fromEntries(A.map(x=>[x.id,`${/^frame|^card_back/.test(x.id)?STYLE.replace('logos, frames or borders anywhere','or logos anywhere').replace('numbers, or logos','numbers or logos'):STYLE}\n\nTHIS IMAGE: ${x.body}\n\nSize: ${x.size}.${x.tr?' Transparent background PNG.':''}${/^nothing/.test(x.ref)?'':' Match the look of the attached image'+(/ and /.test(x.ref)?'s':'')+' exactly.'}`]));
const html=`<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>Ink Tower art prompts</title>
<meta name="claude:search" content="A checklist of ${A.length} image prompts for 묵탑 (Ink Tower), a dark Korean deckbuilder game in black, gray and oxblood. Each prompt has a copy button, a file name, a size and a done box, grouped into five batches: key art and bosses, enemies, card pictures, places and icons, and interface and story.">
<meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Black+Han+Sans&family=IBM+Plex+Sans+KR:wght@400;600&display=swap">
<style>
:root{color-scheme:dark;--bg:#0b0a0b;--slab:#171416;--ink:#ece5da;--dim:#a49d97;--ox:#6b0f16;--red:#c4222d}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.6 "IBM Plex Sans KR","Apple SD Gothic Neo","Malgun Gothic",sans-serif;color-scheme:dark;overflow-x:clip}
h1,h2{font-family:"Black Han Sans","IBM Plex Sans KR",sans-serif;font-weight:400;line-height:1.05;margin:0}
h1{font-size:clamp(34px,6vw,52px)}h2{font-size:clamp(28px,4vw,38px)}h3{font-size:17px;margin:0}
.wrap{max-width:1080px;margin:auto;padding-inline:max(16px,3vw)}
a{color:inherit}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}
button{font:600 15px/1 "IBM Plex Sans KR",sans-serif;min-height:44px;padding:0 18px;border:0;background:var(--ink);color:#141113;cursor:pointer}
button:hover{background:#fff}:focus-visible{outline:3px solid var(--red);outline-offset:3px}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style></head><body>
<style>
header{position:relative;background:var(--ox);overflow:hidden}
header .wrap{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,.85fr);gap:24px;align-items:end;min-height:min(56vh,440px)}
header .t{padding-block:40px 34px;position:relative}header p{max-width:54ch;margin:14px 0 0}
header svg{display:block;width:100%;height:100%;max-height:440px;align-self:end}
@media(max-width:700px){header .wrap{grid-template-columns:1fr;min-height:0}header svg{height:190px;order:-1}header .t{padding-block:0 28px}}
</style>
<header><div class="wrap"><div class="t"><h1>묵탑 · Ink Tower</h1>
<p>${A.length} pictures turn the first playable version into your finished game. Paste each prompt into ChatGPT, save the picture under the file name shown, and send it back in our chat in any order.</p>
<p>The game runs without them, so you can stop after any batch.</p></div>
<svg viewBox="0 0 420 440" preserveAspectRatio="xMidYMax meet" aria-hidden="true"><g fill="#0b0a0b"><path d="M0 440V404q60-12 120-4t130 2 170 0v38z"/><path d="M204 404V364H296V404zM157 367Q199 363 196 347H304Q301 363 343 367L338 374H162zM210 349.2V313H290V349.2zM170 316Q206 312 204 298H296Q294 312 330 316L325 323H175zM216 300.08V268H284V300.08zM181 271Q212 267 210 254H290Q288 267 319 271L314 278H186zM220 256.072V227H280V256.072zM191 230Q217 226 216 215H284Q283 226 309 230L304 237H196zM225 216.6648V190H275V216.6648zM199 193Q222 189 220 179H280Q278 189 301 193L296 200H204zM228 181.39832V158H272V181.39832zM206 161Q226 157 225 148H275Q274 157 294 161L289 168H211zM231 149.85848800000002V129H269V149.85848800000002zM212 132Q229 128 228 120H272Q271 128 288 132L283 139H217zM234 121.67263920000002V103H266V121.67263920000002zM218 106Q232 102 231 95H269Q268 102 282 106L277 113H223zM243 100L247 63H253L257 100z"/></g><g fill="#a3161f"><rect x="233" y="379" width="33" height="16"/><rect x="238" y="280" width="25" height="13"/><rect x="239" y="238" width="21" height="12"/><rect x="242" y="167" width="16" height="9"/></g><g fill="#ece5da"><path d="M66 372l20-34 8 5-18 33zM112 330l24-26 6 7-23 25zM150 270l22-18 4 8-21 17zM128 216l22-10 3 8-22 9zM176 176l18-12 4 7-18 12z" opacity=".9"/></g></svg></div></header>
<style>
nav{position:sticky;top:0;z-index:2;background:var(--bg);border-bottom:1px solid #2c2629}
nav .wrap{display:flex;gap:22px;overflow-x:auto;align-items:center;min-height:54px;white-space:nowrap}nav a{text-decoration:none;color:var(--dim)}nav a:hover{color:var(--ink)}nav a,nav output{flex:none}nav output{margin-left:auto;color:var(--ink);font-weight:600}@media(max-width:700px){nav output{order:-1;margin:0}}
section{padding-block:44px 8px}section>div>p{color:var(--dim);max-width:66ch;margin:10px 0 20px}
ol{list-style:none;margin:0;padding:0}li{display:grid;grid-template-columns:44px minmax(0,1fr) auto;gap:6px 14px;padding:20px 0;border-top:1px solid #2c2629;align-items:start}
.tick{display:grid;place-items:center;width:44px;height:44px;margin-left:-10px;cursor:pointer}.tick input{width:22px;height:22px;accent-color:var(--red);margin:0}
.meta{margin:2px 0 8px;color:var(--dim);font-size:14px}.meta b{color:var(--ink);font-weight:600}.body{margin:0;max-width:72ch}
li:has(input:checked) .body{display:none}li:has(input:checked) h3{color:var(--dim);text-decoration:line-through}
.style{background:var(--slab);padding:22px;margin-top:36px}.style p{margin:8px 0 0}.steps{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:22px;margin:0;padding-top:34px}.steps div{border-top:3px solid var(--red);padding-top:12px}
footer{padding-block:40px 70px;color:var(--dim)}
@media(max-width:700px){li{grid-template-columns:36px minmax(0,1fr)}.copy{grid-column:2;justify-self:start}.steps{grid-template-columns:1fr}}
</style>
<nav><div class="wrap"><a href="#b1">Start here</a><a href="#b2">Enemies</a><a href="#b3">Cards</a><a href="#b4">Places and icons</a><a href="#b5">Interface and story</a><output id="n" for="">0 of ${A.length} done</output></div></nav>
<main><div class="wrap"><div class="steps"><div><h3>Make the key art first</h3>It sets the style. Redo it until you love it, because everything copies it.</div><div><h3>Attach it to every other prompt</h3>Each prompt says what to attach. Staying in one ChatGPT chat also helps the pictures match.</div><div><h3>Keep Hangul out of the pictures</h3>The game draws all Korean text itself, so it is always spelled right.</div></div>
<div class="style"><h3>Style rules inside every prompt</h3><p>${esc(STYLE)}</p></div></div>
${[1,2,3,4,5].map(b=>`<section id="b${b}"><div class="wrap"><h2>${B[b][0]}</h2><p>${B[b][1]}</p><ol>${A.filter(x=>x.batch===b).map(item).join('\n')}</ol></div></section>`).join('\n')}
</main><footer><div class="wrap">Your ticks are saved in this browser only.</div></footer>
<script>{const P=${JSON.stringify(data).replace(/</g,'\\u003c')};
let S={};try{S=JSON.parse(localStorage.getItem('muktap-art')||'{}')}catch(e){}
const n=document.getElementById('n'),box=[...document.querySelectorAll('.tick input')],count=()=>{n.textContent=box.filter(b=>b.checked).length+' of '+box.length+' done'};
box.forEach(b=>{b.checked=!!S[b.id];b.onchange=()=>{S[b.id]=b.checked?1:0;try{localStorage.setItem('muktap-art',JSON.stringify(S))}catch(e){}count()}});count();
document.querySelectorAll('.copy').forEach(b=>b.onclick=async()=>{const t=P[b.dataset.id];let ok=false;try{await navigator.clipboard.writeText(t);ok=true}catch(e){const a=document.createElement('textarea');a.value=t;document.body.append(a);a.select();try{ok=document.execCommand('copy')}catch(_){}a.remove()}
b.textContent=ok?'Copied':'Copy failed';setTimeout(()=>b.textContent='Copy prompt',1600)})}</script>
</body></html>`;
fs.writeFileSync('page/index.html',html);console.log(html.length);

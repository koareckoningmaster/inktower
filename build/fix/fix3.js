/* fix3.js: a sentence for the next 200 words after the beginner list, with tap meanings. Runs after fix2.js; safe to run twice. */
const fs=require('fs'),P=__dirname+'/../study.json',TP=__dirname+'/../tts1.json';const D=JSON.parse(fs.readFileSync(P,'utf8')),T=JSON.parse(fs.readFileSync(TP,'utf8'));let k=0,n=0;const V=['F5','M4','F1','M1','F3'],F=['F5','F1','F3'],M=['M4','M1'];const have=new Set(T.map(t=>t.k)),say=[];
for(const l of fs.readFileSync(__dirname+'/ex3.txt','utf8').split('\n')){if(!l.trim())continue;const [w,ko,en,hl]=l.split('|');const o=D.w.find(z=>z.l===w);if(!o)throw Error('no word '+w);if(!ko.includes(hl))throw Error('hl '+l);const key='sx_c'+String(k).padStart(3,'0');
  /* 언니 is what a woman says, 형 what a man says */
  const v=/언니|오빠/.test(ko)?F[k%3]:/(^| )형(은|이|의| )|누나/.test(ko)?M[k%2]:V[k%5];o.ex=[ko,en,key,hl];say.push({k:key,t:ko,v});k++;n++}
for(const s of say)if(!have.has(s.k))T.push(s);let g=0;
const add=(a,b)=>{if(!D.gl[a]){D.gl[a]=b;g++}};for(const l of fs.readFileSync(__dirname+'/gl3.txt','utf8').split('\n')){const i=l.indexOf('=');if(i>0)add(l.slice(0,i).trim(),l.slice(i+1).trim())}
if(fs.existsSync(__dirname+'/auto3.json'))for(const [a,b] of Object.entries(JSON.parse(fs.readFileSync(__dirname+'/auto3.json','utf8'))))add(a,b);
fs.writeFileSync(P,JSON.stringify(D));fs.writeFileSync(TP,JSON.stringify(T));fs.writeFileSync(__dirname+'/voice3.json',JSON.stringify(say));
const bare=t=>t.replace(/^[^가-힣A-Za-z0-9]+|[^가-힣A-Za-z0-9]+$/g,'');const miss=[];for(const s of say)for(const t of s.t.split(' '))if(!D.gl[t]&&!D.gl[bare(t)])miss.push(bare(t));
console.log('sentences',n,'new tap meanings',g,'still without',[...new Set(miss)].join(' ')||'none');

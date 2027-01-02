// worklet.mjs in.f32 orders.json out.f32 : sends a song (stereo, 44100) through the game's own glitch-worklet.js, offline. orders: [[sent at, order], ...]
import fs from 'node:fs';import vm from 'node:vm';
const [,,inp,ord,out]=process.argv,SR=44100;let K=null;
const ctx={sampleRate:SR,currentTime:0,AudioWorkletProcessor:class{constructor(){this.port={}}},registerProcessor:(n,c)=>{K=c},console};vm.createContext(ctx);
vm.runInContext(fs.readFileSync('/home/claude/g/app/js/glitch-worklet.js','utf8'),ctx);
const b=fs.readFileSync(inp),x=new Float32Array(b.buffer,b.byteOffset,b.length/4),n=x.length/2,y=new Float32Array(n*2),O=JSON.parse(fs.readFileSync(ord)),p=new K();let q=0;
for(let i=0;i+128<=n;i+=128){const t=i/SR;ctx.currentTime=t;while(q<O.length&&O[q][0]<=t){p.port.onmessage({data:O[q][1]});q++}
 const a=new Float32Array(128),c=new Float32Array(128),d=new Float32Array(128),e=new Float32Array(128);for(let j=0;j<128;j++){a[j]=x[(i+j)*2];c[j]=x[(i+j)*2+1]}p.process([[a,c]],[[d,e]]);for(let j=0;j<128;j++){y[(i+j)*2]=d[j];y[(i+j)*2+1]=e[j]}}
fs.writeFileSync(out,Buffer.from(y.buffer));

const fs=require('fs'),vm=require('vm');const R='/home/claude/koareckoningmaster/topik/';
const out={};for(const f of fs.readdirSync(R).filter(x=>/^aud_.*\.js$/.test(x))){const w={};const ctx={window:w,Object};vm.createContext(ctx);try{vm.runInContext(fs.readFileSync(R+f,'utf8'),ctx)}catch(e){console.log('ERR',f,e.message);continue}
 const flat={};const walk=(o,p)=>{for(const k in o){const v=o[k];if(typeof v==='string'&&v.length>200)flat[p+k]=v;else if(v&&typeof v==='object')walk(v,p+k+'/')}};walk(w,'');
 const ks=Object.keys(flat);console.log(f.padEnd(18),String(ks.length).padStart(5),(ks[0]||'').padEnd(22),(ks[Math.floor(ks.length/2)]||'').padEnd(22),(flat[ks[0]]||'').slice(0,40));}

const {W,LG}=require('./bank.js');const L=require('./lem.json');
const inL=new Set(L.A.map(e=>e.l));
const a=L.A.filter(e=>!(e.ix>=0&&e.ix<450));
const ex=Object.keys(W.WIDX).filter(w=>!inL.has(w)&&W.WIDX[w]>=450&&LG[w]);
console.log(a.length,ex.length);
console.log('LESSON:',a.map(e=>e.l).join(' '));
console.log('\nEXTRA:',ex.join(' '));

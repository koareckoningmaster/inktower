/* vclock.js: a clock that only moves when told to. The game thinks that every picture took exactly 1/30 of a second, however slow the test machine is.
   VC.start() freezes time, VC.step(ms) moves timers, animation frames, CSS and script animations and films forward together. */
(()=>{
 const W=window,RD=Date,pn=performance.now.bind(performance),raf=W.requestAnimationFrame.bind(W),caf=W.cancelAnimationFrame.bind(W),sT=W.setTimeout.bind(W),cT=W.clearTimeout.bind(W),sI=W.setInterval.bind(W),cI=W.clearInterval.bind(W);
 let on=false,vt=0,p0=0,d0=0,id=5e8,T=new Map(),R=new Map();const seen=new Map();
 const now=()=>on?p0+vt:pn();performance.now=now;
 class D extends RD{constructor(...a){a.length?super(...a):super(D.now())}static now(){return on?d0+vt:RD.now()}}W.Date=D;
 const mc=new MessageChannel();let wake=null;mc.port1.onmessage=()=>{const w=wake;wake=null;w&&w()};const macro=()=>new Promise(r=>{wake=r;mc.port2.postMessage(0)});
 W.setTimeout=(f,ms,...a)=>{if(!on)return sT(()=>{if(!on)return f(...a);const i=id++;T.set(i,{f:()=>f(...a),t:vt})},ms);const i=id++;T.set(i,{f:typeof f==='function'?()=>f(...a):()=>0,t:vt+Math.max(0,+ms||0)});return i};
 W.clearTimeout=i=>{T.delete(i);cT(i)};
 W.setInterval=(f,ms,...a)=>{const i=id++;if(!on){const r=sI(()=>f(...a),ms);T.set(i,{real:r,f:()=>f(...a),t:0,every:ms});return i}T.set(i,{f:()=>f(...a),t:vt+ms,every:Math.max(1,ms)});return i};
 W.clearInterval=i=>{const x=T.get(i);if(x&&x.real)cI(x.real);T.delete(i);cI(i)};
 W.requestAnimationFrame=f=>{if(!on)return raf(t=>{if(on){const i=id++;R.set(i,f)}else f(t)});const i=id++;R.set(i,f);return i};W.cancelAnimationFrame=i=>{R.delete(i);caf(i)};
 /* script and CSS animations: held, and moved by hand */
 const hold=a=>{if(seen.has(a)||a.playState==='finished'||a.playState==='idle')return;seen.set(a,1);const t=a._c0!=null?a._c0:0;try{a.pause();a.currentTime=t}catch(e){}};
 const an=Element.prototype.animate;Element.prototype.animate=function(...k){const a=an.apply(this,k);if(on){a._c0=0;hold(a)}return a};
 const moveAnims=ms=>{for(const a of document.getAnimations())hold(a);for(const a of [...seen.keys()]){if(a.playState==='idle'||a.playState==='finished'){seen.delete(a);continue}let e=Infinity;try{e=a.effect?a.effect.getComputedTiming().endTime:0}catch(x){}const c=(+a.currentTime||0)+ms*(a.playbackRate||1);if(c>=e){seen.delete(a);try{a.finish()}catch(x){}}else a.currentTime=c}};
 const due=lim=>{let b=null,bi=0;for(const [i,x] of T)if(!x.real&&x.t<=lim&&(!b||x.t<b.t)){b=x;bi=i}return b&&[bi,b]};
 W.VC={get t(){return vt},log:[],start(){if(on)return;p0=pn();d0=RD.now();on=true;vt=0;for(const [i,x] of T)if(x.real){cI(x.real);x.real=0;x.t=x.every}for(const a of document.getAnimations()){a._c0=+a.currentTime||0;hold(a)}},
  async step(ms){const end=vt+ms;let n=0;/* timers in order, with room for promises between them */
   for(;;){const q=due(end);if(!q)break;const [i,x]=q;vt=Math.max(vt,x.t);if(x.every)x.t+=x.every;else T.delete(i);try{x.f()}catch(e){console.error('timer '+(e.stack||e))}await macro();if(++n>4000)break}
   vt=end;moveAnims(ms);await macro();const L=[...R.values()];R.clear();for(const f of L){try{f(now())}catch(e){console.error('frame '+(e.stack||e))}}await macro();
   for(const v of document.querySelectorAll('video'))0;for(const v of (W.VCV||[])){if(v.duration){v.pause();v.currentTime=(v.currentTime+ms/1000)%v.duration;await new Promise(r=>{v.onseeked=r;sT(r,300)})}}
   for(const a of document.getAnimations())hold(a);return vt}};
})();

/* post.js : the picture itself breaks, on the side where the enemies stand. Four ways: lost packets, slices, bent circuits, one bit.
   The finished frame of the stage goes through one more shader for the length of a few frames. It comes seldom and mostly for a reason: something
   in front of him uses its power, or he was hit hard. A healthy man never sees it; at ten points or less it does not let him go */
(R=>{
const MT=R.MT,S0=MT.Stage.prototype,now=()=>performance.now(),rnd=(a,b)=>a+Math.random()*(b-a),any=L=>L[Math.floor(Math.random()*L.length)],clamp=(v,a,b)=>Math.max(a,Math.min(b,v));
const V='attribute vec2 q;varying vec2 p;void main(){p=q*.5+.5;gl_Position=vec4(q,0.,1.);}';
/* a: this frame, b: what was on the screen before. k: how strong, s: chance, sd: from where to where, in parts of the width */
const F=`#ifdef GL_FRAGMENT_PRECISION_HIGH
precision highp float;
#else
precision mediump float;
#endif
varying vec2 p;uniform sampler2D a,b;uniform vec2 res,sd;uniform float t,s,k,m,z;
float h2(vec2 v){return fract(sin(dot(mod(v,vec2(289.)),vec2(12.9898,78.233))+s*.071)*43758.5453);}
float h1(float x){return h2(vec2(x,x*.37+1.7));}
float ns(vec2 v){vec2 i=floor(v),f=fract(v);f=f*f*(3.-2.*f);return mix(mix(h2(i),h2(i+vec2(1.,0.)),f.x),mix(h2(i+vec2(0.,1.)),h2(i+vec2(1.,1.)),f.x),f.y);}
vec3 A(vec2 u){return texture2D(a,clamp(u,0.,1.)).rgb;}
vec3 B(vec2 u){return texture2D(b,clamp(u,0.,1.)).rgb;}
float lum(vec3 c){return dot(c,vec3(.3,.59,.11));}
/* inside the broken side every row begins somewhere else */
float from(float row){return sd.x+(h2(vec2(row,71.))-.5)*.16;}
float soft(float x,float w){return smoothstep(sd.x-w,sd.x+w*.6,x)*(1.-smoothstep(sd.y-w*.3,sd.y+w*.4,x));}
void main(){vec2 u=p;vec3 c=A(u);
 if(m<1.5){/* lost packets: after the gap a row is frozen, smeared or comes from a wrong place */
  float e=floor(t*5.),row=floor(u.y*17.),r=h2(vec2(row,e)),f=from(row),x0=f+h2(vec2(row,e+3.))*(min(1.,sd.y)-f)*.6;
  if(r<k*.72&&u.x>x0&&u.x<sd.y+(h2(vec2(row,e+5.))-.5)*.06){float w=h2(vec2(floor((u.x-x0)*24.),row+e));if(w<.58)c=B(u);else if(w<.80)c=A(vec2(x0,u.y));else if(w<.87)c=vec3(.24,.26,.26);else if(w<.88)c=vec3(.05,.34,.15);else c=A(vec2(sd.x+fract((u.x-sd.x+.17)/(min(1.,sd.y)-sd.x))*(min(1.,sd.y)-sd.x),fract(u.y+.09)));}}
 else if(m<2.5){/* slices slip sideways */
  float e=floor(t*10.),r=floor(u.y*8.+ns(vec2(u.y*3.,e))*3.),f=from(r+20.),d=(h2(vec2(r,e))-.5)*step(.30,h2(vec2(r,e+7.)))*.30*k,w=min(1.,sd.y)-f;if(u.x>f&&u.x<sd.y&&abs(d)>.004)c=A(vec2(f+fract((u.x-f+d)/w)*w,u.y));}
 else if(m<3.5){/* bent circuits: brightness bends the picture, colors fold over */
  float q=soft(u.x+(ns(vec2(u.y*5.,s))-.5)*.16,.13)*k,l=lum(c),on=step(.42,ns(vec2(u.y*6.,t*4.+s)));vec2 w=u+vec2(sin(l*15.+t*9.),cos(l*9.+u.y*30.)*.6)*.045*q*on;vec3 x=A(w),o=abs(fract(x*vec3(2.1,2.7,3.3)+vec3(.0,.2,.45)+t*.35)*2.-1.);c=mix(c,mix(x,o*min(1.,.25+l*1.6),.85*on*smoothstep(.05,.22,l)),q);}
 else{/* one bit is left, and its border crumbles into blocks */
  vec2 g=floor(gl_FragCoord.xy/(3.*z));float q=soft(u.x,.15)*k,big=h2(floor(gl_FragCoord.xy/(22.*z))+3.)*.75+h2(g)*.25;if(q>big)c=vec3(step(.16+.34*h2(g),lum(c)))*vec3(.82,.95,1.);}
 gl_FragColor=vec4(c,1.);}`;
/* name: number, course, shortest, longest ms */
const M={loss:[1,'hold',240,600],slice:[2,'hold',120,340],circuit:[3,'bell',240,520],onebit:[4,'snap',90,230]};
MT.POST={M};
/* ---------- programs and targets ---------- */
const init=S0.init;S0.init=function(){this.pk=null;return init.call(this)};
const prog=(S,i)=>{const gl=S.gl,K=S.pk||(S.pk={p:[],t:null});if(K.p[i])return K.p[i];const c=(t,s)=>{const x=gl.createShader(t);gl.shaderSource(x,s);gl.compileShader(x);if(!gl.getShaderParameter(x,gl.COMPILE_STATUS)&&!gl.isContextLost())console.error('post '+i,gl.getShaderInfoLog(x));return x};const p=gl.createProgram();gl.attachShader(p,c(gl.VERTEX_SHADER,V));gl.attachShader(p,c(gl.FRAGMENT_SHADER,i===0?'precision mediump float;varying vec2 p;uniform sampler2D a;void main(){gl_FragColor=vec4(texture2D(a,p).rgb,1.);}':F));gl.bindAttribLocation(p,0,'q');gl.linkProgram(p);const u={},n=gl.getProgramParameter(p,gl.ACTIVE_UNIFORMS);for(let j=0;j<n;j++){const a=gl.getActiveUniform(p,j);u[a.name]=gl.getUniformLocation(p,a.name)}return K.p[i]={p,u}};
const target=S=>{const gl=S.gl,K=S.pk||(S.pk={p:[],t:null}),w=S.cv.width,h=S.cv.height;if(K.t&&K.w===w&&K.h===h)return K;if(K.t)for(const x of K.t){gl.deleteTexture(x.t);gl.deleteFramebuffer(x.f)}K.w=w;K.h=h;K.i=0;K.t=[0,1,2].map(()=>{const t=gl.createTexture(),f=gl.createFramebuffer();gl.bindTexture(gl.TEXTURE_2D,t);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,w,h,0,gl.RGBA,gl.UNSIGNED_BYTE,null);for(const q of [gl.TEXTURE_WRAP_S,gl.TEXTURE_WRAP_T])gl.texParameteri(gl.TEXTURE_2D,q,gl.CLAMP_TO_EDGE);for(const q of [gl.TEXTURE_MIN_FILTER,gl.TEXTURE_MAG_FILTER])gl.texParameteri(gl.TEXTURE_2D,q,gl.LINEAR);gl.bindFramebuffer(gl.FRAMEBUFFER,f);gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.COLOR_ATTACHMENT0,gl.TEXTURE_2D,t,0);return {t,f}});gl.bindFramebuffer(gl.FRAMEBUFFER,null);if(!K.b){K.b=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,K.b);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,1,-1,-1,1,-1,1,1,-1,1,1]),gl.STATIC_DRAW)}return K};
const free=S=>{const K=S.pk;if(!K||!K.t||!S.gl)return;for(const x of K.t){S.gl.deleteTexture(x.t);S.gl.deleteFramebuffer(x.f)}K.t=null};
const pass=(S,K,P,tex,prev,X)=>{const gl=S.gl,u=P.u;gl.useProgram(P.p);gl.bindBuffer(gl.ARRAY_BUFFER,K.b);gl.enableVertexAttribArray(0);gl.vertexAttribPointer(0,2,gl.FLOAT,false,0,0);gl.activeTexture(gl.TEXTURE1);gl.bindTexture(gl.TEXTURE_2D,prev||tex);gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,tex);gl.uniform1i(u.a,0);if(X){if(u.b)gl.uniform1i(u.b,1);const f=(n,v)=>{if(u[n])gl.uniform1f(u[n],v)};if(u.res)gl.uniform2f(u.res,K.w,K.h);if(u.sd)gl.uniform2f(u.sd,X.sd[0],X.sd[1]);f('t',S.t%500);f('s',X.s);f('k',X.k);f('m',X.m);f('z',Math.max(1,S.dpr))}gl.disable(gl.BLEND);gl.drawArrays(gl.TRIANGLES,0,6);gl.enable(gl.BLEND)};
const COURSE={hold:e=>e<.12?.55+e*3.75:e>.9?.7:1,bell:e=>Math.pow(Math.sin(Math.PI*clamp(e,0,1)),.6),snap:e=>e<.72?1:.62};
const step=(n,o)=>{const d=M[n];return {n,d,ms:o.ms||rnd(d[2],d[3])*(o.len||1),u:0,s:rnd(0,49),K:o.k||1}};
S0.breaking=function(dt){const X=this.px;if(!X)return;const q=X.q[0];q.u+=dt;if(q.u>=q.ms){X.q.shift();if(!X.q.length){this.px=null;this.pf=setTimeout(()=>free(this),24000)}}};
const frame=S0.frame;S0.frame=function(t){if(this.px)this.breaking(Math.min(110,t-this.last));return frame.call(this,t)};
const draw=S0.draw;S0.draw=function(){const X=this.px,gl=this.gl;if(!X||!gl||this.lost||this.low)return draw.call(this);const q=X.q[0],K=target(this),P=prog(this,1),e=clamp(q.u/q.ms,0,1);gl.bindFramebuffer(gl.FRAMEBUFFER,K.t[0].f);draw.call(this);
  const Z={s:q.s,k:COURSE[q.d[1]](e)*Math.min(1,q.K),m:q.d[0],sd:X.sd};
  if(X.first){X.first=0;K.i=0;for(const n of [1,2]){gl.bindFramebuffer(gl.FRAMEBUFFER,K.t[n].f);pass(this,K,prog(this,0),K.t[0].t)}}
  const o=K.t[1+K.i],b=K.t[2-K.i];gl.bindFramebuffer(gl.FRAMEBUFFER,o.f);pass(this,K,P,K.t[0].t,b.t,Z);gl.bindFramebuffer(gl.FRAMEBUFFER,null);pass(this,K,prog(this,0),o.t);K.i^=1};
/* ---------- when it happens ---------- */
/* pauses by health, and how willing it is when there is a reason */
const GAP=[null,[30000,62000],[10000,23000],[1900,5600]],WILL=[0,.5,.8,1],REST=[0,9000,4200,900];
const LIKE={1:[['slice',4],['loss',3],['onebit',2],['circuit',1]],2:[['circuit',3],['slice',3],['loss',2],['onebit',2]],3:[['loss',4],['onebit',3],['circuit',2],['slice',2]]};
const act=()=>(MT.run&&MT.run.act)||1;let next=now()+16000,rest=0,last='';
const one=()=>{const L=(LIKE[act()]||LIKE[1]).filter(x=>x[0]!==last);let s=0;for(const x of L)s+=x[1];let r=Math.random()*s;for(const x of L)if((r-=x[1])<0)return last=x[0];return last=L[0][0]};
const SND={loss:{k:'drop'},slice:{k:'skip',len:.07,n:3,knock:0},circuit:{k:'screech'},onebit:{k:'crush'}};
/* o: n names one way (or a list), why: there is a reason (an ability, a heavy blow), must: a big moment that does not wait its turn, L: pretend this health */
MT.post=o=>{o=o||{};const S=MT.stage,L=o.L==null?MT.sick():o.L;if(!S||!S.gl||S.low||S.lost||S.px||S.hn||document.hidden||MT.quietEyes()||L<1)return 0;if(!o.must&&(o.why?now()<rest||Math.random()>WILL[L]:now()<next))return 0;
  const N=o.n?[].concat(o.n):L>=3&&Math.random()<.4?[one(),one()]:[one()],Q=N.map(n=>step(n,{ms:o.ms?o.ms/N.length:0,k:o.k||(L>=3?1:L===2?rnd(.8,1):rnd(.66,.92)),len:(N.length>1?.7:1)*(.85+.12*L)}));clearTimeout(S.pf);S.px={q:Q,first:1,sd:o.sd||MT.side()||[.5,1.08]};const ms=Q.reduce((a,x)=>a+x.ms,0);next=now()+ms+rnd(GAP[L][0],GAP[L][1]);rest=now()+ms+REST[L];
  if(!o.mute){const q=SND[N[0]];if(q&&MT.A.brk&&!MT.A.now/* the song does not stumble while somebody speaks */&&(o.why||o.must||Math.random()<.5))MT.A.brk({...q,...(q.k==='skip'?{}:{dur:Math.min(1.1,ms/1000)})},0);MT.A.fx('g_slip',{v:.26+.1*L,r:rnd(.85,1.2)})}return ms};
/* the shaders are made while nothing is going on, so the first break does not stutter */
setInterval(()=>{const S=MT.stage;if(!S||!S.gl||S.low||S.lost||document.hidden||MT.quietEyes())return;const K=S.pk||(S.pk={p:[],t:null}),i=[0,1].find(j=>!K.p[j]);if(i!=null){prog(S,i);return}const L=MT.sick();if(!MT.bt||L<1||MT.clearEyes())return;if(next-now()>GAP[L][1])next=now()+rnd(GAP[L][0],GAP[L][1]);if(now()>next)MT.post()},500);
})(typeof window!=='undefined'?window:globalThis);

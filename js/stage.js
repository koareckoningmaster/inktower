/* stage.js: draws the battlefield on the graphics card. Each figure is one picture on a soft mesh: it breathes, its cloth and
   ribbons move, it winds up, strikes, recoils and dissolves into ink. Also: living backgrounds, brush effects, ink drops. */
(function(R){
const MT=R.MT=R.MT||{};
const clamp=(v,a,b)=>v<a?a:v>b?b:v,lerp=(a,b,t)=>a+(b-a)*t;
const EASE={lin:t=>t,in2:t=>t*t,in3:t=>t*t*t,out2:t=>1-(1-t)*(1-t),out3:t=>1-Math.pow(1-t,3),out5:t=>1-Math.pow(1-t,5),io:t=>t<.5?2*t*t:1-Math.pow(-2*t+2,2)/2,back:t=>{const c=1.70158,k=c+1;return 1+k*Math.pow(t-1,3)+c*Math.pow(t-1,2)},spring:t=>1-Math.cos(t*Math.PI*3.2)*Math.pow(1-t,2.2)};
MT.EASE=EASE;
const NOISE=`float hs(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float ns(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(hs(i),hs(i+vec2(1,0)),f.x),mix(hs(i+vec2(0,1)),hs(i+vec2(1,1)),f.x),f.y);}
float fb(vec2 p){return ns(p)*.55+ns(p*2.03+7.1)*.3+ns(p*4.1+3.7)*.15;}`;
const SH={
/* figures */
unitV:`attribute vec2 p;uniform vec2 res,foot,size,sc,cam;uniform float fx,rot,bend,time,sway,ph,heave,flip,zoom;varying vec2 uv;
void main(){uv=p;float h=1.-p.y;vec2 q=vec2((p.x-fx)*size.x,(p.y-1.)*size.y)*sc;
q.y*=1.+heave*sin(time*1.7+ph)*smoothstep(.12,.95,h);q.x*=1.+heave*.55*sin(time*1.7+ph+.6)*smoothstep(.35,.7,h)*(1.-smoothstep(.75,1.,h));
q.x+=bend*size.y*h*h+sway*size.y*.011*sin(time*1.05+ph+h*1.4)*h*h;q.y+=abs(bend)*size.y*h*h*.22;
float c=cos(rot),s=sin(rot);q=vec2(c*q.x-s*q.y,s*q.x+c*q.y);vec2 w=foot+vec2(q.x*flip,q.y);w=(w-res*.5-cam)*zoom+res*.5;gl_Position=vec4(w.x/res.x*2.-1.,1.-w.y/res.y*2.,0,1);}`,
unitF:`precision highp float;uniform sampler2D tex,mask;uniform float time,ph,flut,flash,diss,al,gray,dark,ol,refl,wind,ar;uniform vec3 fc,oc,amb,dc;uniform vec2 tx;varying vec2 uv;
${NOISE}
void main(){float m=texture2D(mask,uv).r,a=time*1.55+ph;
vec2 d=vec2(sin(uv.y*13.+a*1.25)+.55*sin(uv.y*27.-a*2.05+uv.x*8.),.75*sin(uv.x*12.*ar-a*1.6)+.45*sin(uv.x*25.*ar+a*2.25+uv.y*6.));
vec2 u=uv+d*m*flut*vec2(.0085/ar,.0075);u.x+=wind*m*m*.05/ar;u.y+=abs(wind)*m*m*.012;
vec4 c=texture2D(tex,u);if(u.x<0.||u.x>1.||u.y<0.||u.y>1.)c=vec4(0.);
c.rgb*=mix(amb,vec3(1.),smoothstep(.25,.8,max(c.r,max(c.g,c.b))));
if(gray>0.){float g=dot(c.rgb,vec3(.3,.5,.2));c.rgb=mix(c.rgb,vec3(g)*.8,gray);}
c.rgb*=1.-dark;c.rgb*=1.-.62*smoothstep(.945,1.,uv.y);c.rgb=mix(c.rgb,fc*c.a,flash);
if(ol>0.){float o=0.;for(int i=0;i<12;i++){float t=float(i)*.5236;o=max(o,texture2D(tex,u+vec2(cos(t),sin(t))*tx*4.5).a);}float o2=0.;for(int i=0;i<12;i++){float t=float(i)*.5236+.26;o2=max(o2,texture2D(tex,u+vec2(cos(t),sin(t))*tx*10.).a);}
float e=max(o*(1.-c.a),o2*(1.-c.a)*.32)*ol;c=c+vec4(oc*e,e*.85);}
if(diss>0.){float n=fb(uv*vec2(7.*ar,9.))*.72+(1.-uv.y)*.28;float k=diss*1.25-.08,e=smoothstep(k,k+.035,n),b=1.-smoothstep(k+.03,k+.15,n);c.rgb=mix(c.rgb,dc*c.a,b*.9);c*=e;}
float f=refl>0.?refl*smoothstep(.35,1.,uv.y):1.;gl_FragColor=c*al*f;}`,
/* backgrounds: rippling floor, drifting fog, glowing reds */
bgV:`attribute vec2 p;varying vec2 q;void main(){q=p;gl_Position=vec4(p.x*2.-1.,1.-p.y*2.,0,1);}`,
bgF:`precision highp float;uniform sampler2D tex,tex2;uniform vec2 res,off,off2;uniform vec4 fit,fit2,flr;uniform float time,mixk,hor,rip,fog,glow,dim,vig,zoom;uniform vec3 fogc;uniform vec4 lite;varying vec2 q;
${NOISE}
vec3 pic(sampler2D t,vec4 f,vec2 o,vec2 p){vec2 u=(p-.5)/zoom+.5;float y=u.y;u=u*f.xy+f.zw+o;/* the ground is pulled up behind the fighters, so they stand well inside it */
if(flr.x>0.){u.x=((u.x-.5)*1.17)+.5;u.y=o.y+(y<flr.y?flr.x-(flr.y-y)*flr.z:flr.x+(y-flr.y)*flr.w);u=1.-abs(1.-abs(u));}float g=smoothstep(hor,1.,p.y);u.x+=sin(u.y*150.+time*1.5+sin(u.x*20.+time*.4)*2.)*.0011*g*rip;u.y+=sin(u.x*46.-time*1.1+u.y*70.)*.0009*g*rip;return texture2D(t,clamp(u,.002,.998)).rgb;}
void main(){vec3 c=pic(tex,fit,off,q);if(mixk>0.)c=mix(c,pic(tex2,fit2,off2,q),mixk);
float mx=max(c.r,max(c.g,c.b)),ch=mx-min(c.r,min(c.g,c.b));c+=c*(c/max(mx,.02))*smoothstep(.13,.42,ch)*glow*(.34+.26*sin(time*1.7+q.x*17.)+.16*sin(time*4.7+q.x*41.));
float a=res.x/res.y;float n=fb(vec2(q.x*a*1.7-time*.035,q.y*3.2+time*.012)),n2=fb(vec2(q.x*a*3.1+time*.05,q.y*5.+3.));float band=smoothstep(hor-.34,hor+.02,q.y)*(1.-smoothstep(hor+.05,hor+.34,q.y));
c=mix(c,fogc,clamp((n*.75+n2*.35-.32)*band*fog,0.,.75));if(lite.x>0.){/* a pool of light on the ground where they fight, and the dark in front where the cards are */
float gy=(q.y-lite.y)/lite.z;c*=1.+lite.x*exp(-gy*gy*(gy<0.?2.2:1.))*(1.-.5*pow(abs(q.x-.5)*2.,2.5));c*=1.-lite.w*smoothstep(lite.y+.05,1.,q.y);}
vec2 v=q-.5;v.x*=min(1.2,a*.62);c*=1.-vig*smoothstep(.28,.95,length(v)*1.25);c*=1.-dim;c+=(hs(q*res+fract(time)*61.)-.5)*.022;gl_FragColor=vec4(c,1.);}`,
/* brush effects cut from the effect sheets */
fxV:`attribute vec2 p;uniform vec2 res,pos,size,cam;uniform vec4 cell;uniform float rot,zoom,flip;varying vec2 uv,l;void main(){l=p;uv=cell.xy+p*cell.zw;vec2 q=(p-.5)*size;q.x*=flip;float c=cos(rot),s=sin(rot);q=vec2(c*q.x-s*q.y,s*q.x+c*q.y);vec2 w=(pos+q-res*.5-cam)*zoom+res*.5;gl_Position=vec4(w.x/res.x*2.-1.,1.-w.y/res.y*2.,0,1);}`,
fxF:`precision highp float;uniform sampler2D tex;uniform vec4 cell2;uniform float op,ero,rev,add,blend;uniform vec2 dir;uniform vec3 tint;varying vec2 uv,l;
void main(){vec3 c=texture2D(tex,uv).rgb;if(blend>0.)c=mix(c,texture2D(tex,cell2.xy+l*cell2.zw).rgb,blend);float a=max(c.r,max(c.g,c.b));float k=dot(l-.5,dir)+.5;float w=smoothstep(rev,rev-.16,k);float e=smoothstep(ero,ero+.22,a);
vec2 b=smoothstep(vec2(0.),vec2(.05),l)*smoothstep(vec2(0.),vec2(.05),1.-l);float f=op*w*e*b.x*b.y;vec3 o=c*tint;gl_FragColor=vec4(o*f,a*f*(1.-add));}`,
/* drops, sparks, paper scraps */
ptV:`attribute vec2 a,b;attribute vec4 c;attribute float k;uniform vec2 res,cam;uniform float zoom;varying vec2 l;varying vec4 col;varying float kd;void main(){l=b;col=c;kd=k;vec2 w=(a-res*.5-cam)*zoom+res*.5;gl_Position=vec4(w.x/res.x*2.-1.,1.-w.y/res.y*2.,0,1);}`,
ptF:`precision mediump float;varying vec2 l;varying vec4 col;varying float kd;void main(){float r=length(l),a;vec3 c=col.rgb;float ad=0.;
if(kd<.5){a=1.-smoothstep(.72,1.,r);c+=vec3(.5,.5,.52)*smoothstep(.45,.0,length(l-vec2(-.35,-.38)))*.6;}
else if(kd<1.5){a=(1.-smoothstep(0.,1.,r));a*=a;ad=1.;}
else if(kd<2.5){a=step(max(abs(l.x)*.92+abs(l.y)*.34,abs(l.y)*.95),.86);c*=.72+.4*step(l.x*.6+l.y,.1);}
else{a=(1.-smoothstep(.0,1.,abs(l.y)))*(1.-smoothstep(.35,1.,abs(l.x)));ad=.8;}
a*=col.a;gl_FragColor=vec4(c*a,a*(1.-ad));}`,
/* soft shadow on the ground */
shF:`precision mediump float;varying vec2 l;uniform float op;uniform vec3 lt;void main(){float r=length((l-.5)*2.);float a=(1.-smoothstep(.1,1.,r));a*=a;float k=max(lt.r,max(lt.g,lt.b));gl_FragColor=vec4(lt*a*op,k>0.?a*op*.12:a*op);}`};

class Stage{
  constructor(cv,base){this.cv=cv;this.base=base||'';this.tex={};this.units=[];this.fx=[];this.pt=[];this.tw=[];this.t=0;this.scale=1;this.freeze=0;this.cam={x:0,y:0,z:1,sh:0,sx:0,sy:0,px:0};this.bg={a:null,b:null,k:0,hor:.62,rip:1,fog:.5,glow:.5,dim:0,vig:.75,refl:.12,fogc:[.2,.17,.17],amb:[1,1,1]};this.W=1;this.H=1;this.dpr=1;this.air=null;this.on=true;this.fps=60;
    const o={alpha:false,antialias:false,depth:false,stencil:false,premultipliedAlpha:true,powerPreference:'high-performance',preserveDrawingBuffer:!!MT.SHOT};let gl=null;try{gl=cv.getContext('webgl',o)||cv.getContext('experimental-webgl',o)}catch(e){}this.gl=gl;if(gl){this.init();cv.addEventListener('webglcontextlost',e=>{e.preventDefault();this.lost=true});cv.addEventListener('webglcontextrestored',()=>{this.lost=false;this.init();for(const k in this.tex)this.upload(this.tex[k])})}else this.c2=cv.getContext('2d');
    this.last=performance.now();const loop=n=>{this.raf=requestAnimationFrame(loop);this.frame(n)};this.raf=requestAnimationFrame(loop)}
  init(){const gl=this.gl;const mk=(v,f)=>{const c=(t,s)=>{const x=gl.createShader(t);gl.shaderSource(x,s);gl.compileShader(x);if(!gl.getShaderParameter(x,gl.COMPILE_STATUS))console.error('shader',gl.getShaderInfoLog(x),s.slice(0,80));return x};const p=gl.createProgram();gl.attachShader(p,c(gl.VERTEX_SHADER,v));gl.attachShader(p,c(gl.FRAGMENT_SHADER,f));gl.linkProgram(p);const u={},n=gl.getProgramParameter(p,gl.ACTIVE_UNIFORMS);for(let i=0;i<n;i++){const a=gl.getActiveUniform(p,i);u[a.name]=gl.getUniformLocation(p,a.name)}const at={},m=gl.getProgramParameter(p,gl.ACTIVE_ATTRIBUTES);for(let i=0;i<m;i++){const a=gl.getActiveAttrib(p,i);at[a.name]=gl.getAttribLocation(p,a.name)}return {p,u,at}};
    this.pU=mk(SH.unitV,SH.unitF);this.pB=mk(SH.bgV,SH.bgF);this.pF=mk(SH.fxV,SH.fxF);this.pP=mk(SH.ptV,SH.ptF);this.pS=mk(SH.fxV,SH.shF);
    const NX=8,NY=14,v=[];for(let y=0;y<NY;y++)for(let x=0;x<NX;x++){const a=x/NX,b=(x+1)/NX,c=y/NY,d=(y+1)/NY;v.push(a,c,b,c,a,d,a,d,b,c,b,d)}this.nU=v.length/2;this.bU=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,this.bU);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(v),gl.STATIC_DRAW);
    this.bQ=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,this.bQ);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([0,0,1,0,0,1,0,1,1,0,1,1]),gl.STATIC_DRAW);this.bP=gl.createBuffer();this.pd=new Float32Array(900*6*9);
    gl.enable(gl.BLEND);gl.blendFunc(gl.ONE,gl.ONE_MINUS_SRC_ALPHA);gl.disable(gl.DEPTH_TEST);this.white=this.mkTex(new Uint8Array([0,0,0,255]))}
  mkTex(px){const gl=this.gl,t=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,t);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,1,1,0,gl.RGBA,gl.UNSIGNED_BYTE,px);return t}
  /* pictures load once and stay; premultiplied so edges stay clean */
  load(url){let T=this.tex[url];if(T)return T.p;T=this.tex[url]={url};T.p=new Promise(ok=>{const im=new Image();im.decoding='async';im.onload=()=>{T.im=im;T.w=im.naturalWidth;T.h=im.naturalHeight;const go=()=>{this.upload(T);ok(T)};im.decode?im.decode().then(go,go):go()};im.onerror=()=>{T.bad=1;ok(T)};im.src=url.startsWith('data:')?url:this.base+url});return T.p}
  upload(T){const gl=this.gl;if(!gl||!T.im)return;T.t=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,T.t);gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL,true);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,T.im);for(const p of [gl.TEXTURE_WRAP_S,gl.TEXTURE_WRAP_T])gl.texParameteri(gl.TEXTURE_2D,p,gl.CLAMP_TO_EDGE);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MAG_FILTER,gl.LINEAR)}
  free(url){const T=this.tex[url];if(!T)return;if(T.t&&this.gl)this.gl.deleteTexture(T.t);delete this.tex[url]}
  size(w,h){this.W=w;this.H=h;let d=Math.min(2,R.devicePixelRatio||1);const cap=this.low?1.1e6:2.7e6;if(w*h*d*d>cap)d=Math.sqrt(cap/(w*h));this.dpr=d;this.cv.width=Math.round(w*d);this.cv.height=Math.round(h*d);if(this.gl)this.gl.viewport(0,0,this.cv.width,this.cv.height)}
  /* ---------- time ---------- */
  to(o,p,ms,ease,wait){return new Promise(ok=>{const f={};for(const k in p)f[k]=o[k]==null?0:o[k];for(const w of this.tw)if(w.o===o)for(const k in p)delete w.p[k];this.tw.push({o,p:{...p},f,t:-(wait||0),d:Math.max(1,ms),e:EASE[ease]||ease||EASE.out3,ok})})}
  wait(ms){return this.to({},{x:1},ms,'lin')}
  stop(ms){this.freeze=Math.max(this.freeze,ms)}
  shake(n){this.cam.sh=Math.min(34,this.cam.sh+n*(this.calm?.15:1))}
  punch(z,ms){this.cam.z=1+(this.calm?z*.3:z);this.to(this.cam,{z:1},ms||320,'out3')}
  frame(now){let dt=Math.min(60,now-this.last);this.last=now;this.fps+=(1000/Math.max(1,dt)-this.fps)*.04;if(!this.on||this.lost)return;const real=dt;if(this.freeze>0){this.freeze-=dt;dt=0}dt*=this.scale;this.t+=dt/1000;
    for(let i=0;i<this.tw.length;i++){const w=this.tw[i];w.t+=dt;if(w.t<0)continue;if(!w.s){w.s=1;for(const k in w.p)w.f[k]=w.o[k]==null?0:w.o[k]}const u=Math.min(1,w.t/w.d),v=w.e(u);for(const k in w.p)w.o[k]=lerp(w.f[k],w.p[k],v);if(u>=1){this.tw.splice(i--,1);w.ok()}}
    const c=this.cam;if(c.sh>.2){c.sh*=Math.pow(.0022,real/1000);const a=this.t*83+now*.09;c.sx=Math.sin(a*1.3)*c.sh+Math.sin(a*2.9)*c.sh*.4;c.sy=Math.cos(a*1.7)*c.sh*.75}else{c.sh=c.sx=c.sy=0}
    if(this.air)this.breathe(dt/1000);this.move(dt/1000);for(const u of this.units){if(u.fl){u.fl=Math.max(0,u.fl-real*this.scale/95);u.flash=u.fl>.62?.8:u.fl*1.29}else if(u.flq){u.flash=0;u.flq=0}u.tick(dt/1000)}if(this.gl)this.draw();else this.draw2()}
  /* ---------- particles ---------- */
  move(dt){const P=this.pt;for(let i=P.length-1;i>=0;i--){const p=P[i];p.l-=dt;if(p.l<=0){P[i]=P[P.length-1];P.pop();continue}p.vy+=p.g*dt;const dr=Math.pow(p.dr,dt*60);p.vx*=dr;p.vy*=dr;p.x+=p.vx*dt+(p.wv?Math.sin(this.t*p.wv+p.x*.02)*p.wa*dt:0);p.y+=p.vy*dt;p.r+=p.vr*dt;if(p.fl&&p.y>p.fl){p.y=p.fl;p.vy*=-.18;p.vx*=.5;p.vr*=.4}}
    for(let i=this.fx.length-1;i>=0;i--){const f=this.fx[i];f.t+=dt*1000;if(f.t>=f.d){this.fx.splice(i,1);if(f.ok)f.ok()}}}
  add(p){if(this.pt.length>(this.low?260:820))return;this.pt.push({x:0,y:0,vx:0,vy:0,g:0,dr:1,r:0,vr:0,s:4,l:1,m:1,k:0,c:[.05,.045,.05],a:1,...p,m:p.l||1})}
  ink(x,y,n,o){o=o||{};for(let i=0;i<n;i++){const a=(o.a==null?-Math.PI/2:o.a)+(Math.random()-.5)*(o.sp||Math.PI*2),v=(o.v||420)*(.25+Math.random());const red=Math.random()<(o.red==null?.3:o.red);this.add({x:x+(Math.random()-.5)*(o.w||20),y:y+(Math.random()-.5)*(o.h||20),vx:Math.cos(a)*v,vy:Math.sin(a)*v,g:o.g==null?1300:o.g,dr:.985,s:(o.s||7)*(.35+Math.random()*1.1),l:.35+Math.random()*.6,c:red?(o.c||[.62,.06,.1]):[.035,.03,.035],fl:o.fl})}}
  sparks(x,y,n,o){o=o||{};for(let i=0;i<n;i++){const a=(o.a==null?0:o.a)+(Math.random()-.5)*(o.sp||6.28),v=(o.v||520)*(.3+Math.random());this.add({x,y,vx:Math.cos(a)*v,vy:Math.sin(a)*v,g:300,dr:.93,k:3,r:a,s:(o.s||10)*(.5+Math.random()),l:.16+Math.random()*.26,c:o.c||[1,.93,.84],dirr:1})}}
  paper(x,y,n,o){o=o||{};for(let i=0;i<n;i++){const a=Math.random()*6.28,v=(o.v||300)*(.3+Math.random());const g=.55+Math.random()*.38;this.add({x:x+(Math.random()-.5)*(o.w||30),y:y+(Math.random()-.5)*(o.h||30),vx:Math.cos(a)*v,vy:Math.sin(a)*v-120,g:260,dr:.955,k:2,r:a,vr:(Math.random()-.5)*14,s:(o.s||9)*(.4+Math.random()),l:.7+Math.random()*.9,c:o.c||[g,g*.95,g*.88],wv:3,wa:60})}}
  glow(x,y,n,o){o=o||{};for(let i=0;i<n;i++)this.add({x:x+(Math.random()-.5)*(o.w||60),y:y+(Math.random()-.5)*(o.h||60),vx:(Math.random()-.5)*(o.vx||40),vy:-(o.v||90)*(.4+Math.random()),g:0,dr:.985,k:1,s:(o.s||9)*(.4+Math.random()),l:.6+Math.random()*.9,c:o.c||[1,.86,.66],a:o.a||.9,wv:4,wa:30})}
  breathe(dt){const A=this.air;A.t=(A.t||0)+dt;while(A.t>1/A.n){A.t-=1/A.n;const side=Math.random()*this.W*1.2-this.W*.1;if(A.k==='paper'){const g=.4+Math.random()*.3;this.add({x:-20,y:Math.random()*this.H*.75,vx:60+Math.random()*90,vy:-8+Math.random()*30,g:2,k:2,r:Math.random()*6,vr:(Math.random()-.5)*3,s:3+Math.random()*6,l:9,c:[g,g*.95,g*.9],a:.55,wv:1.3,wa:40})}
      else if(A.k==='ember')this.add({x:side,y:this.H*(.55+Math.random()*.4),vx:(Math.random()-.5)*30,vy:-26-Math.random()*50,k:1,s:2+Math.random()*3,l:3+Math.random()*2,c:A.c||[1,.5,.16],a:.7,wv:2,wa:26});
      else if(A.k==='mote')this.add({x:side,y:this.H*(.3+Math.random()*.6),vx:(Math.random()-.5)*18,vy:-6-Math.random()*14,k:1,s:2+Math.random()*3.4,l:4+Math.random()*3,c:A.c||[.4,.9,1],a:.55,wv:1.4,wa:22});
      else if(A.k==='rain')this.add({x:side*1.1,y:-20,vx:-90,vy:900+Math.random()*300,g:0,k:3,s:5+Math.random()*7,l:1.1,c:A.c||[.34,.46,.52],a:.32});
      else if(A.k==='rise')this.add({x:side,y:this.H*(.75+Math.random()*.25),vx:0,vy:-60-Math.random()*90,k:0,s:1.5+Math.random()*3,l:4,c:[.03,.02,.03],a:.85})}}
  /* ---------- brush effects ---------- */
  sheet(name){return 'img/ui/'+name+'.webp'}
  brush(name,cell,x,y,w,o){o=o||{};const url=this.sheet(name);this.load(url);return new Promise(ok=>{this.fx.push({url,cell,x,y,w,h:o.h||w,rot:o.rot||0,flip:o.flip?-1:1,t:-(o.wait||0),d:o.ms||320,grow:o.grow==null?.18:o.grow,rev:o.rev,op:o.op==null?1:o.op,tint:o.tint||[1,1,1],add:o.add==null?.55:o.add,ero:o.ero==null?1:o.ero,frames:o.frames||0,dir:o.dir||[.7,.7],cols:o.cols||3,rows:o.rows||2,under:o.under,ok})})}
  /* a six-frame strip if it has been drawn, otherwise the single still */
  strip(name,x,y,w,o){/* a wet black stroke lies under every blow, so it reads against skin, cloth and paper alike */if(o&&o.edge){const {edge,...q}=o;this.strip(name,x,y,w*1.13,{...q,tint:[.03,.02,.03],add:0,op:.92,ms:(o.ms||320)*1.12});return this.strip(name,x,y,w,q)}if(MT.HAS&&MT.HAS[name])return this.brush(name,0,x,y,w,{...o,frames:6,grow:0,ero:0});const f={fx_cut:['fx_slash',0],fx_claw:['fx_slash',2],fx_thrust:['fx_slash',4],fx_burst:['fx_ink',0],fx_break:['fx_ink',3],fx_guard:['fx_ink',5],fx_soak:['fx_ink',2],fx_fire:['fx_ink',4],fx_paper:['fx_ink',3],fx_heal:['fx_ink',4],fx_curse:['fx_slash',5],fx_stamp:['fx_ink',1]}[name];return this.brush(f[0],f[1],x,y,w,o)}
  /* ---------- background ---------- */
  async scene(name,o,ms){const url='img/bg/'+name+'.webp';await this.load(url);const B=this.bg;const first=!B.a;if(first||!ms){B.a=url;B.b=null;B.k=0}else{B.b=url;B.k=0;this.to(B,{k:1},ms,'io').then(()=>{if(B.b===url){B.a=url;B.b=null;B.k=0}})}Object.assign(B,o||{})}
  fit(T){const a=this.W/this.H,b=T.w/T.h,B=this.bg;const fx=B.fx==null?.5:B.fx,fy=B.fy==null?.6:B.fy;return a>b?[1,b/a,0,(1-b/a)*fy]:[a/b,1,(1-a/b)*fx,0]}
  /* ---------- figures ---------- */
  unit(o){const u=new Unit(this,o);this.units.push(u);return u}
  clear(){this.units=[];this.fx=[];this.pt=[]}
  draw(){const gl=this.gl,B=this.bg,c=this.cam;const cam=[c.x+c.sx,c.y+c.sy];
    const A=this.tex[B.a];gl.useProgram(this.pB.p);const u=this.pB.u;gl.bindBuffer(gl.ARRAY_BUFFER,this.bQ);gl.enableVertexAttribArray(0);gl.bindAttribLocation;this.at(this.pB.at.p,2,0,0);
    if(A&&A.t){const b=B.b&&this.tex[B.b];gl.activeTexture(gl.TEXTURE1);gl.bindTexture(gl.TEXTURE_2D,(b&&b.t)||A.t);gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,A.t);gl.uniform1i(u.tex,0);gl.uniform1i(u.tex2,1);gl.uniform2f(u.res,this.W,this.H);const px=(c.px*.006+cam[0]/this.W*.45),py=cam[1]/this.H*.45;gl.uniform2f(u.off,px,py);gl.uniform2f(u.off2,px,py);gl.uniform4fv(u.fit,this.fit(A));gl.uniform4fv(u.fit2,this.fit(b&&b.t?b:A));const s0=B.s0||.53,fy=this.fit(A)[1];if(B.flo){const k=fy*1.17;gl.uniform4f(u.flr,B.flo,s0,k,k/(B.stretch||1.22));gl.uniform4f(u.lite,B.lit||.35,B.feet||.64,.12,.6)}else{gl.uniform4f(u.flr,0,0,0,0);gl.uniform4f(u.lite,0,0,1,0)}gl.uniform1f(u.time,this.t);gl.uniform1f(u.mixk,b&&b.t?B.k:0);gl.uniform1f(u.hor,B.flo?s0:B.hor);gl.uniform1f(u.rip,B.rip);gl.uniform1f(u.fog,B.fog);gl.uniform1f(u.glow,B.glow);gl.uniform1f(u.dim,B.dim);gl.uniform1f(u.vig,B.vig);gl.uniform1f(u.zoom,1.03*(1+(c.z-1)*.6));gl.uniform3fv(u.fogc,B.fogc);gl.disable(gl.BLEND);gl.drawArrays(gl.TRIANGLES,0,6);gl.enable(gl.BLEND)}else{gl.clearColor(.03,.027,.03,1);gl.clear(gl.COLOR_BUFFER_BIT)}
    const L=this.units.filter(x=>x.vis&&x.al>.004).sort((a,b)=>a.z-b.z);
    /* reflections and shadows first */
    if(B.refl>0&&!this.low)for(const x of L)if(!x.air)this.drawUnit(x,cam,1);
    gl.useProgram(this.pS.p);gl.bindBuffer(gl.ARRAY_BUFFER,this.bQ);this.at(this.pS.at.p,2,0,0);const s=this.pS.u;gl.uniform2f(s.res,this.W,this.H);gl.uniform2f(s.cam,cam[0],cam[1]);gl.uniform1f(s.zoom,c.z);gl.uniform4f(s.cell,0,0,1,1);gl.uniform1f(s.rot,0);gl.uniform1f(s.flip,1);
    /* a soft pool of its own color behind each figure lifts it off the dark */
    if(!this.low)for(const x of L){const m=x.dim(x.base),t=x.tone;gl.uniform3f(s.lt,t[0]*.5+.12,t[1]*.5+.12,t[2]*.5+.12);gl.uniform2f(s.pos,x.x+x.ox*.8,x.y-m.h*.5+x.oy*.8);gl.uniform2f(s.size,Math.min(m.w,m.h*1.3)*1.75,m.h*1.5);gl.uniform1f(s.op,x.halo*x.al*(1-x.diss)*(.9+.1*Math.sin(this.t*1.3+x.ph)));gl.drawArrays(gl.TRIANGLES,0,6)}gl.uniform3f(s.lt,0,0,0);
    for(const x of L){const w=x.shw*x.sx;gl.uniform2f(s.pos,x.x+x.ox,x.y-this.H*.004);gl.uniform2f(s.size,w*1.12,w*.24);const lift=(1-clamp(-x.oy/260,0,.8))*x.al*(1-x.diss);gl.uniform1f(s.op,(x.air?.5:.78)*lift);gl.drawArrays(gl.TRIANGLES,0,6);if(!x.air){gl.uniform2f(s.pos,x.x+x.ox,x.y-this.H*.0065);gl.uniform2f(s.size,w*.74,w*.095);gl.uniform1f(s.op,.95*lift);gl.drawArrays(gl.TRIANGLES,0,6);gl.drawArrays(gl.TRIANGLES,0,6)}}
    this.drawFx(cam,1);for(const x of L){for(const g of x.trail)this.drawUnit(x,cam,0,g);this.drawUnit(x,cam,0)}
    this.drawFx(cam,0);this.drawPt(cam)}
  at(loc,n,st,of){const gl=this.gl;if(loc<0||loc==null)return;gl.enableVertexAttribArray(loc);gl.vertexAttribPointer(loc,n,gl.FLOAT,false,st,of)}
  drawUnit(x,cam,refl,g){const gl=this.gl,P=this.pU,u=P.u;const T=this.tex[(g&&g.tex)||x.tex];if(!T||!T.t)return;const M=this.tex['mask:'+((g&&g.name)||x.name)];const m=x.dim((g&&g.name)||x.name);gl.useProgram(P.p);gl.bindBuffer(gl.ARRAY_BUFFER,this.bU);this.at(P.at.p,2,0,0);
    gl.activeTexture(gl.TEXTURE1);gl.bindTexture(gl.TEXTURE_2D,M&&M.t?M.t:this.white);gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,T.t);gl.uniform1i(u.tex,0);gl.uniform1i(u.mask,1);gl.uniform2f(u.res,this.W,this.H);gl.uniform2f(u.cam,cam[0],cam[1]);gl.uniform1f(u.zoom,this.cam.z);
    const q=g||x,bob=x.bobv;gl.uniform2f(u.foot,q.x+q.ox,(refl?x.y+(-x.oy-bob)*.5-m.pb:q.y+q.oy+bob+m.pb));gl.uniform2f(u.size,m.w,m.h);gl.uniform1f(u.fx,m.fx);gl.uniform2f(u.sc,q.sx,refl?-q.sy*.82:q.sy);gl.uniform1f(u.rot,refl?-q.rot:q.rot);gl.uniform1f(u.bend,q.bend);gl.uniform1f(u.time,this.t*x.sp);gl.uniform1f(u.ph,x.ph);gl.uniform1f(u.sway,x.sway*x.live);gl.uniform1f(u.heave,x.heave*x.live);gl.uniform1f(u.flip,x.flip?-1:1);
    gl.uniform1f(u.flut,x.flut*x.live);gl.uniform1f(u.wind,q.wind||0);gl.uniform1f(u.ar,m.w/m.h);gl.uniform2f(u.tx,1/m.w,1/m.h);gl.uniform1f(u.flash,g?.85:x.flash);const fc=g?g.c:x.fc;gl.uniform3f(u.fc,fc[0],fc[1],fc[2]);gl.uniform1f(u.diss,x.diss);gl.uniform1f(u.al,x.al*(g?g.a:1));gl.uniform1f(u.gray,x.gray);gl.uniform1f(u.dark,x.dark);gl.uniform1f(u.ol,refl||g?0:x.ol);gl.uniform3f(u.oc,x.oc[0],x.oc[1],x.oc[2]);gl.uniform1f(u.refl,refl?this.bg.refl:0);gl.uniform3fv(u.amb,this.bg.amb);gl.uniform3f(u.dc,x.tone[0]*.55+.05,x.tone[1]*.55+.03,x.tone[2]*.55+.04);gl.drawArrays(gl.TRIANGLES,0,this.nU)}
  drawFx(cam,under){const gl=this.gl,P=this.pF,u=P.u;let on=0;for(const f of this.fx){if(!!f.under!==!!under||f.t<0)continue;const T=this.tex[f.url];if(!T||!T.t)continue;if(!on){on=1;gl.useProgram(P.p);gl.bindBuffer(gl.ARRAY_BUFFER,this.bQ);this.at(P.at.p,2,0,0);gl.uniform2f(u.res,this.W,this.H);gl.uniform2f(u.cam,cam[0],cam[1]);gl.uniform1f(u.zoom,this.cam.z);gl.uniform1i(u.tex,0);gl.activeTexture(gl.TEXTURE0)}
      gl.bindTexture(gl.TEXTURE_2D,T.t);const k=f.t/f.d,cw=1/f.cols,ch=1/f.rows,cell=n=>[(n%f.cols)*cw+.004,Math.floor(n/f.cols)*ch+.006,cw-.008,ch-.012];let c=f.cell,bl=0,c2=c;if(f.frames){const q=k*(f.frames-.001);c=Math.floor(q);c2=Math.min(f.frames-1,c+1);bl=clamp((q-c-.55)/.45,0,1)}
      gl.uniform4fv(u.cell,cell(c));gl.uniform4fv(u.cell2,cell(c2));gl.uniform1f(u.blend,bl);const gr=1+f.grow*EASE.out3(k);gl.uniform2f(u.pos,f.x,f.y);gl.uniform2f(u.size,f.w*gr,f.h*gr);gl.uniform1f(u.rot,f.rot);gl.uniform1f(u.flip,f.flip);gl.uniform1f(u.rev,f.rev?clamp(k/f.rev,0,1)*1.3+.02:2);gl.uniform2f(u.dir,f.dir[0],f.dir[1]);const e=clamp((k-.35)/.65,0,1);gl.uniform1f(u.ero,f.frames?0:e*.8*f.ero);gl.uniform1f(u.op,f.op*(f.frames?1-clamp((k-.86)/.14,0,1):1-e*e));gl.uniform3fv(u.tint,f.tint);gl.uniform1f(u.add,f.add);gl.drawArrays(gl.TRIANGLES,0,6)}}
  drawPt(cam){const gl=this.gl,P=this.pt;if(!P.length)return;const D=this.pd;let n=0;const Q=[-1,-1,1,-1,-1,1,-1,1,1,-1,1,1];for(const p of P){if(n>=900)break;const f=clamp(p.l/p.m*2.2,0,1),s=p.s*(p.k===0?.55+.45*f:1);let sx=s,sy=s,r=p.r;if(p.k===3){r=Math.atan2(p.vy,p.vx);sx=s*2.6;sy=s*.22}else if(p.k===2)sy=s*(.55+.4*Math.sin(p.r*1.7));else if(p.k===0){const v=Math.hypot(p.vx,p.vy);r=Math.atan2(p.vy,p.vx);sx=s*(1+Math.min(1.6,v/520));sy=s/(1+Math.min(.6,v/1100))}
      const c=Math.cos(r),z=Math.sin(r);for(let i=0;i<6;i++){const a=Q[i*2],b=Q[i*2+1],o=(n*6+i)*9;D[o]=p.x+(a*sx*c-b*sy*z);D[o+1]=p.y+(a*sx*z+b*sy*c);D[o+2]=a;D[o+3]=b;D[o+4]=p.c[0];D[o+5]=p.c[1];D[o+6]=p.c[2];D[o+7]=p.a*f;D[o+8]=p.k}n++}
    gl.useProgram(this.pP.p);const u=this.pP.u,a=this.pP.at;gl.uniform2f(u.res,this.W,this.H);gl.uniform2f(u.cam,cam[0],cam[1]);gl.uniform1f(u.zoom,this.cam.z);gl.bindBuffer(gl.ARRAY_BUFFER,this.bP);gl.bufferData(gl.ARRAY_BUFFER,D.subarray(0,n*54),gl.DYNAMIC_DRAW);this.at(a.a,2,36,0);this.at(a.b,2,36,8);this.at(a.c,4,36,16);this.at(a.k,1,36,32);gl.drawArrays(gl.TRIANGLES,0,n*6);for(const k of [a.a,a.b,a.c,a.k])if(k>0)gl.disableVertexAttribArray(k)}
  /* plain drawing for a browser without WebGL */
  draw2(){const c=this.c2,B=this.bg,d=this.dpr;if(!c)return;c.setTransform(d,0,0,d,0,0);c.fillStyle='#0b0a0b';c.fillRect(0,0,this.W,this.H);const A=this.tex[B.b&&B.k>.5?B.b:B.a];if(A&&A.im){const f=this.fit(A);c.drawImage(A.im,f[2]*A.w,f[3]*A.h,f[0]*A.w,f[1]*A.h,0,0,this.W,this.H)}c.fillStyle=`rgba(8,6,7,${.25+B.dim*.75})`;c.fillRect(0,0,this.W,this.H);
    for(const x of this.units){const T=this.tex[x.tex];if(!x.vis||!T||!T.im)continue;const m=x.dim(x.name);c.save();c.globalAlpha=x.al*(1-x.diss);c.translate(x.x+x.ox+this.cam.sx,x.y+x.oy+x.bobv+this.cam.sy);c.rotate(x.rot);c.transform(x.flip?-1:1,0,-x.bend,1,0,0);c.scale(x.sx,x.sy);c.drawImage(T.im,-m.fx*m.w,-m.h,m.w,m.h);c.restore()}
    c.globalAlpha=1;for(const p of this.pt){c.fillStyle=`rgba(${p.c.map(v=>Math.round(v*255)).join()},${p.a*clamp(p.l/p.m*2,0,1)})`;c.fillRect(p.x-p.s/2,p.y-p.s/2,p.s,p.s)}}
}

/* how each kind of body moves when it is just standing there */
const LIFE={human:{heave:.011,sway:.8,flut:1,sp:1,bob:0},ghost:{heave:.008,sway:1.25,flut:1.5,sp:.85,bob:9,air:1},flame:{heave:.045,sway:2.2,flut:2.4,sp:1.9,bob:16,air:1},beast:{heave:.017,sway:.35,flut:1,sp:.9,bob:0},wood:{heave:.002,sway:.4,flut:.9,sp:.6,bob:0},shade:{heave:.026,sway:1.9,flut:2.1,sp:.7,bob:4},big:{heave:.014,sway:.6,flut:1.15,sp:.72,bob:0}};
const KIND={en_egg:'ghost',en_wisp:'flame',en_water:'shade',en_post:'wood',en_scare:'wood',en_dark:'shade',en_tigerghost:'ghost',en_historian:'ghost',en_lady:'ghost',el_dog:'beast',en_haetae:'beast',el_yeongno:'beast',el_bulgasari:'big',el_gangcheori:'beast',boss_jangsanbeom:'big',boss_imugi:'big',boss_mukwang:'big',boss_jeongisu:'ghost',el_wrestler:'big',el_exec:'big'};
/* poses drawn on another canvas are not always the same size: these bring them back to the body size of the standing picture */
MT.POSE=MT.POSE||{hero_attack:1.24,hero_guard:1.14};
class Unit{
  constructor(S,o){this.S=S;Object.assign(this,{x:0,y:0,ox:0,oy:0,sx:1,sy:1,rot:0,bend:0,wind:0,al:1,diss:0,flash:0,fc:[1,.96,.9],gray:0,dark:0,ol:0,oc:[.85,.1,.12],flip:false,z:0,vis:true,h:300,live:1,bobv:0,trail:[],halo:.42,ph:Math.random()*6.28},o);this.tone=(MT.TONE&&MT.TONE[o.name])||[.95,.16,.2];const k=LIFE[KIND[o.name]||'human'];Object.assign(this,{heave:k.heave,sway:k.sway,flut:k.flut,sp:k.sp,bob:k.bob,air:k.air,base:o.name});this.set(o.name)}
  static urls(n){return 'img/u/'+n+'.webp'}
  async set(name){const U=MT.UNITS||{};if(!U[name])return false;const url=Unit.urls(name);if(MT.MASKS&&MT.MASKS[name]&&!this.S.tex['mask:'+name]){const T=this.S.tex['mask:'+name]={url};const im=new Image();im.onload=()=>{T.im=im;this.S.upload(T)};im.src='data:image/png;base64,'+MT.MASKS[name]}await this.S.load(url);this.name=name;this.tex=url;const d=this.dim(name);this.shw=Math.min(d.w*.8,d.h*1.15)*.92;return true}
  /* size on screen of any pose, keeping the body the same size */
  dim(name){const U=MT.UNITS,b=U[this.base],m=U[name]||b;const k=this.h/(b[1]/b[4])*(MT.POSE[name]||1);return {w:m[0]/m[4]*k,h:m[1]/m[4]*k,fx:m[2]/m[0],pb:Math.max(0,(m[3]||0)-1)/m[4]*k}}
  has(p){return !!(MT.UNITS&&MT.UNITS[this.base.replace('_idle','')+'_'+p])}
  pose(p){const n=p?this.base.replace('_idle','')+'_'+p:this.stand||this.base;if(p&&!(MT.UNITS||{})[n])return false;const T=this.S.tex[Unit.urls(n)];if(T&&T.im){this.name=n;this.tex=Unit.urls(n)}else this.set(n);return true}
  preload(){for(const p of ['attack','cast','rage','guard','windup','throw','spin','ink','dodge','hurt','focus','down']){const n=this.base.replace('_idle','')+'_'+p;if((MT.UNITS||{})[n])this.S.load(Unit.urls(n)).then(()=>{if(MT.MASKS[n]&&!this.S.tex['mask:'+n]){const T=this.S.tex['mask:'+n]={};const im=new Image();im.onload=()=>{T.im=im;this.S.upload(T)};im.src='data:image/png;base64,'+MT.MASKS[n]}})}}
  tick(dt){this.bobv=this.bob?Math.sin(this.S.t*1.3*this.sp+this.ph)*this.bob*this.live*(this.h/320):0;this.wind+=(0-this.wind)*Math.min(1,dt*5);for(let i=this.trail.length-1;i>=0;i--){const g=this.trail[i];g.a-=dt*g.f;if(g.a<=0)this.trail.splice(i,1)}
    if(this.streak){this.stT=(this.stT||0)+dt;if(this.stT>.022){this.stT=0;this.ghost(.34,3.4)}}}
  ghost(a,f,c){if(this.S.low||this.trail.length>7)return;this.trail.push({x:this.x,y:this.y,ox:this.ox,oy:this.oy+this.bobv,sx:this.sx,sy:this.sy,rot:this.rot,bend:this.bend,wind:this.wind,tex:this.tex,name:this.name,a,f,c:c||this.tone.map(v=>v*.42+.02)})}
  get dir(){return this.flip?-1:1}
  /* where hits land, where words float */
  mid(){const d=this.dim(this.base);return {x:this.x+this.ox*.5,y:this.y-d.h*.52,w:d.w,h:d.h}}
  /* face: +1 looks right, -1 looks left */
  async windup(face,ms,big){const S=this.S,k=big||1;this.pose('windup');this.wind=-face*.6;await S.to(this,{ox:-face*26*k,bend:-face*.055*k,sx:1.045,sy:.94,rot:-face*.018*k},ms||130,'out3')}
  async lunge(face,dist,ms,pose){const S=this.S;this.pose(pose||'attack');this.wind=-face*2.4;this.streak=1;await S.to(this,{ox:face*dist,bend:face*.05,sx:1.06,sy:.965,rot:face*.03},ms||85,'in2');this.streak=0}
  async settle(ms){const S=this.S;this.wind*=-.7;const w=S.to(this,{ox:0,oy:0,bend:0,rot:0,sx:1,sy:1},ms||300,'out3');S.wait((ms||300)*.42).then(()=>{if(!this.dead)this.pose('')});await w}
  hurt(face,k){const S=this.S;k=clamp(k||1,.5,2.2);this.fc=[1,.96,.9];this.fl=1;this.flq=1;if(this.has('hurt'))this.pose('hurt');this.wind=face*1.8;this.ox+=face*(16+18*k);this.bend+=face*.035*k;this.rot+=face*.02*k;this.sx=.965;this.sy=1.025;S.to(this,{ox:0,bend:0,rot:0,sx:1,sy:1},330+90*k,'out5');if(this.has('hurt'))S.wait(250).then(()=>{if(!this.dead&&this.name.endsWith('_hurt'))this.pose('')})}
  async block(face){const S=this.S;if(this.has('guard'))this.pose('guard');this.ox-=face*9;this.sx=1.03;this.sy=.975;S.to(this,{ox:0,sx:1,sy:1},300,'back');S.wait(420).then(()=>{if(!this.dead&&this.name.endsWith('_guard'))this.pose('')})}
  async cast(ms,pose){const S=this.S;const p=this.pose(pose||'cast');this.wind=1;await S.to(this,{sy:1.045,sx:.975,oy:-7},(ms||340)*.45,'out3');S.to(this,{sy:1,sx:1,oy:0},(ms||340)*.55,'io').then(()=>{if(p&&!this.dead)this.pose('')})}
  async die(face){const S=this.S,m=this.mid();this.dead=1;this.pose('hurt');this.live=.4;this.fc=[1,.95,.9];this.flash=1;S.to(this,{flash:0},260);S.to(this,{bend:face*.16,ox:face*34,sy:.95},900,'out3');for(let i=0;i<9;i++)S.wait(i*85).then(()=>{const a=1-i/9;S.ink(m.x+(Math.random()-.5)*m.w*.6,this.y-m.h*(a*.85+.08),7,{v:210,g:-120,w:m.w*.4,h:30,s:8,red:.4,c:this.tone.map(v=>v*.7)});if(i%2)S.paper(m.x,this.y-m.h*a*.8,3,{v:180,w:m.w*.5})});await S.to(this,{diss:1},960,'lin');this.vis=false}
}
MT.Stage=Stage;MT.Unit=Unit;
})(typeof window!=='undefined'?window:globalThis);

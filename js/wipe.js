/* wipe.js: how one place gives way to the next. The old view is covered, the next place is built behind the cover, then it opens.
   Every kind of place has its own ways, and the same way never comes twice in a row. Painted pieces: img/ui/tr_*.webp. */
(function(R){
const MT=R.MT,{$,el}=MT;
const clamp=(v,a,b)=>v<a?a:v>b?b:v,wait=t=>new Promise(r=>setTimeout(r,t));
const HD=`precision highp float;varying vec2 q;uniform vec2 res,c;uniform float t,e,dir,sd,T;uniform vec3 tint;uniform sampler2D tx,nz;
const vec3 INK=vec3(.030,.025,.028),IVO=vec3(.93,.87,.77);
vec4 N(vec2 u){return texture2D(nz,u);}
float h1(float n){return fract(sin(n*91.7+sd*13.1)*4375.85453);}
void put(vec3 k,float a){a=clamp(a,0.,1.);gl_FragColor=vec4(k*a,a);}
`;
/* ---------- the ways, one small program each. dir 0: covers, dir 1: opens. t runs evenly, e with ease ---------- */
const F={
/* ink runs together from all sides toward one point, or draws back from it */
ink:`void main(){float as=res.x/res.y;vec2 k=vec2(as,1.),p=(q-c)*k;float L=length(max(c,1.-c)*k),d=length(p),a=atan(p.y,p.x)/6.28319;
float n=N(vec2(a*2.+sd,d*.30-T*.10)).r*.52+N(vec2(a*5.+sd,d*.8-T*.2)).g*.31+N(vec2(a*13.,d*2.1-T*.3)).r*.17;float o=dir<.5?1.-e:e;
float h=d-(o*(L+.36)-.03)+(n-.5)*2.2*(.12+.26*o)*smoothstep(0.,.12,o),w=1.3/res.y;float rim=smoothstep(0.,.004,h)*(1.-smoothstep(.004,.045,h));
put(INK+tint*rim*(.15+.95*n),smoothstep(-w,w,h));}`,
/* black cuts cross the screen, then the pieces between them fall away */
cuts:`void main(){float as=res.x/res.y;vec2 p=(q-.5)*vec2(as,1.);float L=length(vec2(as,1.))*.5,dm=9.,li=0.;
for(int i=0;i<8;i++){float f=float(i),th=3.14159*(f*.618+h1(f)*.16),cs=cos(th),sn=sin(th),o=(h1(f+9.)-.5)*.86*min(as,1.),s=dot(p,vec2(-sn,cs))-o,u=dot(p,vec2(cs,sn));if(h1(f+20.)>.5)u=-u;
float a=(t-f*.045)/.12,tip=mix(-L,L,clamp(a,0.,1.));if(a>0.&&u<tip){float age=a-(u+L)/(2.*L);dm=min(dm,abs(s)-.0062*smoothstep(0.,.45,age)*(.7+.6*h1(f+31.)));li=max(li,exp(-abs(s)*230.)*exp(-max(age,0.)*3.2));}}
float g=pow(clamp((t-.55)/.45,0.,1.),1.8)*1.5-.0004,w=1.2/res.y;g*=.55+.9*N(p*.35+sd).r;float A=smoothstep(w,-w,dm-g);if(dir>.5)A=1.-A;
float ed=exp(-abs(dm-g)*150.)*smoothstep(.5,.62,t)*(1.-smoothstep(.8,1.,t));vec3 k=INK+tint*ed*.8;A=max(A,li);put(mix(k,IVO,li),A);}`,
/* one stroke of the blade, and the dark opens along it */
slash:`void main(){float as=res.x/res.y;vec2 p=(q-c)*vec2(as,1.);float th=mix(.34,.62,h1(1.))*(h1(2.)>.5?1.:-1.);if(as<1.)th*=1.7;vec2 d=vec2(cos(th),sin(th));float u=dot(p,d),s=dot(p,vec2(-d.y,d.x)),L=length(vec2(as,1.));
float br=N(vec2(u*.10+sd,s*1.1)).b*.72+N(vec2(u*.31,s*3.7+sd)).b*.28,run=clamp(t/.2,0.,1.),tip=mix(-L,L,run*run*(3.-2.*run)),g=pow(clamp((t-.15)/.85,0.,1.),2.)*(L*.62+.34);
float h=g-abs(s)-(1.-br)*.30*smoothstep(0.,.16,g),w=1.4/res.y,on=step(u,tip),b=smoothstep(-w,w,h)*on*step(.0001,g);float li=on*exp(-abs(s)*mix(300.,60.,run))*(1.-smoothstep(.14,.42,t))*(.4+.6*br);
float rim=exp(-abs(h)*70.)*on*step(.0001,g);float A=dir<.5?b:1.-b;put(mix(INK+tint*rim*.75,IVO,li),max(A,li));}`,
/* soot climbs over the picture, or black paper burns away */
burn:`void main(){float as=res.x/res.y;vec2 p=q*vec2(as,1.);float n=N(p*.36+sd).r*.58+N(p*.93+sd*3.).g*.28+N(p*2.9).r*.14,f=dir<.5?1.-q.y:length((q-c)*vec2(as,1.))*.72;
float fl=.88+.24*N(p*1.7+vec2(0.,T*.7)).g,h=e*(dir<.5?2.25:1.9+.5*max(as-1.2,0.))-.55-f-(n-.5)*1.15,x=dir<.5?h:-h,w=1.4/res.y;
vec3 k=mix(INK,vec3(.20,.055,.03),smoothstep(.17,.03,x));k=mix(k,vec3(.95,.27,.05)*fl,smoothstep(.055,.016,x));k=mix(k,vec3(1.,.80,.42)*fl,smoothstep(.018,.002,x));
float sp=step(.80,N(p*4.3+vec2(sin(T*2.+p.y*9.)*.02,T*.42)).g)*smoothstep(-.34,-.02,x)*step(x,0.)*.9;vec3 o=k*smoothstep(-w,w,x);gl_FragColor=vec4(o+vec3(1.,.55,.18)*sp*fl,smoothstep(-w,w,x));}`,
/* two sheets of black paper meet, or tear apart */
tear:`float jg(float v){return (N(vec2(v*.21+sd,.13)).r-.5)*.40+(N(vec2(v*1.05+sd,.37)).g-.5)*.11+(N(vec2(v*5.1,.71)).r-.5)*.034;}
vec4 sh(float x,float m,vec2 w){/* x: how far inside the sheet */if(x<0.)return vec4(0.,0.,0.,.42*exp(x*26.));float f=.006+.030*pow(N(vec2(q.y*2.3+m,.55+m)).g,1.6)*m;vec3 pp=texture2D(tx,fract(w*.8)).rgb;vec3 k=pp*pp*vec3(.150,.128,.130);k*=.55+.75*N(w*.5+m).r;float fi=smoothstep(f,f*.35,x);k=mix(k,pp*vec3(.95,.90,.83)*(.7+.3*N(w*7.).r),fi);if(dir>.5&&c.x>.9)k=mix(INK,k,smoothstep(0.,.14,t));return vec4(k,1.);}
void main(){float as=res.x/res.y,ln=(h1(3.)-.5)*.55;vec2 p=(q-.5)*vec2(as,1.);float v=p.y,u=p.x-ln*v,far=as*.5+abs(ln)*.5+.34,g;
if(dir<.5)g=(1.-e)*.72*far;else{float dn=clamp((t*4.2-(v+.62))*1.5,0.,1.);g=(.010+.016*N(vec2(v*.7,.9)).r)*dn+pow(clamp((t-.24)/.76,0.,1.),2.1)*far*(1.+.10*v);if(dn<=0.)g=-.002;}
float j=jg(v);vec4 a=sh(j-g-u,.35,p+vec2(g,0.)),b=sh(u-j-g,1.,p-vec2(g,.03));vec4 o=a+b*(1.-a.a*step(.99,a.a));if(b.a>=1.)o=vec4(b.rgb,1.);if(a.a>=1.)o=vec4(a.rgb,1.);if(o.a<1.)o=vec4(0.,0.,0.,max(a.a,b.a));gl_FragColor=vec4(o.rgb*o.a,o.a);}`,
/* the two leaves of the great gate */
gate:`vec4 lf(vec2 s,float hw,float a,float m){float cs=cos(a),sn=sin(a),D=1.7,u=D*(hw+s.x)/(D*cs-s.x*sn);if(u<0.||u>hw)return vec4(0.);float y=s.y*(D+u*sn)/D,k=max(1.,hw*2./1.7778);
float tu=.5-(hw-u)/(1.7778*k);tu=m>0.?1.-tu:tu;float tv=.5+y/k;tv=1.-abs(1.-mod(tv,2.));vec3 k3=texture2D(tx,vec2(tu,tv)).rgb;k3*=(.40+.60*cs)*(1.-.45*sn*(u/hw));k3+=tint*pow(u/hw,7.)*sn*.55;return vec4(k3,1.);}
void main(){float as=res.x/res.y,hw=as*.5,o=dir<.5?1.-e:e;vec2 p=(q-.5)*vec2(as,1.);float sk=dir<.5?0.:0.;p/=1.+2.6*o*o*o;float a=o*1.42;vec4 l=p.x<0.?lf(p,hw,a,-1.):lf(vec2(-p.x,p.y),hw,a,1.);
float gp=smoothstep(0.,.10,o)*(1.-smoothstep(.35,.95,o))*dir,x=abs(p.x);vec3 g=tint*gp*(exp(-x*mix(26.,3.2,o))*1.1+.10);float dk=dir>.5?1.-smoothstep(.12,.62,o):smoothstep(.55,.95,1.-o);vec4 r=l.a>.5?vec4(l.rgb,1.):vec4(INK*dk,dk);gl_FragColor=vec4(r.rgb+g*(l.a>.5?.35:1.),r.a);}`,
/* patchwork curtains */
cloth:`void main(){float as=res.x/res.y,hw=as*.5,o=dir<.5?1.-e:e;vec2 p=(q-.5)*vec2(as,1.);float m=p.x<0.?-1.:1.,x=hw-abs(p.x),oy=clamp(o*1.22-.22*pow(q.y,1.5)*sin(3.14159*o),0.,1.);
float wd=hw*(1.-oy*1.06)+sin(q.y*4.2+T*3.6+m)*.022*sin(3.14159*o)+sin(q.y*13.+T*5.)*.004*o;float k=x/max(wd,.0001);if(k>1.||wd<=0.){float s=exp(-(x-wd)*22.)*.45*step(.001,wd);gl_FragColor=vec4(0.,0.,0.,s);return;}
float cr=max(1.,as/1.7778),tu=.5*k;tu=.5-(.5-tu)*min(1.,as/(1.7778*cr));if(m>0.)tu=1.-tu;float fo=.5+.5*cos(k*38.*(1.-.3*o)+q.y*2.);vec3 c3=texture2D(tx,vec2(tu,.5+(q.y-.5)/cr*.98)).rgb;c3*=mix(1.,.35+.65*fo,.85*smoothstep(.03,.5,o));c3*=1.-.55*smoothstep(.93,1.,k)*o;put(c3,1.);}`,
/* painted clouds roll over everything */
mist:`void main(){float as=res.x/res.y;vec2 s=vec2(min(1.,as/1.7778),min(1.,1.7778/as));vec2 u=(q-.5)*s*.86+.5;vec3 a=texture2D(tx,clamp(u+vec2(-.05+T*.045,sin(T*.5)*.008),.002,.998)).rgb,b=texture2D(tx,clamp(vec2(1.-u.x,u.y)*.78+.11+vec2(T*.05-.04,0.),.002,.998)).rgb;
float k=dir<.5?e:1.-e,side=abs(q.x-.5)*2.,br=max(a.g,b.g*.92),n=N(q*vec2(as,1.)*.4+sd).r;float A=smoothstep(0.,.42,k*1.64-(1.-br)*.62-(1.-side)*.52*(dir<.5?1.:.55)-(n-.4)*2.*k*(1.-k));
vec3 m=mix(a,b,.5+.5*sin(q.x*5.+sd*6.))*.62;m=m*(tint*.55+.42)*mix(.92,.44,smoothstep(.55,1.,k));if(dir>.5&&c.x>.9)m=mix(INK,m,smoothstep(0.,.2,t));put(m,A);}`,
/* a wave breaks over the screen, then the water sinks away */
wave:`void main(){float as=res.x/res.y;float w=1.7778/as*1.04;if(dir<.5){float x0=mix(1.02,-.84*w,e),tu=(q.x-x0)/w,tv=.5+(q.y-.5)*.98+.014*sin(T*4.+q.x*5.);if(tu<0.){gl_FragColor=vec4(0.);return;}
float z=mod(max(tu-1.,0.),.56);vec4 k=texture2D(tx,vec2(tu<1.?tu:1.-min(z,.56-z),tv));float dp=smoothstep(.62,1.5,tu);k.rgb=mix(k.rgb,INK*k.a,dp*.8);k.a=mix(k.a,1.,smoothstep(.66,.8,tu));k.rgb=mix(k.rgb,INK,smoothstep(.74,1.,t)*k.a);gl_FragColor=k;}
else{float x=q.x*as,n=N(vec2(x*.24+T*.05+sd,.3)).r*.6+N(vec2(x*.8-T*.09,.7)).g*.4,lv=e*1.5-.22+(n-.5)*.42+.012*sin(x*9.+T*7.),h=q.y-lv,px=1.4/res.y;float f=smoothstep(0.,.004,h)*(1.-smoothstep(.0,.05+.09*n,h))*smoothstep(.28,.62,N(vec2(x*1.3,h*2.6+T*.1)).b+.25*(1.-h*12.));
vec3 k=mix(INK*(1.+.9*N(vec2(x*.7,h*.9-T*.3)).b),IVO*.92,f);put(k,smoothstep(-px,px,h));}}`,
/* ink runs down the glass */
drip:`void main(){float x=q.x*res.x/res.y,n=N(vec2(x*.62+sd,.2)).r*.55+N(vec2(x*2.1+sd,.6)).g*.33+N(vec2(x*6.3,.4)).r*.12,L=e*2.35-.32-(1.-n)*.95,h=L-q.y,w=1.6/res.y;if(dir>.5){float A=1.-e;put(INK,A);return;}
float rm=exp(-max(h,0.)*46.)*step(0.,h);put(INK+tint*rm*.8,smoothstep(-w,w,h));}`,
/* daylight */
dawn:`void main(){float as=res.x/res.y;vec2 p=(q-c)*vec2(as,1.);float d=length(p),k=dir<.5?e:1.-e,a=atan(p.y,p.x);float ry=.5+.5*N(vec2(a*.9549,d*.12-T*.05)).r;float A=clamp(k*2.4-d*(.95-.35*ry)*(1.-k*.55),0.,1.);A=A*A*(3.-2.*A);vec3 l=mix(vec3(.84,.60,.36),vec3(.93,.86,.74),clamp(k*1.3-d*.5,0.,1.));put(l,A);}`,
/* tired eyes */
eyes:`void main(){float as=res.x/res.y,k=dir<.5?1.-e:e,x=(q.x-.5)*2.,o=k*1.02*(1.-.42*x*x)-.02+.02*k*N(vec2(q.x*.8,.3)).r,h=abs(q.y-.5)-o;put(INK,smoothstep(-.10*k-.004,.012,h));}`,
/* the dark side of something that crosses the screen from right to left. c.x: where its edge is */
side:`void main(){float as=res.x/res.y,n=N(vec2(q.y*.45+sd,q.x*.3-T*.2)).r*.6+N(vec2(q.y*1.7,q.x*.9-T*.3)).g*.4,x=c.x+(n-.5)*.34,h=(q.x-x)*(dir<.5?1.:-1.)*as;put(INK,smoothstep(-.015,.03,h));}`,
/* all dark, more or less */
dark:`void main(){float y=dir<.5?1.:smoothstep(-.02,.02,(q.y-c.y));put(INK,e*y);}`};
const SV='attribute vec2 p;uniform vec2 res,at,sz,sk;uniform float rot;uniform vec4 cell;varying vec2 u,l;void main(){l=p;u=cell.xy+p*cell.zw;vec2 k=(p-.5)*sz;float c=cos(rot),s=sin(rot);k=vec2(c*k.x-s*k.y,s*k.x+c*k.y)+at;gl_Position=vec4(k.x/res.x*2.-1.,1.-k.y/res.y*2.,0.,1.);}';
const SF='precision mediump float;varying vec2 u,l;uniform sampler2D tx;uniform vec4 col;uniform float wing;uniform highp vec4 cell;void main(){vec2 k=u;if(wing<2.){float b=.56,y=l.y;if(abs(wing)>.05){y=b-(b-l.y)/wing;}else y=2.;if(l.y>b-.05&&y>b)y=max(y,l.y);if(y<0.||y>1.)discard;k.y=cell.y+y*cell.w;}vec4 c=texture2D(tx,k);gl_FragColor=vec4(c.rgb*col.rgb,c.a)*col.a;}';

let gl=null,cv=null,P={},T={},bq=null,nz=null,sq=0,bad=false,last='',busy=0;
const LOADS={gate:'tr_gate',cloth:'tr_cloth',mist:'tr_mist',wave:'tr_wave',tear:'paper',tags:'tr_tags',birds:'tr_birds',climb:'tr_roof'};
const prog=(v,f)=>{const s=(t,x)=>{const o=gl.createShader(t);gl.shaderSource(o,x);gl.compileShader(o);if(!gl.getShaderParameter(o,gl.COMPILE_STATUS))console.error('wipe',gl.getShaderInfoLog(o),x.slice(0,60));return o};const p=gl.createProgram();gl.attachShader(p,s(gl.VERTEX_SHADER,v));gl.attachShader(p,s(gl.FRAGMENT_SHADER,f));gl.bindAttribLocation(p,0,'p');gl.linkProgram(p);const u={};for(let i=0,n=gl.getProgramParameter(p,gl.ACTIVE_UNIFORMS);i<n;i++){const a=gl.getActiveUniform(p,i).name;u[a]=gl.getUniformLocation(p,a)}return {p,u}};
const VS='attribute vec2 p;varying vec2 q;void main(){q=p;gl_Position=vec4(p.x*2.-1.,1.-p.y*2.,0.,1.);}';
const need=k=>P[k]||(P[k]=k==='sprite'?prog(SV,SF):prog(VS,HD+F[k]));
/* soft clouds in red and green, long brush hairs in blue; every edge meets its other side */
const noise=()=>{const S=256,o=new Uint8Array(S*S*4);let r=77;const rnd=()=>(r=(r*16807)%2147483647)/2147483647;const lay=(gx,gy)=>{const g=new Float32Array(gx*gy).map(rnd);return (x,y)=>{const a=x*gx/S,b=y*gy/S,i=Math.floor(a),j=Math.floor(b);let f=a-i,h=b-j;f=f*f*(3-2*f);h=h*h*(3-2*h);const q=(m,n)=>g[((n%gy)*gx)+(m%gx)];return (q(i,j)*(1-f)+q(i+1,j)*f)*(1-h)+(q(i,j+1)*(1-f)+q(i+1,j+1)*f)*h}};
  const A=[lay(4,4),lay(9,9),lay(21,21),lay(48,48)],B=[lay(6,6),lay(13,13),lay(31,31),lay(64,64)],C=[lay(3,40),lay(7,96),lay(16,256)];for(let y=0;y<S;y++)for(let x=0;x<S;x++){const i=(y*S+x)*4,m=(L,w)=>L.reduce((s,f,k)=>s+f(x,y)*w[k],0);const st=v=>clamp((v-.5)*1.55+.5,0,1);o[i]=255*st(m(A,[.5,.27,.15,.08]));o[i+1]=255*st(m(B,[.5,.27,.15,.08]));o[i+2]=255*st(m(C,[.34,.40,.26]));o[i+3]=255}return o};
const tex=(src,w)=>{const t=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,t);gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL,!w);if(w)gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,w,w,0,gl.RGBA,gl.UNSIGNED_BYTE,src);else gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,src);const r=w?gl.REPEAT:gl.CLAMP_TO_EDGE;gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,r);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,r);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MAG_FILTER,gl.LINEAR);return t};
const setup=()=>{bq=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,bq);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([0,0,1,0,0,1,0,1,1,0,1,1]),gl.STATIC_DRAW);nz=tex(noise(),256);gl.enable(gl.BLEND);gl.blendFunc(gl.ONE,gl.ONE_MINUS_SRC_ALPHA);gl.clearColor(0,0,0,0)};
const open=()=>{if(gl||bad)return !!gl;cv=el('canvas','cutc');try{gl=cv.getContext('webgl',{alpha:true,premultipliedAlpha:true,antialias:false,depth:false,stencil:false,powerPreference:'high-performance',preserveDrawingBuffer:!!MT.SHOT})}catch(e){}if(!gl){bad=true;return false}
  cv.addEventListener('webglcontextlost',e=>{e.preventDefault();P={};for(const k in T)T[k].t=null;bq=null;cv.lost=1});cv.addEventListener('webglcontextrestored',()=>{cv.lost=0;setup();for(const k in T)if(T[k].im)T[k].t=tex(T[k].im)});setup();$('#app').append(cv);cv.style.display='none';return true};
const pic=k=>{const f=LOADS[k];if(!f)return Promise.resolve(true);if(T[f])return T[f].p;const o=T[f]={};o.p=new Promise(ok=>{const im=new Image();im.decoding='async';im.onload=()=>{const go=()=>{o.im=im;if(gl&&!cv.lost)o.t=tex(im);ok(true)};im.decode?im.decode().then(go,go):go()};im.onerror=()=>{delete T[f];ok(false)};im.src='img/ui/'+f+'.webp'});return o.p};
const has=k=>!LOADS[k]||!!(T[LOADS[k]]&&T[LOADS[k]].t);
/* everything is prepared in quiet moments, one piece at a time */
MT.wipeReady=async()=>{if(!open()||cv.warm)return;cv.warm=1;for(const k of ['sprite',...Object.keys(F)]){await wait(60);if(busy){while(busy)await wait(200)}if(cv.lost)return;need(k);gl.getError()}for(const k of ['gate','cloth','mist','tear','wave','tags','birds','climb']){await pic(k);await wait(120)}};

const size=()=>{const W=MT.W,H=MT.H,d=Math.min(1.5,R.devicePixelRatio||1,Math.sqrt(1.9e6/(W*H)));const w=Math.round(W*d),h=Math.round(H*d);if(cv.width!==w||cv.height!==h){cv.width=w;cv.height=h}gl.viewport(0,0,w,h)};
const full=(k,o)=>{const p=need(k),u=p.u;gl.useProgram(p.p);gl.bindBuffer(gl.ARRAY_BUFFER,bq);gl.enableVertexAttribArray(0);gl.vertexAttribPointer(0,2,gl.FLOAT,false,0,0);gl.activeTexture(gl.TEXTURE1);gl.bindTexture(gl.TEXTURE_2D,nz);const im=LOADS[k]&&T[LOADS[k]];gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,(im&&im.t)||nz);gl.uniform1i(u.tx,0);gl.uniform1i(u.nz,1);gl.uniform2f(u.res,cv.width,cv.height);gl.uniform2f(u.c,o.c[0],o.c[1]);gl.uniform1f(u.t,o.t);gl.uniform1f(u.e,o.e);gl.uniform1f(u.dir,o.dir);gl.uniform1f(u.sd,o.sd);gl.uniform1f(u.T,o.T);gl.uniform3f(u.tint,o.tint[0],o.tint[1],o.tint[2]);gl.drawArrays(gl.TRIANGLES,0,6)};
const spr=(k,x,y,w,h,r,cell,col,wing)=>{const p=need('sprite'),u=p.u;gl.useProgram(p.p);gl.bindBuffer(gl.ARRAY_BUFFER,bq);gl.enableVertexAttribArray(0);gl.vertexAttribPointer(0,2,gl.FLOAT,false,0,0);gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,T[LOADS[k]].t);gl.uniform1i(u.tx,0);const d=cv.width/MT.W;gl.uniform2f(u.res,cv.width,cv.height);gl.uniform2f(u.at,x*d,y*d);gl.uniform2f(u.sz,w*d,h*d);gl.uniform1f(u.rot,r||0);gl.uniform4f(u.cell,cell[0],cell[1],cell[2],cell[3]);gl.uniform4f(u.col,col[0],col[1],col[2],col[3]);gl.uniform1f(u.wing,wing==null?9:wing);gl.drawArrays(gl.TRIANGLES,0,6)};

/* ---------- ways made of many pieces ---------- */
const M={
/* paper talismans are slapped over the view until nothing is left of it; a gust tears them off again */
tags:o=>{const W=MT.W,H=MT.H,tall=W<H;if(!o.L){const h=tall?W*1.25:H*.94,w=h/760*153,nx=Math.ceil(W/(w*.86))+1,ny=Math.ceil(H/(h*.74))+1,L=[];for(let j=0;j<ny;j++)for(let i=0;i<nx;i++)L.push({x:(i+.5)*W/(nx-1)-W/(nx-1)*.5+(Math.random()-.5)*w*.5+(j%2)*w*.45,y:j*H/(ny-1)*1.02-h*.01+(Math.random()-.5)*h*.20,r:(Math.random()-.5)*.72,c:Math.floor(Math.random()*6),s:.94+Math.random()*.22,g:.62+Math.random()*.34});L.sort(()=>Math.random()-.5);L.forEach((a,i)=>a.i=i/L.length);o.L=L;o.h=h;o.w=w}
  const n=o.L.length;if(o.dir<.5){full('dark',{...o,e:clamp((o.t-.30)/.5,0,1)});for(const a of o.L){const k=clamp((o.t-a.i*.80)/.13,0,1);if(k<=0)continue;const b=1-Math.pow(1-k,2.4),z=(1.55-.55*b)*a.s,sh=k<1?0:Math.max(0,1-(o.t-a.i*.80-.13)/.05)*2.2;for(const q of [1,0])spr('tags',a.x+(q?7+16*(1-b):0)+sh,a.y+(q?10+26*(1-b):0),o.w*z,o.h*z,a.r+(1-b)*.24,[a.c/6,0,1/6,1],q?[0,0,0,.42*b]:[a.g*.80,a.g*.76,a.g*.72,Math.min(1,k*3)])}}
  else{full('dark',{...o,e:1-clamp((o.t-.06)/.5,0,1)});for(const a of o.L){const st=.44*(1-a.x/W)*.7+a.i*.18,k=clamp((o.t-st)/.46,0,1);if(k>=1)continue;const f=k*k;spr('tags',a.x-f*W*1.05-k*40,a.y-f*H*(.30+a.g*.35)+Math.sin(k*5+a.i*9)*20*k,o.w*a.s*(1+f*.5),o.h*a.s*(1-.35*Math.abs(Math.sin(k*7+a.i*6))*k),a.r-k*2.1*(a.i>.5?1:.6),[a.c/6,0,1/6,1],[a.g*.80,a.g*.76,a.g*.72,1])}}},
/* a flight of magpies crosses, thick enough to hide everything */
birds:o=>{const W=MT.W,H=MT.H,U=W<H?W*1.2:H*.8;if(!o.L){o.L=[...Array(W<H?26:32)].map((_,i,A)=>{const z=Math.pow(i/A.length,1.5);return {y:Math.random(),z,lag:(Math.random()-.5)*.62-.06,v:.92+Math.random()*.2,c:Math.floor(Math.random()*4),p:Math.random()*7,a:(Math.random()-.5)*.3,b:Math.random()}})}
  const X=o.dir<.5?1.35-o.t*1.72:1.42-o.t*1.80;full('side',{...o,c:[X,0]});for(const a of o.L){const s=U*(.24+.86*a.z),x=(X+a.lag*(o.dir<.5?1:.9))*W*1+(a.v-1)*W*(o.t-.5),y=H*(a.y*1.16-.08)+Math.sin(o.T*5+a.p)*H*.012-(o.t-.5)*H*.16*(a.b-.3);if(x<-s||x>W+s)continue;const f=Math.cos(o.T*(19-7*a.z)+a.p),g=.40+.34*(1-a.z);spr('birds',x,y,s,s*.75,a.a-.10,[(a.c%2)*.5,Math.floor(a.c/2)*.5,.5,.5],[g,g*.97,g*.95,1],.18+.82*f)}},
/* up along the tower: roof after roof sinks past */
climb:o=>{const W=MT.W,H=MT.H,w=Math.max(W*1.12,H*1.35),h=w*.285,gap=Math.max(H*.84,h*1.34),sp=o.sp||(H*2.5);const y0=o.dist;/* how far we have climbed */const f=o.fade;full('dark',{...o,dir:0,e:o.dir<.5?f:1});const n=Math.ceil(y0/gap)+1;for(let i=Math.max(0,n-4);i<=n;i++){const y=y0-i*gap-h*.55;if(y<-h||y>H+h)continue;const k=.80+.2*((i*7)%3)/2;spr('climb',W/2+((i%2)?-1:1)*W*.012,y,w,h,0,[0,0,1,1],[k,k,k,1])}}};

const EA={in2:t=>t*t,out2:t=>1-(1-t)*(1-t),out3:t=>1-Math.pow(1-t,3),io:t=>t<.5?2*t*t:1-Math.pow(-2*t+2,2)/2,lin:t=>t,in3:t=>t*t*t,ios:t=>t*t*(3-2*t)};
/* name: [ms to cover, ease, ms to open, ease, sound of covering, sound of opening] */
const WAY={ink:[440,'lin',560,'ios','w_ink','w_ink2'],cuts:[620,'lin',640,'lin','w_cuts','w_cuts'],slash:[470,'lin',560,'lin','w_slash','w_slash'],burn:[620,'lin',780,'lin','w_burn','w_burn'],tear:[430,'in2',760,'lin','w_paper','w_tear'],gate:[560,'in3',1180,'io','w_gate','w_gate2'],cloth:[520,'io',760,'io','w_cloth','w_cloth'],mist:[720,'ios',880,'ios','w_mist','w_mist'],wave:[820,'ios',760,'ios','w_wave','w_wave2'],drip:[1200,'lin',700,'ios','w_drip',0],dawn:[900,'ios',1000,'ios','w_dawn',0],eyes:[700,'ios',800,'ios',0,0],tags:[900,'lin',720,'lin','w_tags','w_gust'],birds:[720,'lin',700,'lin','w_birds','w_birds2']};
/* where he goes: which ways may lead there, and which open it (nothing: the same way back) */
const GO={enemy:[['ink','slash'],['cuts','cuts'],['tear','tear'],['brush'],['birds','birds'],['slash','slash'],['wave','wave',1],['burn','burn',2],['ink','cuts',3]],elite:[['tags','tags'],['cuts','slash']],boss:[['gate','gate']],shop:[['cloth','cloth']],rest:[['ink','burn'],['burn','burn']],chest:[['ink','ink'],['ink','slash'],['tear','tear']],event:[['mist','mist'],['tear','tear'],['birds','birds'],['ink','mist']],wall:[['brush'],['ink','tear'],['burn','burn']],spirit:[['mist','mist']],end0:[['drip','ink']],end1:[['dawn','dawn']],actend:[['ink','mist']],run:[['cuts','ink']],page:[['tear','tear'],['ink','ink'],['mist','mist'],['slash','slash']],sleep:[['eyes','eyes']],title:[['ink','mist'],['mist','mist']],map:[['ink','ink'],['mist','mist'],['tear','tear'],['brush']]};
const TINT={boss:[1,.42,.20],shop:[.95,.70,.32],rest:[1,.52,.20],chest:[1,.80,.42],elite:[.85,.12,.10],end0:[.62,.06,.08],end1:[1,.86,.62],spirit:[.80,.86,.92]};
const pick=(to,act)=>{const l=(GO[to]||GO.map).filter(w=>(!w[2]||w[2]===act)&&(w[0]==='brush'||has(w[0])&&(!w[1]||has(w[1]))));if(!l.length)return ['ink','ink'];const box=MT.box&&MT.box.meta;let h=(box&&box.wy)||{};const n=l.length;let a=l[Math.floor(Math.random()*n)];for(let i=0;i<12&&n>1&&(a.join()===h[to]||a.join()===last);i++)a=l[Math.floor(Math.random()*n)];last=a.join();if(box){box.wy=h;h[to]=last}return a};
/* runs one half of a change */
const run=(k,dir,ms,ez,o)=>new Promise(ok=>{let t=0,z=performance.now();const D=o.keep;const step=n=>{const sp=MT.spd||1,dt=Math.min(110,n-z)*sp;z=n;t+=dt;D.T+=dt/1000;const u=Math.min(1,t/ms);if(cv.lost)return ok();size();gl.clear(gl.COLOR_BUFFER_BIT);D.t=u;D.e=EA[ez](u);D.dir=dir;if(o.each)o.each(u,D);(M[k]||(q=>full(k,q)))(D);if(u>=1)return ok();requestAnimationFrame(step)};requestAnimationFrame(step)});
const shakes=n=>{const a=$('#app');cv.animate&&cv.animate([0,1,2,3,4,5].map(i=>({transform:`translate(${(i%2?-1:1)*n*(1-i/5)}px,${(i%3-1)*n*.7*(1-i/5)}px)`})),{duration:330});if(MT.stage)MT.stage.shake(n)};
const SUB={w_ink:'ink',w_ink2:'wipe',w_cuts:'blade',w_slash:'slash',w_burn:'burn',w_paper:'page',w_tear:'paper',w_gate:'creak',w_gate2:'creak',w_slam:'boom',w_cloth:'whip',w_mist:'sail',w_wave:'splash',w_wave2:'gurgle',w_drip:'soak',w_dawn:'heal',w_tags:'open',w_tag:'stamp',w_gust:'sail',w_birds:'whip',w_birds2:'whip',w_climb:'creak'};
const snd=(n,o)=>{if(!n)return;const I=MT.A.sfxI||{};MT.A.fx(I[n]?n:SUB[n]||'wipe',o)};
/* a small brush ring turns while something is still on its way */
const late=()=>{const s=el('div','late','<i></i>');const h=setTimeout(()=>$('#app').append(s),900);return ()=>{clearTimeout(h);s.remove()}};
const old=MT.wipe;
/* f builds the next place. to: what it is. o.at: the point on the screen it grows from. Entrances of the new place wait for MT.opened */
MT.wipe=async(f,to,o)=>{while(MT.wiping)await wait(30);MT.wiping=1;let go;MT.opened=new Promise(r=>go=r);const op=()=>{MT.cover=0;go()},g=async()=>{MT.cover=1;const off=late();try{await f(MT.opened)}catch(e){MT.oops(e)}off()};
  try{o=o||{};const S=MT.stage,w=to&&!(S&&(S.calm||S.low))&&open()&&!cv.lost?o.way||pick(to,MT.run&&MT.run.act||0):null;if(!w||w[0]==='brush')await old(async()=>{await g();op()});else await change(g,op,w,to,o)}finally{op();MT.wiping=0}};
const change=async(g,op,w,to,o)=>{const S=MT.stage;busy=1;const A=w[0],B=w[1]||w[0],c=o.at?[clamp(o.at[0]/MT.W,0,1),clamp(o.at[1]/MT.H,0,1)]:[.5,.5],sd=(sq=(sq+.37)%1),tint=o.tint||TINT[to]||[.62,.50,.42],K={c,sd,tint,T:Math.random()*4,t:0,e:0,dir:0};let on=0;
  try{size();gl.clear(gl.COLOR_BUFFER_BIT);cv.style.display='';snd(WAY[A][4]);let hit=0;
    await run(A,0,WAY[A][0],WAY[A][1],{keep:K,each:A==='tags'?u=>{const n=Math.floor(u*8);if(n>hit){hit=n;snd('w_tag',{v:.8,rate:.9+Math.random()*.25})}}:0});if(A==='gate'){snd('w_slam');shakes(13)}
    /* while the next place is on its way, the cover stays alive */on=1;let z0=performance.now();const keep=n=>{if(!on||cv.lost)return;const dt=Math.min(110,n-z0);z0=n;K.T+=dt/1000;size();gl.clear(gl.COLOR_BUFFER_BIT);K.t=K.e=1;K.dir=0;(M[A]||(q=>full(A,q)))(K);requestAnimationFrame(keep)};requestAnimationFrame(keep);
    const z=performance.now();await g();const hold=({gate:620,tags:320,mist:240,drip:450,eyes:260}[A]||90)/(MT.spd||1)-(performance.now()-z);await wait(Math.max(24,hold));on=0;
    /* the new place settles a little toward the eye while it opens */
    if(S&&S.settle&&!/enemy|elite|boss|title/.test(to))S.settle(B);const m=A===B?K:{...K,L:null,sd:(sd+.21)%1,T:K.T+2,c:to==='rest'?[.63,.64]:[.5,.5]};if(o.to)m.c=o.to;if(A!==B&&(B==='mist'||B==='tear'))m.c=[1,0];if(A==='ink'&&B==='ink')m.c=to==='chest'?[.52,.5]:[.5,.52];snd(WAY[B][5]);op();
    await run(B,1,WAY[B][2],WAY[B][3],{keep:m})}finally{on=0;gl.clear(gl.COLOR_BUFFER_BIT);cv.style.display='none';busy=0}};
/* the map is a scroll: most of the time it simply opens over the place he is in */
let lm='';
MT.toMap=async(build,first,prev)=>{const S=MT.stage,r=$('#room'),sp=MT.spd||1;const l=first?['drop']:['open','open','drop','way'].filter(x=>x!==lm);const how=lm=MT.MAPWAY||(!prev||(S&&S.calm)||!r.animate?'way':l[Math.floor(Math.random()*l.length)]);if(how==='way')return MT.wipe(build,'map');
  for(const e of r.children)e.animate([{opacity:getComputedStyle(e).opacity},{opacity:0}],{duration:200/sp,fill:'forwards'});if(S){for(const u of S.units)S.to(u,{al:0},210,'out2');if(S.ev)S.to(S.ev,{k:0},200,'out2');else S.to(S.bg,{dim:.9},260,'out2')}await wait(210/sp);if(S)S.bg.dim=.9;await build();
  const b=$('#map'),sh=b&&$('.sh',b);if(!sh)return;MT.A.fx('map');const H=MT.H,z=$('#app').getBoundingClientRect(),q=sh.getBoundingClientRect(),w=q.width,a=el('div','rod ra'),e=el('div','rod rz'),ha=w*.101,hb=w*.13,D=(how==='drop'?680:600)/sp,ez='cubic-bezier(.45,.02,.2,1)',mid=how==='drop'?0:H*.5;
  for(const x of [a,e]){x.style.left=q.left-z.left+'px';x.style.width=w+'px'}a.style.height=ha+'px';e.style.height=hb+'px';r.append(a,e);const top=how==='drop'&&b.scrollTop<4;if(top)a.style.display='none';
  const T=(y0,y1)=>[{transform:`translateY(${y0}px)`,opacity:0,offset:0},{transform:`translateY(${y0}px)`,opacity:1,offset:.12},{transform:`translateY(${y1}px)`,opacity:1,offset:1}];const go=(x,k)=>x.animate(k.map((v,i)=>i===1?{...v,easing:ez}:v),{duration:D,fill:'both'});
  go(b,[{clipPath:`inset(${mid}px 0px ${H-mid}px 0px)`,offset:0},{clipPath:`inset(${mid}px 0px ${H-mid}px 0px)`,offset:.12},{clipPath:'inset(0px 0px 0px 0px)',offset:1}]).finished.then(x=>x.cancel(),()=>0);go(a,T(mid-ha*.62,-ha*1.3));await go(e,T(mid-hb*.36,H+hb*.3)).finished.catch(()=>0);a.remove();e.remove()};
/* up to the next part of the tower */
MT.climb=async f=>{const S=MT.stage;while(MT.wiping)await wait(30);if((S&&(S.calm||S.low))||!open()||cv.lost||!has('climb'))return MT.wipe(f,'actend');MT.wiping=1;busy=1;let go;MT.opened=new Promise(r=>go=r);const H=MT.H,K={c:[.5,.5],sd:.3,tint:[.6,.5,.4],T:0,t:0,e:0,dir:0,dist:0,fade:0};let v=0,done=0;
  const loop=each=>new Promise(ok=>{let z=performance.now(),t=0;const st=n=>{const dt=Math.min(110,n-z)*(MT.spd||1)/1000;z=n;t+=dt;K.T+=dt;if(cv.lost)return ok();size();gl.clear(gl.COLOR_BUFFER_BIT);if(each(t,dt))return ok();requestAnimationFrame(st)};requestAnimationFrame(st)});
  try{size();cv.style.display='';snd('w_climb');const w=(async()=>{await wait(620/(MT.spd||1));MT.cover=1;try{await f(MT.opened)}catch(e){MT.oops(e)}done=1})();
    await loop((t,dt)=>{K.fade=clamp(t/.42,0,1);const top=H*1.55,end=done&&t>2.2;v+=((end?0:top)-v)*Math.min(1,dt*(end?3.4:2.6));K.dist+=v*dt;M.climb(K);return end&&v<H*.3});await w;MT.cover=0;go();snd('w_mist');if(S.settle)S.settle('mist');
    const m={...K,sd:.7,dir:1};await loop((t,dt)=>{const u=clamp(t/.85,0,1);v*=Math.pow(.02,dt);K.dist+=v*dt;M.climb(K);m.T=K.T;m.e=EA.ios(u);m.t=u;gl.blendFunc(gl.ZERO,gl.SRC_ALPHA);full('ink',m);gl.blendFunc(gl.ONE,gl.ONE_MINUS_SRC_ALPHA);return u>=1})}finally{gl.clear(gl.COLOR_BUFFER_BIT);cv.style.display='none';busy=0;MT.cover=0;go();MT.wiping=0}};
/* for looking at single moments */
MT.WAYS={WAY,GO,has,F,pic,run:(a,to,o)=>MT.wipe(async()=>{},to||'enemy',{...o,way:a}),frame:(k,dir,t,K,to)=>{open();size();cv.style.display='';gl.clear(gl.COLOR_BUFFER_BIT);K.tint=TINT[to]||[.62,.50,.42];K.dir=dir;K.t=t;K.T=(K.T0||0)+t*.7+dir;K.e=EA[WAY[k]?WAY[k][dir?3:1]:'lin'](t);(M[k]||(q=>full(k,q)))(K)},hide:()=>{cv.style.display='none'}};
})(typeof window!=='undefined'?window:globalThis);

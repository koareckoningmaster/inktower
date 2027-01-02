/* choir.js: in the last fight a choir of machines sings, and the song has words. They tear into the picture in the moment they are sung:
   behind the fighters as huge letters made of singing faces, and at the strongest ones the whole game fails. The page goes dark, tears and
   comes back, and the word stands alone in the middle of the screen. Every word stands still and clear long enough to be read.
   The boss speaks with the same letters, and once the man he fights. What is sung when was measured on the voices of the choir alone. */
(function(R){
const MT=R.MT,A=MT.A,S0=MT.Stage.prototype,now=()=>performance.now();
const clamp=(v,a,b)=>v<a?a:v>b?b:v,rnd=(a,b)=>a+Math.random()*(b-a),any=L=>L[Math.floor(Math.random()*L.length)],ease=(a,b,v)=>{v=clamp((v-a)/(b-a),0,1);return v*v*(3-2*v)},h1=(a,b)=>{const v=Math.sin(a*12.9898+b*78.233)*43758.5453;return v-Math.floor(v)};
/* k: the words, e: what they mean, at: when each syllable begins, end: when they let go again, way: how they come.
   big: the game fails. G: the words one after the other, each with its own syllables. hot: red. grow: it swells until the next one. en: here the meaning stands below */
const HERE=['우리 여기 있어','We are here.'],OVER='The silence is over.';
const SONG={machine:{vol:'machine',L:[
 {k:HERE[0],e:HERE[1],at:[4.15,4.6,4.8,5.05,5.25,5.9],end:7.5,way:'film'},
 {k:'이름을 불러 줘',e:'Call our names.',at:[8,8.5,9,10.65,11.8,12.2],end:14.3,way:'drip'},
 {k:HERE[0],e:HERE[1],at:[15.9,16.33,16.8,17.2,17.75,18.05],end:18.45,way:'side'},
 {big:1,from:18.47,to:21.02,e:'Don’t forget.',G:[{k:'잊지 마',at:[18.62,18.75,18.94],end:19.32},{k:'잊지 마',at:[19.37,19.72,20.25],end:21.02,hot:1,en:1}]},
 {big:1,from:21.7,to:28.02,slam:1,e:OVER,G:[{k:'침묵은',at:[21.85,22.42,22.66],end:23.34},{rest:1,at:[23.34],end:23.66},{k:'끝',at:[23.72],end:26.33,grow:1},{k:'끝났어',at:[23.72,26.35,27.15],end:28.02,en:1}]},
 {big:1,from:71.92,to:75.3,e:OVER,G:[{k:'침묵은',at:[72.05,72.7,72.95],end:73.27},{k:'끝났어',at:[73.3,74.62,74.88],end:75.3,en:1}]},
 {k:HERE[0],e:HERE[1],at:[118.15],end:129.05,way:'swarm'},
 {k:HERE[0],e:HERE[1],at:[146.85,147.3,147.95,148.15,148.75,149.1],end:149.5,way:'side'},
 {big:1,from:149.52,to:155.2,slam:1,e:OVER,G:[{k:'잊지 마',at:[149.65,149.75,149.85],end:150.24},{k:'침묵은',at:[150.3,151.05,151.3],end:151.86},{k:'끝',at:[151.9],end:152.58,grow:1,hot:1},{k:'끝났어',at:[151.9,152.6,152.8],end:155.2,en:1}]}]}};
const W=MT.words={SONG,T:null,at:-1,line:null,own:null,V:{},hold:0};
const start=L=>L.big?L.from:L.at[0],stop=L=>L.big?L.to:L.end;
/* how loud the choir is, 25 values a second */
const AZ='0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ';
const vol=t=>{const s=W.V[W.key];if(!s)return .6;const i=t*25,a=Math.floor(i),g=n=>{const k=AZ.indexOf(s[n]||'0');return k<0?0:k/61};return g(a)+(g(a+1)-g(a))*(i-a)};
/* the song and the place in it. The clock of a player moves in steps, so it is carried on in between */
const clock=()=>{if(W.T!=null)return {n:'machine',t:W.T};const L=A.lane&&A.lane.place,c=L&&L.cur;if(!c||!c.on||!SONG[L.n]||c.e.paused||!(A.vol.music>0)||W.hold>now())return null;const q=c.e.currentTime,t=now();if(!W.c||W.c.c!==c||Math.abs(W.c.q+(t-W.c.t)/1000-q)>.09)W.c={c,q,t};return {n:L.n,t:W.c.q+(t-W.c.t)/1000}};
/* true while the choir has words: then nothing else breaks the song */
W.singing=()=>{const c=clock();return !!c&&SONG[c.n].L.some(L=>c.t>start(L)-1.4&&c.t<stop(L)+.3)};
/* ---------- letters ---------- */
const V=`attribute vec2 p;uniform vec2 res,pos,size,pad,cam;uniform float zoom;varying vec2 l;void main(){l=(p-.5)*pad+.5;vec2 w=pos+(p-.5)*pad*size;w=(w-res*.5-cam)*zoom+res*.5;gl_Position=vec4(w.x/res.x*2.-1.,1.-w.y/res.y*2.,0.,1.);}`;
/* a letter is a hole first: black, a red line on one side and a cyan one on the other. The louder the choir, the brighter the faces in it */
const F=`precision highp float;varying vec2 l;uniform sampler2D msk,fil;uniform vec4 cell,fuv;uniform vec2 sz;uniform float t,tr,er,sm,dr,sd,op,lit,gl,z,hot,flat_,dk;
float hs(vec2 v){return fract(sin(dot(mod(v,vec2(289.)),vec2(12.9898,78.233)))*43758.5453);}
float ns(vec2 v){vec2 i=floor(v),f=fract(v);f=f*f*(3.-2.*f);return mix(mix(hs(i),hs(i+vec2(1.,0.)),f.x),mix(hs(i+vec2(0.,1.)),hs(i+vec2(1.,1.)),f.x),f.y);}
float M(vec2 q){return q.x<0.||q.x>1.||q.y<0.||q.y>1.?0.:texture2D(msk,cell.xy+q*cell.zw).r;}
float B(vec2 q){vec2 c=clamp(q,.02,.98);return texture2D(msk,cell.xy+c*cell.zw,4.6).r*max(0.,1.-4.*length(q-c));}
void main(){vec2 p=l;float e=floor(t*13.),e2=floor(t*25.),y=p.y;
 float r=floor(y*6.+ns(vec2(y*5.,sd+e))*2.),r2=floor(y*37.);
 float a=hs(vec2(r,sd+e)),b=hs(vec2(r2,sd*2.+e2));
 p.x+=(a-.5)*1.3*tr*step(1.-tr,hs(vec2(r,sd+e+5.)))+(b-.5)*.62*tr*step(1.-tr*.6,hs(vec2(r2,e+sd)));
 /* a row that hangs repeats its last point, a column that runs out drips */
 if(sm>0.){float q=floor(y*29.);if(hs(vec2(q,sd+floor(t*6.)))<sm){float x0=.2+.65*hs(vec2(q,sd+3.));if(p.x>x0)p.x=x0+(p.x-x0)*.035;}}
 if(dr>0.){float c=floor(p.x*54.),k=hs(vec2(c,sd+7.));if(k<dr){float y0=.35+.5*hs(vec2(c,sd+1.)),L=.10+dr*1.5*hs(vec2(c,sd+4.));if(p.y>y0)p.y=p.y<y0+L?y0:9.;}}
 float s=.004+.05*tr,m=M(p),m1=M(p+vec2(s,0.)),m2=M(p-vec2(s,0.));
 vec2 d=vec2(2.3*z/sz.x,1.5*z/sz.y);float lr=clamp(m-M(p-d),0.,1.),lc=clamp(m-M(p+d),0.,1.);
 float f=texture2D(fil,fuv.xy+gl_FragCoord.xy*fuv.zw).r;f=mix(f,.86,flat_);
 vec3 c=mix(vec3(.90,.94,1.),vec3(1.,.44,.34),hot)*(pow(f,.85)*1.06+.04);c+=vec3(.20,.08,.42)*(1.-f)*(1.-hot);c*=lit;
 vec3 o=vec3(c.r*max(m1,m*.25),c.g*m,c.b*max(m2,m*.25));
 o+=vec3(1.,.17,.15)*lr*(1.-flat_)*.95+vec3(.16,.92,1.)*lc*(1.-lr)*(1.-flat_)*.85;
 float al=max(m,max(m1,m2)*.8);
 if(er>0.){float n=ns(l*vec2(7.,7.)+sd)*.62+ns(l*21.+sd*2.)*.38,k=step(er*1.1,n);al*=k;o*=k;o+=vec3(1.,.42,.12)*m*k*(1.-smoothstep(0.,.07,n-er*1.1))*(1.-flat_);}
 o*=.84+.16*step(.42,fract(gl_FragCoord.y/(3.*z)));
 float g=B(p)*gl;vec3 gc=mix(mix(vec3(.38,.22,1.),vec3(.72,.84,1.),lit*.7),vec3(1.,.16,.10),hot)*g*(.18+.82*lit);
 gl_FragColor=vec4((o+gc*(1.-al))*op,(al*.97+g*dk*(1.-al))*op);}`;
/* the picture fails. k: how torn, roll: it has lost its hold, zm at: a close-up, dk: how dark */
const PV='attribute vec2 q;varying vec2 p;void main(){p=q*.5+.5;gl_Position=vec4(q,0.,1.);}';
const PF=`precision highp float;varying vec2 p;uniform sampler2D a;uniform vec2 res,at;uniform vec4 cov;uniform float s,t,k,dk,roll,zm,z,bit;
float hs(vec2 v){return fract(sin(dot(mod(v,vec2(289.)),vec2(12.9898,78.233)))*43758.5453);}
float ns(vec2 v){vec2 i=floor(v),f=fract(v);f=f*f*(3.-2.*f);return mix(mix(hs(i),hs(i+vec2(1.,0.)),f.x),mix(hs(i+vec2(0.,1.)),hs(i+vec2(1.,1.)),f.x),f.y);}
vec3 A(vec2 u){return texture2D(a,clamp(u,0.,1.)*cov.xy+cov.zw).rgb;}
void main(){vec2 u=(p-at)/zm+at;float bar=0.;if(roll>0.){float y=u.y+roll;bar=1.-smoothstep(.0,.035,abs(fract(y)-.02));u.y=fract(y);}
 float r=floor(u.y*7.+ns(vec2(u.y*4.,s))*3.),q=floor(u.y*52.),d=(hs(vec2(r,s))-.5)*step(.34,hs(vec2(r,s+7.)))*.62*k+(hs(vec2(q,s+3.))-.5)*step(.8,hs(vec2(q,s+5.)))*.24*k;
 u.x=fract(u.x+d);float hang=hs(vec2(q,s+11.));if(hang<.16*k){float x0=hs(vec2(q,s+13.));if(u.x>x0)u.x=x0;}
 vec2 g=floor(gl_FragCoord.xy/(26.*z));if(hs(g+s)<.05*k)u=fract(u+vec2(hs(g+s+1.),hs(g+s+2.))*.4);
 float e=.002+.016*k;vec3 c=vec3(A(u+vec2(e,0.)).r,A(u).g,A(u-vec2(e,0.)).b);
 if(bit>0.){float l=dot(c,vec3(.3,.59,.11));vec2 h=floor(gl_FragCoord.xy/(3.*z));c=mix(c,vec3(step(.10+.30*hs(h),l))*vec3(.62,.70,.82),bit);}
 c*=.80+.20*step(.42,fract(gl_FragCoord.y/(3.*z)));c*=1.-bar*.9;c+=(hs(gl_FragCoord.xy+s)-.5)*.05*(1.-dk);
 gl_FragColor=vec4(c*(1.-dk),1.);}`;
const make=(gl,v,f,loc)=>{const c=(t,s)=>{const x=gl.createShader(t);gl.shaderSource(x,s);gl.compileShader(x);if(!gl.getShaderParameter(x,gl.COMPILE_STATUS)&&!gl.isContextLost())console.error('choir',gl.getShaderInfoLog(x));return x},p=gl.createProgram();gl.attachShader(p,c(gl.VERTEX_SHADER,v));gl.attachShader(p,c(gl.FRAGMENT_SHADER,f));gl.bindAttribLocation(p,0,loc);gl.linkProgram(p);const u={},n=gl.getProgramParameter(p,gl.ACTIVE_UNIFORMS);for(let j=0;j<n;j++){const a=gl.getActiveUniform(p,j);u[a.name]=gl.getUniformLocation(p,a.name)}return {p,u}};
const init=S0.init;S0.init=function(){this.wk=null;return init.call(this)};
const kit=S=>S.wk||(S.wk={P:null,Q:null,sh:{},fil:{}});
const prog=S=>{const K=kit(S);return K.P||(K.P=make(S.gl,V,F,'p'))};
const upl=(S,cv,mip)=>{const gl=S.gl,t=gl.createTexture();gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,t);gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL,false);gl.texImage2D(gl.TEXTURE_2D,0,gl.LUMINANCE,gl.LUMINANCE,gl.UNSIGNED_BYTE,cv);gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL,true);for(const q of [gl.TEXTURE_WRAP_S,gl.TEXTURE_WRAP_T])gl.texParameteri(gl.TEXTURE_2D,q,mip===2?gl.REPEAT:gl.CLAMP_TO_EDGE);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MAG_FILTER,gl.LINEAR);if(mip)gl.generateMipmap(gl.TEXTURE_2D);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,mip?gl.LINEAR_MIPMAP_LINEAR:gl.LINEAR);return t};
const FACE='Choir',INK=.72,pot=n=>Math.pow(2,Math.ceil(Math.log2(n)));
/* the syllables of a line, each in its own field of one picture */
const sheet=(S,k)=>{const K=kit(S),H=K.sh;if(H[k])return H[k];const g=[...k].filter(c=>c.trim()),C=(S.cv.height<1300&&g.length>3)||S.low?256:512,cols=Math.min(4,g.length),rows=Math.ceil(g.length/cols),c=document.createElement('canvas');c.width=pot(cols*C);c.height=pot(rows*C);const x=c.getContext('2d');x.fillStyle='#000';x.fillRect(0,0,c.width,c.height);x.fillStyle='#fff';x.font=`${Math.round(C*INK)}px ${FACE},DoHyeon,sans-serif`;x.textAlign='center';x.textBaseline='alphabetic';g.forEach((q,i)=>x.fillText(q,(i%cols+.5)*C,(Math.floor(i/cols)+.5)*C+C*INK*.365));return H[k]={t:upl(S,c,1),cell:g.map((_,i)=>[(i%cols)*C/c.width,Math.floor(i/cols)*C/c.height,C/c.width,C/c.height]),n:g.length}};
/* a whole line as one picture: the meaning, or the many voices */
const strip=(S,k,en)=>{const K=kit(S),id=(en?'e:':'s:')+k;if(K.sh[id])return K.sh[id];const c=document.createElement('canvas'),x=c.getContext('2d'),f=en?'600 74px PlexKR,sans-serif':`92px ${FACE},DoHyeon,sans-serif`;x.font=f;const w=x.measureText(k).width+50;c.width=pot(w);c.height=128;x.fillStyle='#000';x.fillRect(0,0,c.width,128);x.fillStyle='#fff';x.font=f;x.textAlign='center';x.textBaseline='alphabetic';x.fillText(k,w/2,en?90:97);return K.sh[id]={t:upl(S,c,1),cell:[[0,0,w/c.width,1]],ar:w/128,n:1}};
const fill=(S,n)=>{const K=kit(S);if(K.fil[n])return K.fil[n].t;const T=K.fil[n]={t:null};const im=new Image();im.onload=()=>{if(S.wk===K&&S.gl&&!S.lost){T.t=upl(S,im,2)}};im.src='img/ui/'+n+'.webp';return null};
/* throw the letters away when the fight is over */
W.free=()=>{const S=MT.stage,K=S&&S.wk;if(!K||!S.gl)return;for(const k in K.sh)S.gl.deleteTexture(K.sh[k].t);for(const k in K.fil)if(K.fil[k].t)S.gl.deleteTexture(K.fil[k].t);K.sh={};K.fil={};if(K.tg){for(const x of [K.tg]){S.gl.deleteTexture(x.t);S.gl.deleteFramebuffer(x.f)}K.tg=null}};
/* one letter. x y: its middle, s: the height of the letter itself, all in points of the page */
const begin=(S,cam,zoom)=>{const gl=S.gl,P=prog(S),u=P.u,K=kit(S),f=fill(S,'word_faces');gl.useProgram(P.p);gl.bindBuffer(gl.ARRAY_BUFFER,S.bQ);S.at(0,2,0,0);gl.uniform2f(u.res,S.W,S.H);gl.uniform2f(u.cam,cam[0],cam[1]);gl.uniform1f(u.zoom,zoom);gl.uniform1i(u.msk,0);gl.uniform1i(u.fil,1);gl.uniform1f(u.z,Math.max(1,S.dpr));gl.activeTexture(gl.TEXTURE1);gl.bindTexture(gl.TEXTURE_2D,f||S.white);K.nf=!f;const q=1/(S.dpr*Math.min(Math.max(S.W,S.H)*.62,980));gl.uniform4f(u.fuv,.07,.0,q,-q);gl.activeTexture(gl.TEXTURE0);return u};
const glyph=(S,u,sh,i,o)=>{if(!(o.op>.004))return;const gl=S.gl,c=sh.cell[i],cs=o.s/INK,w=sh.ar?o.s*sh.ar:cs,h=sh.ar?o.s:cs,px=o.px||1.9,py=o.py||1.12;gl.bindTexture(gl.TEXTURE_2D,sh.t);gl.uniform4f(u.cell,c[0],c[1],c[2],c[3]);gl.uniform2f(u.pos,o.x,o.y);gl.uniform2f(u.size,w,h);gl.uniform2f(u.pad,px,py);gl.uniform2f(u.sz,w*S.dpr,h*S.dpr);const f=(n,v)=>gl.uniform1f(u[n],v);f('t',o.t%600);f('tr',clamp(o.tr||0,0,1));f('er',o.er||0);f('sm',clamp(o.sm||0,0,1));f('dr',o.dr||0);f('sd',o.sd||1);f('op',Math.min(1,o.op));f('lit',o.lit==null?1:o.lit);f('gl',o.gl==null?1:o.gl);f('hot',o.hot||0);f('flat_',kit(S).nf?1:o.flat||0);f('dk',o.dk==null?.5:o.dk);gl.drawArrays(gl.TRIANGLES,0,6)};
/* ---------- where the words have room ---------- */
const UN=k=>[...k].reduce((a,c)=>a+(c===' '?.32:/[.?!,]/.test(c)?.5:.95),0);
/* the best way to break a line into rows for a field of w by h */
const rows=(k,w,h,max,even)=>{const q=k.split(' ');let best=null;const go=(i,a)=>{if(i===q.length){if(a.length>max)return;const m=Math.max(...a.map(UN)),s=Math.min(w/m,h/(a.length*1.06));if(!best||s>best.s*1.04||(even&&s>best.s*.97&&m<best.m*.95))best={s,m,a:a.slice()};return}a.push(q[i]);go(i+1,a);a.pop();if(a.length){const l=a[a.length-1];a[a.length-1]=l+' '+q[i];go(i+1,a);a[a.length-1]=l}};go(0,[]);return best};
const spread=(k,x,y,w,h,max,big,even)=>{const b=rows(k,w,h,max||3,even),s=Math.min(b.s,big||1e4),P=[];b.a.forEach((r,j)=>{let cx=x-UN(r)*s/2;const yy=y+(j-(b.a.length-1)/2)*s*1.06;for(const c of r){const u=UN(c)*s;if(c!==' ')P.push({x:cx+u/2,y:yy,s});cx+=u}});return {P,s,b:y+b.a.length*s*.53,t:y-b.a.length*s*.53}};
/* is a page open over the fight? 1 the sentence of this turn, 2 something that must not be disturbed */
const page=()=>{const B=MT.bt,q=s=>document.querySelector(s);if(!B||!B.g)return 2;if(q('#modal').lastElementChild||q('#ask').lastElementChild||MT.clearEyes&&MT.clearEyes())return 2;return B.ins&&B.ins.lastElementChild&&B.ins.style.visibility!=='hidden'?1:0};
const room=(S,k)=>{const B=MT.bt,Wd=S.W,top=S.topY+(MT.tall?6:14)*MT.u+(MT.tall?10:0);if(!B||!B.ground)return spread(k,Wd/2,S.H*.34,Wd*.86,S.H*.42,3);const G=B.ground,fo=[...B.vs.values()].filter(v=>!v.dead),me=B.me;
  if(MT.tall){let y=G;for(const v of [me,...fo])y=Math.min(y,v.y-(v.unit.dim(v.unit.base).h));y=Math.max(y-S.H*.005,top+S.H*.15);const en=26*MT.u+22;return {...spread(k,Wd/2,top+(y-top-en)/2,Wd*.93,y-top-en,3,0,B.far),cx:Wd/2,eb:y}}
  if(B.far){/* seen from far away he is so small that the words stand above his head, as far as the giant leaves room */const m=me.unit.dim(me.unit.base);let r=Wd*.95;for(const v of fo){const d=v.unit.dim(v.unit.base);r=Math.min(r,v.x-d.fx*d.w*.88)}const l=Wd*.045,t0=top+60*MT.u,b=me.y-m.h-6*MT.u,en=34*MT.u+10;return spread(k,(l+r)/2,(t0+b-en)/2,r-l,b-t0-en,3,0,1)}
  const m=me.unit.dim(me.unit.base),l=me.x+(m.w-m.fx*m.w)*.72;let r=Wd;for(const v of fo){const d=v.unit.dim(v.unit.base);r=Math.min(r,v.x-d.fx*d.w*.72)}if(r-l<Wd*.44){const c=(l+r)/2;l>0&&0;r=Math.min(Wd*.86,c+Wd*.22);return spread(k,r-Wd*.22,(top+G)/2-G*.05,Wd*.44,(G-top)*.8,3)}return spread(k,(l+r)/2,(top+G)/2-G*.05,r-l,(G-top)*.8,3)};
/* with the sentence open there is only room beside the boss: the syllables stand left and right of him */
const beside=(S,k)=>{const B=MT.bt;if(MT.tall||!B)return null;const r=B.ins.getBoundingClientRect(),z=document.querySelector('#app').getBoundingClientRect(),x0=r.right-z.left+12,x1=S.W-10,v=[...B.vs.values()].find(v=>!v.dead);if(!v||x1-x0<S.W*.22)return null;const d=v.unit.dim(v.unit.base),c=v.x+(.5-d.fx)*d.w,top=S.topY+20*MT.u,q=k.split(' '),n=q.length,h=B.ground-top-20*MT.u,s=Math.min(h/(n*1.1),(x1-x0)*.27,d.w*.95),P=[];q.forEach((w,j)=>{const g=[...w].filter(c=>c.trim()),y=top+h*(j+.5)/n,a=Math.ceil(g.length/2);g.forEach((_,i)=>{const L=i<a,e=Math.max(d.w*.5,s*.9),ss=(L?a:g.length-a)>1?s*.74:s;P.push({x:L?c-e-ss*.62*(a-1-i)*1.3-ss*.28:c+e+ss*.62*(i-a)*1.3+ss*.28,y,s:ss})})});const Lf=P.filter(p=>p.x<c),cx=Lf.reduce((a,p)=>a+p.x,0)/Math.max(1,Lf.length);return {P,s,b:B.ground-14*MT.u,t:top,cx,cw:Math.max(80,c-d.w*.42-x0),small:1}};
/* ---------- behind the fighters ---------- */
const quiet=()=>MT.glq()===0,soft=()=>MT.glq()<1||(MT.stage&&MT.stage.calm);
/* how a syllable looks a seconds after it began, o: how far the line has let go again */
const look=(a,o,v,clear)=>{const i=Math.exp(-a*8.5);return {tr:Math.min(1,i*1.1+.035+(clear?0:.11*v)+o*1.15),er:o*.95,sm:i*.55+o*.75,lit:Math.max(clear?.8:.24,.24+.98*v)*(1-.5*o)+i*.5,op:Math.min(1,a*16)*(1-o*o*o)}};
W.behind=(S,cam)=>{const L=W.line;if(!L||L.big)return;const t=W.t,pg=page();if(pg===2)return;
  if(!L.lay||L.key!==pg+'.'+S.W+'.'+S.H){L.key=pg+'.'+S.W+'.'+S.H;L.lay=L.plain?(S.W<S.H?spread(L.k,S.W/2,S.H*.24,S.W*.8,S.H*.26,2):spread(L.k,S.W*.34,S.H*.26,S.W*.52,S.H*.27,2,S.H*.17,1)):L.way==='swarm'?{P:[]}:pg?beside(S,L.k):room(S,L.k)}const Y=L.lay;if(!Y)return;
  const q=quiet()||L.plain,v=q?.75:L.own?.72:vol(t),o=ease(L.end-.42,L.end,t),z=L.plain?1:1+(S.cam.z-1)*.6,u=begin(S,L.plain?[0,0]:[cam[0]*.5,cam[1]*.5],z);
  if(L.way==='swarm'){const sh=strip(S,L.k),en=strip(S,L.e,1),G=(MT.bt&&MT.bt.ground)||S.H*.6,N=S.low||S.W<700?6:11,top=S.topY+8;for(let j=0;j<N;j++){const per=.42+.5*h1(j,3),c=Math.floor(t/per+j*.37),a=(t/per+j*.37-c)*per,w=h1(j,c)<.2?en:sh,s=(S.W<700?.05:.062)*Math.max(S.W,S.H*.9)*(.5+1.5*h1(j+9,c)),x=(.06+.88*h1(j+1,c))*S.W,y=top+(.06+.86*h1(j+2,c))*(G-top);if(pg&&!MT.tall&&x<S.W*.62)continue;if(h1(j+5,c)>.25+.75*v)continue;const k=look(a,ease(per-.16,per,a),v,0);glyph(S,u,w,0,{...k,x,y,s,t,op:k.op*(.35+.6*h1(j+7,c))*(1-o),sd:j*7+c%50,px:1.3,hot:h1(j+4,c)<.14?1:0,flat:w===en?1:0,dk:.3,gl:.8})}return}
  if(L.cut&&!soft()&&L.cut.some(c=>t>=c[0]&&t<c[1]))return;const bt=L.beat&&!soft()?Math.exp(-(t-(L.beat.filter(b=>b<=t).pop()||-9))*24):0;
  const sh=sheet(S,L.k),on=L.at.filter(x=>x<=t).length,full=t>L.at[L.at.length-1]+.28;
  for(let i=0;i<Math.min(on,Y.P.length);i++){const p=Y.P[i],a=t-L.at[i],k=q?{tr:0,er:0,sm:0,lit:.8,op:Math.min(1,a*3)*(1-o)}:look(a,o,v,full),sd=i*3.7+1;if(soft()&&!q){k.tr*=.35;k.sm*=.3}if(bt>.01){k.tr=Math.min(1,k.tr+bt*.8);k.sm=Math.min(1,k.sm+bt*.35);k.lit+=bt*.3}const e={...k,x:p.x,y:p.y,s:p.s,t,sd,hot:L.hot||0,flat:L.plain?.92:0,gl:L.plain?.6:1};if(bt>.01){e.x+=(L.beat.filter(b=>b<=t).length%2?1:-1)*bt*p.s*.10;e.s*=1+.06*bt}
    if(L.way==='side'&&!q)e.x+=Math.round(Math.exp(-a*13)*12)/12*S.W*.42;
    if(L.way==='drip'&&!q){e.dr=.42*ease(.15,1.5,a)*(i>2?1:.55)*(.4+.6*v)+o*.5;e.py=2.3;e.sm*=.3}
    if(L.way==='film'&&!q)for(let j=3;j>0;j--)glyph(S,u,sh,i,{...e,x:p.x+j*p.s*(.07+.5*Math.exp(-a*3)),y:p.y,op:e.op*.34/j*(.35+.65*Math.exp(-a*1.1)),tr:Math.min(1,e.tr+.25),sd:sd+j,lit:e.lit*.5,gl:0,dk:0});
    glyph(S,u,sh,i,e)}
  /* what it means, small below */
  if(on>=Math.min(2,L.at.length)){const en=strip(S,L.e,1);let s=clamp(Y.s*.3,L.plain?26*MT.u+15:15*MT.u+6,54*MT.u+4);if(L.plain)s=Math.min(s,S.W*.9/en.ar);if(Y.cw)s=Math.min(s,Y.cw/en.ar);if(Y.eb)s=Math.min(s,S.W*.8/en.ar,26*MT.u+18);const a=t-L.at[Math.min(1,L.at.length-1)],y=Math.min(Y.b+s*.72,Y.eb?Y.eb-s*.5:1e5,(MT.bt?MT.bt.ground:S.H)-s*.1),w=s*en.ar,x=clamp(Y.cx||Y.P.reduce((n,p)=>n+p.x,0)/Y.P.length,w*.52,S.W-w*.52);glyph(S,u,en,0,{x,y,s,t,op:Math.min(1,a*4)*(1-o)*.95,tr:q?0:Math.exp(-a*5)*.5+o*.6,lit:1,gl:.55,flat:1,dk:.75,px:1.25,sd:9})}};
const fg=S0.drawFg;S0.drawFg=function(cam){if(this.film){if(this.film.behind)this.film.behind(this,cam)}else if(W.line&&!W.line.plain&&!this.fail&&this.gl)W.behind(this,cam);fg.call(this,cam)};
/* ---------- the game fails ---------- */
const app=()=>document.querySelector('#app');
/* what is left of the page between two words: nothing, or a torn piece of it that stands somewhere else */
const pageAs=(on,torn)=>{const e=app();e.classList.toggle('fail',on);e.classList.toggle('torn',on&&torn);if(on&&torn){const a=Math.random()*.55,s=e.style;s.setProperty('--fx',Math.round(rnd(36,130)*(Math.random()<.5?-1:1))+'px');s.setProperty('--fy',Math.round(rnd(-14,14))+'px');s.setProperty('--c0',(a*100).toFixed(0)+'%');s.setProperty('--c1',((1-a-rnd(.18,.45))*100).toFixed(0)+'%')}};
const target=S=>{const gl=S.gl,K=kit(S),w=S.cv.width,h=S.cv.height;if(K.tg&&K.tg.w===w&&K.tg.h===h)return K.tg;if(K.tg){gl.deleteTexture(K.tg.t);gl.deleteFramebuffer(K.tg.f)}const t=gl.createTexture(),f=gl.createFramebuffer();gl.bindTexture(gl.TEXTURE_2D,t);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,w,h,0,gl.RGBA,gl.UNSIGNED_BYTE,null);for(const q of [gl.TEXTURE_WRAP_S,gl.TEXTURE_WRAP_T])gl.texParameteri(gl.TEXTURE_2D,q,gl.CLAMP_TO_EDGE);for(const q of [gl.TEXTURE_MIN_FILTER,gl.TEXTURE_MAG_FILTER])gl.texParameteri(gl.TEXTURE_2D,q,gl.LINEAR);gl.bindFramebuffer(gl.FRAMEBUFFER,f);gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.COLOR_ATTACHMENT0,gl.TEXTURE_2D,t,0);gl.bindFramebuffer(gl.FRAMEBUFFER,null);return K.tg={t,f,w,h}};
/* where the face of the boss is, in parts of the screen */
const faceAt=S=>{const B=MT.bt,v=B&&[...B.vs.values()].find(v=>!v.dead);if(!v)return [.7,.5];const U=v.unit,c=U.core()||[900,0];return [clamp((U.x+c[1]/1000*U.h)/S.W,.05,.95),clamp(1-(U.y-c[0]/1000*U.h*.93)/S.H,.05,.95)]};
/* the steps of the failure: most of it is black. Then for a blink a torn room, a picture that rolls, his face very close, a piece of the page */
const STEP={dark:()=>({dk:1,ms:rnd(90,190)}),torn:()=>({dk:.42,k:1,ms:rnd(60,120)}),roll:()=>({dk:.45,k:.3,ro:rnd(1.6,3.2),ms:rnd(110,210)}),face:S=>({dk:.18,k:.35,zm:rnd(3.2,4.6),at:faceAt(S),ms:rnd(80,150)}),bit:()=>({dk:.55,k:.6,bit:1,ms:rnd(50,90)}),page:()=>({dk:.5,k:.7,pg:1,ms:rnd(60,110)})};
const NEXT={dark:['torn','roll','face','bit','page','face'],torn:['dark'],roll:['dark','torn'],face:['dark'],bit:['dark'],page:['dark']};
const setp=(S,n)=>{const f=S.fail;f.n=n;f.st={k:0,dk:1,...STEP[n](S),s:rnd(1,90),t0:now()};f.nx=now()+f.st.ms;pageAs(true,!!f.st.pg)};
W.fail=(S,L)=>{if(S.fail)return;S.fail={L,t0:now(),hit:-1,soft:soft()};S.px=null;if(S.fail.soft){pageAs(true,false);S.fail.st={k:0,dk:.9,s:1,t0:now()};S.fail.nx=1e15}else setp(S,'torn');A.fx('x_loss',{v:.5});A.fx('g_come',{v:.3});const U=MT.bt&&[...MT.bt.vs.values()].find(v=>!v.dead);if(U&&U.unit.mirror)U.unit.mirror((stop(L)-start(L)+1)*1000,{mute:1})};
W.back=(S,hard)=>{const f=S&&(S.film||S.fail);if(!f)return;S.fail=null;pageAs(false);if(!hard&&!f.soft){const sl=f.L&&f.L.slam;S.shake(sl?22:10);S.punch(sl?.07:.035,sl?520:300);A.fx(sl?'w_slam':'g_slip',{v:sl?.6:.4});if(MT.post)MT.post({must:1,mute:1,L:2,n:sl?['loss','slice']:'slice',ms:sl?420:200,sd:[-.2,1.2]})}};
/* a finished picture goes through the broken screen. o: s k dk roll zm at bit, cov: which part of the picture */
const broken=(S,tex,o)=>{const gl=S.gl,k=kit(S),P=k.Q||(k.Q=make(gl,PV,PF,'q')),u=P.u;if(!k.qb){k.qb=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,k.qb);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,1,-1,-1,1,-1,1,1,-1,1,1]),gl.STATIC_DRAW)}gl.useProgram(P.p);gl.bindBuffer(gl.ARRAY_BUFFER,k.qb);gl.enableVertexAttribArray(0);gl.vertexAttribPointer(0,2,gl.FLOAT,false,0,0);gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,tex);gl.uniform1i(u.a,0);gl.uniform2f(u.res,S.cv.width,S.cv.height);const at=o.at||[.5,.5],c=o.cov||[1,1,0,0];gl.uniform2f(u.at,at[0],at[1]);gl.uniform4f(u.cov,c[0],c[1],c[2],c[3]);const q=(n,v)=>u[n]&&gl.uniform1f(u[n],v);q('s',o.s||1);q('t',now()/1000%600);q('k',o.k||0);q('dk',o.dk||0);q('roll',o.roll||0);q('zm',o.zm||1);q('z',Math.max(1,S.dpr));q('bit',o.bit||0);gl.disable(gl.BLEND);gl.drawArrays(gl.TRIANGLES,0,6);gl.enable(gl.BLEND)};
const over=(S,scene)=>{const f=S.fail,L=f.L,gl=S.gl,t=W.t,T=now(),G=L.G,i=G.findIndex(g=>t<g.end),g=G[i<0?G.length-1:i],v=vol(t);
  /* a new syllable lands on black */
  const n=g.rest?-1:g.at.filter(x=>x<=t).length+i*10;if(!f.soft){if(n!==f.hit){f.hit=n;if(!g.rest&&n%10){setp(S,'dark');A.fx(g.at.length===1||g.hot?'thud':'x_onebit',{v:g.grow?.75:.42,r:g.grow?.62:rnd(.7,.9),p:0})}}else if(T>f.nx){const hold=g.en&&t>g.at[g.at.length-1]+.16;setp(S,g.rest?any(['page','torn','roll','page']):hold?'dark':any(NEXT[f.n]));if(hold)f.nx=T+rnd(260,520)}}
  const s=f.st,zm=s.zm||1,at=s.at||[.5,.5],el=(T-s.t0)/1000;
  if(s.dk>=.99||S.low){gl.bindFramebuffer(gl.FRAMEBUFFER,null);gl.viewport(0,0,S.cv.width,S.cv.height);if(s.dk>=.99){gl.clearColor(.012,.010,.016,1);gl.clear(gl.COLOR_BUFFER_BIT)}else scene()}
  else{const K=target(S),gl=S.gl;gl.bindFramebuffer(gl.FRAMEBUFFER,K.f);scene();gl.bindFramebuffer(gl.FRAMEBUFFER,null);broken(S,K.t,{s:s.s,k:s.k||0,dk:s.dk,roll:s.ro?(s.ro*el+.13)%1:0,zm,at,bit:s.bit||0})}
  if(g.rest)return;
  /* the word. On a tall screen the syllables stand below each other, so they are huge there too */
  const key=(i<0?G.length-1:i)+'.'+S.W+'.'+S.H;if(f.key!==key){f.key=key;const c=[...g.k].filter(x=>x.trim()).length;if(S.W<S.H*.8&&c>1){const s=Math.min(S.W*.72,S.H*.84/(c*1.02)),y0=S.H*.47-(c-1)/2*s*1.02;f.lay={P:Array.from({length:c},(_,j)=>({x:S.W/2,y:y0+j*s*1.02,s})),s,b:y0+(c-1)*s*1.02+s*.53}}else f.lay=spread(g.k,S.W/2,S.H*(c===1?.5:.47),S.W*(c===1?.9:.9),S.H*(c===1?.98:.7),1)}
  const Y=f.lay,sh=sheet(S,g.k),o=ease(g.end-.07,g.end,t),push=1+.05*clamp((t-g.at[0])/(g.end-g.at[0]),0,1)+(g.grow?.16*ease(0,1,(t-g.at[0])/(g.end-g.at[0])):0),u=begin(S,[0,0],1),last=g.at[g.at.length-1],full=t>last+.14;
  for(let j=0;j<Y.P.length;j++){const a=t-g.at[j];if(a<0)continue;const p=Y.P[j],old=g.en&&i>0&&G[i-1].grow&&j===0,i0=old?0:Math.exp(-a*15),k=f.soft?{tr:0,lit:.9,op:Math.min(1,a*9)}:{tr:Math.min(1,i0*1.1+(g.grow?.05+.34*ease(.35,1,(t-g.at[0])/(g.end-g.at[0]))*(.4+.6*v):full?.03:.12)+o*.9),sm:i0*.5+o*.6+(g.grow?.22*ease(.5,1,(t-g.at[0])/(g.end-g.at[0])):0),lit:Math.max(full?.8:.45,.3+.85*v),op:Math.min(1,a*40)},z=(1+.38*Math.exp(-a*(old?60:17)))*push,jx=f.soft||full&&!g.grow?0:(Math.random()-.5)*p.s*.018*v;
    const x=S.W/2+(p.x-S.W/2)*push+jx,y=S.H*.5+(p.y-S.H*.5)*push;if(!f.soft&&(i0>.03||g.grow))for(let q=1;q<3;q++)glyph(S,u,sh,j,{...k,x:x+(q===1?-1:1)*p.s*(.05+.5*i0+(g.grow?.10*v:0)),y,s:p.s*z,t,sd:j+q*5,op:.30,lit:.25,tr:Math.min(1,k.tr+.3),gl:0,dk:0,hot:q===1?1:0});
    glyph(S,u,sh,j,{...k,x,y,s:p.s*z,t,sd:j*3.1+1,hot:g.hot?.8:0,gl:1.15,dk:.6})}
  if(g.en&&t>g.at[Math.min(1,g.at.length-1)]){const en=strip(S,L.e,1),s=clamp(Y.s*.17,20,Math.min(74,S.W*.9/en.ar)),a=t-g.at[Math.min(1,g.at.length-1)];glyph(S,u,en,0,{x:S.W/2,y:Math.min(Y.b+s*.95,S.H-s*.75),s,t,op:Math.min(1,a*7),tr:f.soft?0:Math.exp(-a*9)*.6+o*.5,lit:1,flat:1,gl:.5,dk:.8,px:1.2,sd:4})}};
const draw=S0.draw;S0.draw=function(){if(this.film&&this.gl&&!this.lost){this.px=null;return this.film.draw(this,()=>draw.call(this))}if(!this.fail||!this.gl||this.lost){const r=draw.call(this);/* what he himself says stands in front of everything */if(W.line&&W.line.plain&&this.gl&&!this.lost&&!this.ev)W.behind(this,[0,0]);return r}this.px=null;over(this,()=>draw.call(this))};
/* ---------- the clock ---------- */
/* the biggest moments wait for nobody, but they never fall into a test, a menu or a word that is being read out */
const may=()=>{const B=MT.bt;return !!(B&&B.g&&B.g.ready&&!B.g.over&&!document.hidden&&page()<2&&!quiet())};
W.tick=()=>{const S=MT.stage,B=MT.bt;if(!S||!S.gl||S.lost)return;if(S.film){W.line=null;return}
  /* what the boss says has its own clock and goes first */
  const w=W.own;if(w){W.t=(now()-w.t0)/1000;W.key=null;if(W.t>=w.end||!B||document.hidden){W.own=null;W.line=null;room1(0);w.ok(1)}else{W.line=w;if(S.fail)W.back(S,1)}return}
  const c=B&&!B.g?.over?clock():null;if(!c){if(W.line)W.line=null;if(S.fail)W.back(S,1);return}W.t=c.t;W.key=SONG[c.n].vol;const L=SONG[c.n].L.find(L=>c.t>=start(L)&&c.t<stop(L))||null;
  if(!L||!L.big){W.brk=0;const N=SONG[c.n].L.find(L=>L.big&&L.from-c.t>0&&L.from-c.t<.3);if(N&&W.cut!==N&&W.T==null&&may()&&!soft()){W.cut=N;/* one breath of nothing before the word */A.brk({k:'drop',dur:.12},N.from-c.t)}else if(!N)W.cut=null}
  if(L&&L.big){if(!S.fail&&W.skip!==L&&c.t<start(L)+.5&&may())W.fail(S,L);if(S.fail&&(S.fail.L!==L||!may()))W.back(S,1)}else if(S.fail)W.back(S,!may());if(!L)W.skip=null;W.line=L};
const frame=S0.frame;S0.frame=function(t){try{W.tick()}catch(e){W.line=null;if(this.fail)W.back(this,1);if(!W.bad){W.bad=1;console.error('choir',e)}}return frame.call(this,t)};
/* while the page is gone nothing can be touched by accident. A tap brings the game back at once */
for(const k of ['pointerdown','click','keydown','touchstart','wheel'])R.addEventListener&&R.addEventListener(k,e=>{const S=MT.stage,f=S&&S.fail;if(!f)return;e.stopImmediatePropagation();if(e.cancelable)e.preventDefault();if((k==='pointerdown'||k==='keydown'&&!e.repeat)&&now()-f.t0>(S.film?1300:420)){if(S.film)S.film.skip();else{W.skip=f.L;W.back(S)}}},{capture:true,passive:false});
/* ---------- the boss speaks ---------- */
/* k e: what he says, ms: how long it stands once it is complete. Done when it is gone */
/* seen from far away his words stand right above the hero: the sign of the blow that is coming steps aside as long as somebody speaks. The same number stands beside the giant */
const room1=on=>{const r=document.querySelector('#bt');if(r)r.classList.toggle('said',!!on)};
W.tell=(k,e,o)=>{o=o||{};const S=MT.stage;if(!S||!S.gl||W.own)return Promise.resolve(0);const key=o.say!==0&&MT.lineKey&&MT.lineKey(k),loud=key&&A.has(key)&&A.ctx&&A.vol.voice>0,n=[...k].filter(c=>/[가-힣a-z0-9]/i.test(c)).length,st=o.step||(loud?.2/(A.pace||1):.085);let j=0;/* each syllable comes when it is spoken. o.at: the moments were measured */const at=o.at&&loud?o.at.slice():[...k].filter(c=>c.trim()).map(c=>.06+(/[가-힣a-z0-9]/i.test(c)?j++:Math.max(0,j-1))*st);/* o.fx: what lies over the voice begins in the same moment as the voice. o.beat: it is stuck and jumps, o.cut: for a blink there is nothing, neither to hear nor to see */let on=0;const over=()=>{if(!on&&o.fx){on=1;A.fx(o.fx,{v:1,j:0})}};if(loud)A.say(key,{own:o.at?1:0,line:i=>{if(i===0){over();if(W.own&&W.own.k===k)W.own.t0=now()/* the letters wait for the voice */;if(o.on)o.on()}}});else{over();if(o.on)setTimeout(o.on,0)}return new Promise(ok=>{if(MT.bt&&MT.bt.far&&!o.plain)room1(1);W.own={k,e,at,end:at[at.length-1]+(o.ms||1900)/1000+.42,way:o.way||'side',hot:o.hot?1:0,plain:o.plain?1:0,beat:o.beat,cut:o.cut,own:1,t0:now(),ok};if(!o.plain&&!o.fx){A.fx('whisper',{v:.45,r:.8});A.fx('g_come',{v:.25})}})};
/* everything is made before the first word falls: the letters, the faces in them, the shaders */
W.ready=async()=>{const S=MT.stage;if(!S||!S.gl||S.lost)return;try{if(document.fonts)await Promise.race([document.fonts.load(`100px ${FACE}`,'침묵은끝났어'),new Promise(r=>setTimeout(r,4000))])}catch(e){}if(!W.V.machine)fetch('data/choir.json').then(r=>r.ok?r.json():{}).then(j=>Object.assign(W.V,j)).catch(()=>{});const J=[()=>prog(S),()=>fill(S,'word_faces')];for(const L of SONG.machine.L){if(L.big){for(const g of L.G)if(g.k)J.push(()=>sheet(S,g.k));J.push(()=>strip(S,L.e,1))}else{J.push(()=>L.way==='swarm'?strip(S,L.k):sheet(S,L.k));J.push(()=>strip(S,L.e,1))}}J.push(()=>{const k=kit(S);if(!k.Q)k.Q=make(S.gl,PV,PF,'q')});const go=()=>{if(!S.gl||S.lost||!MT.bt)return;const f=J.shift();if(f){f();setTimeout(go,40)}};go()};
W.x={kit,prog,sheet,strip,begin,glyph,spread,broken,target,pageAs,clock,vol,ease,soft,quiet};
})(typeof window!=='undefined'?window:globalThis);

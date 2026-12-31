/* study.js: what you study and when. First the foundation, from "just finished 1A" up to the start of TOPIK II, then the
   TOPIK app's own order: one grammar ladder at a time, tiny sentence to real test question. Words are taught before they
   are tested; reviews after 1, 3, 7, 14 and 30 days. Nothing is ever asked that has not been shown first. */
(function(R){
const MT=R.MT=R.MT||{};
const DAY=864e5,IV=[1,3,7,14,30],GONE=99999;
const DAY1=[2026,11,23],TEST=[2027,3,10]; /* Wed Dec 23 2026 and Sat Apr 10 2027 */
/* the study day runs from 4 am to 4 am, as in the app */
const dnum=(t)=>{const d=new Date((t==null?Date.now():t)-4*36e5);return Math.round(Date.UTC(d.getFullYear(),d.getMonth(),d.getDate())/DAY)};
const dOf=a=>Math.round(Date.UTC(a[0],a[1],a[2])/DAY);
MT.day={dnum,first:dOf(DAY1),test:dOf(TEST),left:()=>dOf(TEST)-dnum(),no:()=>Math.max(1,dnum()-dOf(DAY1)+1)};
/* the app's 18-week map, squeezed to the real 16 weeks: names of the parts */
MT.PHASES=[{from:1,to:6,k:'1부 · 3급',e:'Part 1 · Level 3 question types and the 50 grammar stories'},{from:7,to:7,k:'중간 점검',e:'Decision week: one full official paper'},{from:8,to:12,k:'2부 · 4급',e:'Part 2 · Level 4 question types'},{from:13,to:15,k:'실전',e:'Full practice papers'},{from:16,to:16,k:'시험 주간',e:'Test week: light review, good sleep'}];
MT.week=()=>Math.min(16,Math.max(1,Math.floor((MT.day.no()-1)/7)+1));
const mix=(a,f)=>{const b=a.slice();for(let i=b.length-1;i>0;i--){const j=Math.floor((f||Math.random)()*(i+1));[b[i],b[j]]=[b[j],b[i]]}return b};
const strip=s=>String(s||'').replace(/<[^>]+>/g,'');
const isV=w=>w.length>1&&w.endsWith('다');
const bat=s=>{const c=s.charCodeAt(s.length-1)-0xAC00;return c>=0&&c<11172&&c%28>0};
const short=en=>{let s=strip(en).split(/ \/ |;/)[0].trim();return s.replace(/\s*\((?:humble|polite|honorific|casual|spoken)[^)]*\)/gi,'').replace(/\s*\([^)]*[가-힣][^)]*\)/g,'').trim()||s};

class Study{
  constructor(D,store,ui){this.D=D;this.store=store;this.ui=ui||{};this.S=store.load()||{};const S=this.S;S.v=1;for(const k of ['w','l','y','x','d','dx'])S[k]=S[k]||{};S.set={q:'normal',nw:'auto',en:'always',lang:'auto',ng:'auto',f0:null,g0:null,u0:null,say:1,...(S.set||{})};
    this.G=D.g;this.U=D.u;this.F=D.b||[];this.H=D.h||[];this.byId={};[...this.F,...this.H,...D.g,...D.u,...D.s,...D.vl].forEach(x=>this.byId[x.id]=x);this.UL=D.u.filter(u=>u.sec==='L');this.UR=D.u.filter(u=>u.sec!=='L');
    this.lessonAt={};let n=0;for(let i=0;i<Math.max(D.g.length,D.u.length);i++){if(D.g[i])this.lessonAt[D.g[i].id]=n++;if(D.u[i])this.lessonAt[D.u[i].id]=n++}
    this.GA=[...this.F,...this.G];this.LA=[...this.H,...this.UL];
    /* the words of 1A are only checked; the other beginner words are taught in the order the foundation needs them, then the TOPIK list */
    this.A1=new Set(D.a1||[]);this.bat=D.bat||{};this.ord=[...(D.bo||[]),...D.w.map((_,i)=>i).filter(i=>!D.w[i].b)];this.ordB=[...(D.a1||[]),...(D.bo||[])];this.synOf={};(D.syn||[]).forEach((g,i)=>g.forEach(w=>this.synOf[w]=i))}
  save(){this.S.up=Date.now();this.store.save(this.S)}
  get today(){return dnum()}
  log(k,n){const d=this.S.d[this.today]=this.S.d[this.today]||{};d[k]=(d[k]||0)+(n==null?1:n)}
  /* what he did on a day, on all his devices together: this one's diary and, beside it, the others' */
  logOf(k,d){d=d==null?this.today:d;let n=(this.S.d[d]||{})[k]||0;for(const x in this.S.dx)n+=((this.S.dx[x]||{})[d]||{})[k]||0;return n}
  studied(){const s=new Set(Object.keys(this.S.d));for(const x in this.S.dx)Object.keys(this.S.dx[x]||{}).forEach(d=>s.add(d));return [...s].filter(d=>+d!==this.today&&this.logOf('q',d)>0).length}

  /* ---------- pacing ---------- */
  budget(){const s=this.S.set.nw;if(MT.day.left()>=0&&MT.day.left()<7)return 0;let b;if(s!=='auto')b=+s;else{const n=this.studied()+(this.S.set.g0||0);b=n<=2?8:n<14?12:n<28?15:20;if(MT.week()>=15)b=Math.min(b,8)}const due=this.dueWords().length;return due>75?Math.min(b,3):due>45?Math.ceil(b/2):b}
  left(){return Math.max(0,this.budget()-this.logOf('nw'))}
  /* a day-by-day plan from the day he started to a week before the test: foundation, then the 50 grammar stories, with the question types alongside */
  target(){const S=this.S,st=S.st||(S.st=this.today),T=Math.max(21,MT.day.test-7-st),d=this.today-st+1,s=S.set;const f0=s.f0||0,g0=s.g0||0,u0=s.u0||0,F=this.F.length,G=this.G.length,U=this.U.length;const a=T*.2*(F-f0)/Math.max(1,F);const lin=(x0,x1,v0,v1)=>Math.round(v0+(v1-v0)*Math.max(0,Math.min(1,(d-x0)/Math.max(1,x1-x0))));return {f:lin(0,a,f0,F),g:lin(a,a+T*.36,g0,G),u:lin(a*.8,T*.95,u0,U)}}
  yest(){const q=this.logOf('q',this.today-1);return q>=8?this.logOf('ok',this.today-1)/q:null}
  fN(){return this.learnedN(this.F)}
  /* is he ready for TOPIK II listening and reading? */
  ready(){return this.fN()>=this.F.length*.75}
  /* which language leads on screen. a: English first, b: Korean first with English under it, c: Korean, English on tap */
  lang(){const l=this.S.set.lang;if(l&&l!=='auto')return l;return this.fN()<30?'a':this.learnedN(this.G)<25?'b':'c'}
  /* new lessons a day: about 4 foundation steps, or 2 TOPIK grammar stories; fewer after a hard day, more after a very good one */
  gQuota(){if(MT.day.left()<7)return 0;const b=this.fN()<this.F.length;if(this.S.set.ng!=='auto')return b?+this.S.set.ng:Math.ceil(this.S.set.ng/2);const p=this.yest(),q=b?4:2,t=this.target();if(p!=null&&p<.7)return b?3:1;const late=this.fN()<t.f-3||this.learnedN(this.G)<t.g-3;return (p!=null&&p>.9)||late?(b?6:3):q}
  uQuota(){if(MT.day.left()<7)return 0;if(this.learnedN(this.H)<this.H.length)return 2;const n=this.learnedN(this.U)-this.logOf('nl')-this.logOf('nr'),t=this.target().u;return n<t+3?1:0}
  learnedN(l){return l.filter(x=>this.learned(x.id)).length}
  iv(b){return this.today+IV[Math.min(IV.length-1,b)]}

  /* ---------- words ---------- */
  rec(i){return this.S.w[i]}
  /* basic: a word he should know already (1A, or from lessons he has finished). Checked once, not taught. */
  basic(i){if(this.A1.has(i))return true;const w=this.D.w[i],f=this.S.set.f0||0;if(w.b)return f>=this.F.length||(this.bat[i]||999)<=f;return !!(w.by&&this.lessonAt[w.by]!=null&&this.lessonAt[w.by]<this.front())}
  front(){return ((this.S.set.g0||0)+(this.S.set.u0||0))}
  dueWords(){const t=this.today,out=[];for(const i in this.S.w){const r=this.S.w[i];if(r.d<=t)out.push(+i)}return out.sort((a,b)=>(this.S.w[a].b-this.S.w[b].b)||(this.S.w[a].d-this.S.w[b].d))}
  nextNew(not){for(const i of this.ord){if(this.S.w[i]||not.has(i)||this.basic(i))continue;return i}return -1}
  nextBasic(not){for(const i of this.ordB){if(this.S.w[i]||not.has(i)||!this.basic(i))continue;return i}return -1}
  /* the word for a card: due first, then a new one while today's budget lasts, then a quick check of a basic word, then early review */
  give(run,o){o=o||{};const used=new Set(run.deck.map(c=>c.w).filter(x=>x!=null));(run.wdone||[]).slice(-14).forEach(x=>used.add(x));
    const pendingNew=run.deck.filter(c=>c.w!=null&&!this.S.w[c.w]&&!this.basic(c.w)).length;
    const due=this.dueWords().find(i=>!used.has(i)),room=pendingNew<this.left()&&pendingNew<(o.maxNew==null?4:o.maxNew);run.wn=(run.wn||0)+1;
    if(room&&(o.fresh||due==null||run.wn%2===0)){const n=this.nextNew(used);if(n>=0)return n}
    if(due!=null)return due;
    const b=this.nextBasic(used),bl=this.logOf('bc');if(b>=0&&bl<30)return b;
    let best=-1,bd=1e9;for(const i in this.S.w){const r=this.S.w[i];if(used.has(+i)||r.d>=GONE)continue;if(r.d<bd||(r.d===bd&&r.b<this.S.w[best].b)){bd=r.d;best=+i}}return best>=0?best:(b>=0?b:null)}
  seal(run){let k=0;for(const c of run.deck){if('XC'.includes(MT.def(c).t))continue;if(c.w==null){c.w=this.give(run,{maxNew:5});c.wc=0;k++}}return k}
  met(i,known){const r=this.S.w[i]={b:0,d:known?this.today:this.today+1,n:0,ok:0,s:this.today,t:Date.now()};if(known)r.k=1;this.log('nw');this.save()}
  ansWord(i,ok){let r=this.S.w[i];const basic=!r;if(!r){r=this.S.w[i]={b:0,d:this.today+1,n:0,ok:0,s:this.today};this.log('bc');if(ok){r.d=this.D.w[i].b?GONE:this.iv(2);r.b=this.D.w[i].b?4:2;r.k=1}}
    const due=r.d<=this.today;r.n++;if(ok)r.ok++;
    if(!basic){if(!ok){r.b=0;r.d=this.today+1;delete r.k}else if(due){if(r.k||r.b>=IV.length-1)r.d=GONE;else{r.b++;r.d=this.iv(r.b)}}}
    r.t=Date.now();this.log('q');if(ok)this.log('ok');this.save()}
  /* question types in the order he set: meaning, then listening, then the other way round, spelling, and the word in a sentence */
  wordQ(i,step,force){const w=this.D.w[i],r=this.S.w[i];const can=['m'];if(w.ix>=0||w.wx!=null)can.push('l');can.push('r');const sy=[...w.l];if(sy.length>=2&&sy.length<=4)can.push('s');if(w.ex&&!isV(w.l)&&w.ex[3]&&w.ex[3].startsWith(w.l)&&w.l.length>1)can.push('c');
    const lv=Math.min(can.length-1,((r&&r.b)||0)+(step||0));const ty=force&&can.includes(force)?force:can[lv];const pool=this.near(i,ty);
    const q={kind:'word',i,w:w.l,en:w.en,ty,ex:w.ex,f:w.f};
    if(ty==='m'||ty==='l'){const o=mix([short(w.en),...pool.map(j=>short(this.D.w[j].en))]);q.o=o;q.a=o.indexOf(short(w.en))}
    else if(ty==='r'){const o=mix([w.l,...pool.map(j=>this.D.w[j].l)]);q.o=o;q.a=o.indexOf(w.l)}
    else if(ty==='c'){const o=mix([w.l,...pool.map(j=>this.D.w[j].l)]);q.o=o;q.a=o.indexOf(w.l);q.blank=w.ex[0].replace(w.ex[3],'(    )'+w.ex[3].slice(w.l.length))}
    else{const ex=[];while(ex.length<Math.max(2,6-sy.length)){const z=this.D.w[Math.floor(Math.random()*this.D.w.length)].l;const s=z[Math.floor(Math.random()*z.length)];if(!sy.includes(s)&&!ex.includes(s)&&/[가-힣]/.test(s))ex.push(s)}q.tiles=mix([...sy,...ex]);q.syl=sy}
    return q}
  near(i,ty){const W=this.D.w,w=W[i],v=isV(w.l),out=[],seen=new Set([short(w.en).toLowerCase()]),toksOf=s=>short(s).toLowerCase().replace(/^to /,'').split(/[^a-z’']+/).filter(x=>x.length>3);const mine=new Set(toksOf(w.en));let tries=0;
    while(out.length<3&&tries++<600){const span=tries<250?160:W.length;const j=Math.max(0,Math.min(W.length-1,i+Math.floor((Math.random()*2-1)*span)));if(j===i||out.includes(j))continue;const x=W[j];if(isV(x.l)!==v)continue;if(w.b&&!x.b&&tries<420)continue;if(x.l.includes(w.l)||w.l.includes(x.l))continue;if(this.synOf[x.l]!=null&&this.synOf[x.l]===this.synOf[w.l])continue;const e=short(x.en).toLowerCase();if(seen.has(e)||!e||toksOf(x.en).some(t=>mine.has(t)))continue;if((ty==='r'||ty==='c')&&Math.abs(x.l.length-w.l.length)>1)continue;if(ty==='c'&&bat(x.l)!==bat(w.l))continue;if(ty==='c'&&x.l.length<2)continue;seen.add(e);out.push(j)}return out}
  /* do two words share a root, like 학교 and 방학 */
  link(a,b){if(a==null||b==null||a===b)return null;const x=this.D.w[a].f,y=this.D.w[b].f;if(!x||!y)return null;for(const p of x)for(const q of y)if(p[1]===q[1])return {syl:p[0],cue:(this.D.rt[p[1]]||[])[1]};return null}

  /* ---------- ladders ---------- */
  L(id){return this.S.l[id]}
  gPre(i){return i<(this.S.set.g0||0)}
  learned(id){const r=this.S.l[id];return r&&r.done}
  /* f: foundation steps he already knows, g and u: lessons finished in the TOPIK app */
  setStart(f,g,u){const s=this.S.set;s.at=Date.now();s.f0=f;s.g0=g||0;s.u0=u||0;const t=this.today;if(!this.S.st)this.S.st=t;const old=(l,n,k)=>l.slice(0,n).forEach((x,i)=>{if(!this.S.l[x.id])this.S.l[x.id]={done:1,b:1,d:t+1+(i%k),j:0,pre:1}});old(this.F,f,6);old(this.H,Math.round(f/Math.max(1,this.F.length)*this.H.length),4);g=s.g0;u=s.u0;this.G.slice(0,g).forEach((x,i)=>{if(!this.S.l[x.id])this.S.l[x.id]={done:1,b:1,d:t+(i%6),j:0,pre:1}});this.U.slice(0,u).forEach((x,i)=>{if(!this.S.l[x.id])this.S.l[x.id]={done:1,b:1,d:t+1+(i%5),j:0,pre:1}});this.save()}
  /* lessons, phrases and words he has already met in the TOPIK app: they join the reviews here instead of coming as new */
  bring(t){const T=this.today,n={g:0,u:0,x:0,w:0},put=(id,k,i)=>{if(this.byId[id]&&!this.S.l[id]){this.S.l[id]={done:1,b:1,d:T+1+(i%6),j:0,pre:1};n[k]++}};t.g.forEach((id,i)=>put(id,'g',i));t.u.forEach((id,i)=>put(id,'u',i));for(const id of t.x)if(this.D.x.some(r=>r.id===id)&&!this.S.x[id]){this.S.x[id]=T;n.x++}
    const at=this.at||(this.at=new Map(this.D.w.map((w,i)=>[w.l,i])));t.w.forEach((l,k)=>{const i=at.get(l);if(i==null||this.S.w[i])return;this.S.w[i]={b:1,d:T+1+(k%12),n:0,ok:0,s:T};n.w++});
    const run=l=>{let k=0;while(k<l.length&&this.learned(l[k].id))k++;return k};const s=this.S.set;s.g0=Math.max(s.g0||0,run(this.G));s.u0=Math.max(s.u0||0,run(this.U));s.at=Date.now();this.save();return n}
  nextOf(list,quota,key,shut){const open=list.find(x=>{const r=this.S.l[x.id];return r&&!r.done});if(open)return {x:open,m:'new'};let nx=list.find(x=>!this.S.l[x.id]);if(nx&&shut&&shut(nx))nx=null;const doneToday=this.logOf(key);if(nx&&doneToday<quota)return {x:nx,m:'new'};const t=this.today;const due=list.filter(x=>this.learned(x.id)&&this.S.l[x.id].d<=t).sort((a,b)=>this.S.l[a.id].b-this.S.l[b.id].b||this.S.l[a.id].d-this.S.l[b.id].d);if(due.length)return {x:due[0],m:'review'};const early=list.filter(x=>this.learned(x.id)).sort((a,b)=>(this.S.l[a.id].last||0)-(this.S.l[b.id].last||0)||this.S.l[a.id].d-this.S.l[b.id].d);if(early.length)return {x:early[0],m:'early'};return nx?{x:nx,m:'new'}:null}
  /* what the enemy guards: a new ladder goes from its first step up; a review uses its harder steps */
  lesson(kind,skip){const ex=new Set(skip||[]);let p;const far=x=>x.lv>1&&!this.ready();if(kind==='g')p=this.nextOf(this.GA.filter(x=>!ex.has(x.id)),this.gQuota(),'ng');else if(kind==='L')p=this.nextOf(this.LA.filter(x=>!ex.has(x.id)),this.uQuota(),'nl',far);else if(kind==='R'&&!this.ready())return null;else if(kind==='R')p=this.nextOf(this.UR.filter(x=>!ex.has(x.id)),this.uQuota(),'nr');else if(kind==='V')p=this.nextOf(this.D.vl.filter(x=>!ex.has(x.id)),1,'nv');
    if(!p)return null;const x=p.x,r=this.S.l[x.id];const n=x.r.length;let idx;if(p.m==='new'){idx=[];for(let j=(r&&r.j)||0;j<n;j++)idx.push(j)}else{const hard=[];for(let j=1;j<n;j++)hard.push(j);const top=hard.slice(-1);idx=[...mix(hard.slice(0,-1)).slice(0,kind==='g'?1:2).sort((a,b)=>a-b),...top]}
    return {id:x.id,kind,m:p.m,x,qs:idx.map(j=>this.rungQ(x,j,p.m,kind)),miss:0,at:0}}
  rungQ(x,j,m,kind){const r=x.r[j];const blank=/\(\s+\)|㉠/.test(r.ko||'');const keys=r.ko!=null?[x.id+'_L'+j]:r.ln.map((_,k)=>x.id+'_L'+j+'_'+k);const o=r.o.map((t,k)=>({t,e:r.oe?r.oe[k]:'',x:r.ox?r.ox[k]:'',ok:k===r.a}));/* like the real test, order questions and ㉠㉡㉢㉣ stay sorted */const fix=r.o.every(t=>/^[㉠-㉭]$/.test(t)||/^[가나다라]-[가나다라]/.test(t));
    const own=x.lv===1;const mode=m==='new'?(own&&kind==='L'&&j===x.r.length-1?'ear':'learn'):(kind==='R'||kind==='V'||x.sec==='W'||blank)?'read':'ear';return {kind:'rung',id:x.id,j,n:x.r.length,mode,blank,ko:r.ko,ln:r.ln,le:r.le,en:r.en,gl:x.gl,full:own&&blank?x.id+'_L'+j+'a':null,hl:r.hl,nw:r.nw,q:r.q,qe:r.qe,bx:r.bx,o:fix?o.sort((p,q)=>p.t<q.t?-1:1):/①/.test(r.o.join(''))?o:mix(o),why:r.why,t:r.t,keys,first:m==='new'}}
  /* "I know this already": only the hardest step is asked. Miss it, and the ladder starts from the bottom after all */
  skip(L){L.full0=L.qs;L.qs=L.qs.slice(-1);L.at=0;L.skipped=1;L.told=1}
  ansRung(L,q,ok){const id=L.id;if(L.kind==='x'){L.at++;const k=this.S.x2=this.S.x2||{};k[q.keys[0]]=this.today;this.log('q');if(ok)this.log('ok');this.save();return false}
    if(L.skipped&&!ok&&L.full0){L.qs=L.full0;L.full0=null;L.skipped=0;L.at=0;L.miss=0;L.res=null;L.told=0;if(!this.S.l[id])this.S.l[id]={done:0,b:0,d:this.today+1,j:0};this.log('q');this.save();return false}
    let r=this.S.l[id];if(!r)r=this.S.l[id]={done:0,b:0,d:this.today+1,j:0};r.last=this.today;r.t=Date.now();if(!ok)L.miss++;L.at++;if(L.m==='new')r.j=q.j+1;const fin=L.at>=L.qs.length;
    if(fin){if(L.m==='new'){r.done=1;r.b=L.skipped?2:0;r.d=this.iv(r.b);r.s=this.today;if(!L.skipped)this.log(L.kind==='g'?'ng':L.kind==='L'?'nl':L.kind==='V'?'nv':'nr')}else if(r.d<=this.today||L.miss){if(L.miss){r.b=0;r.d=this.today+1}else{r.b=Math.min(4,r.b+1);r.d=this.iv(r.b)}}}
    this.log('q');if(ok)this.log('ok');this.save();return fin}
  /* a real-style listening item for a boss gate: the level follows the ladders he has finished */
  examItem(){if(!this.ready()){const n=this.fN(),s=this.S.y,Y=(this.D.e||[]).filter(y=>y.need<=n);const fr=Y.filter(y=>!s[y.id]);const c=fr.length?fr.slice(0,3):Y.slice().sort((a,b)=>(s[a.id].ok/s[a.id].n-s[b.id].ok/s[b.id].n)||(s[a.id].t||0)-(s[b.id].t||0)).slice(0,5);const y=c[Math.floor(Math.random()*c.length)];if(y)return this.examQ(y)}
    const n3=this.UL.filter(u=>u.lv===3&&this.learned(u.id)).length,n4=this.UL.filter(u=>u.lv===4&&this.learned(u.id)).length;const lv=n4>=4?5:n3>=7?4:3;const Y=this.D.y.filter(y=>y.lv<=lv);const s=this.S.y,t=this.today;const fresh=Y.filter(y=>!s[y.id]);const cand=fresh.length?[fresh.sort((a,b)=>a.lv-b.lv)[0]]:Y.slice().sort((a,b)=>(s[a.id].ok/s[a.id].n-s[b.id].ok/s[b.id].n)||(s[a.id].d-s[b.id].d)).slice(0,6);return this.examQ(cand[Math.floor(Math.random()*cand.length)])}
  examQ(y){const s=this.S.y;return {kind:'exam',id:y.id,lv:y.lv,gl:y.gl,ln:y.ln,le:y.le,q:y.q,qe:y.qe,o:mix(y.o.map((x,k)=>({t:x,e:(y.oe||[])[k]||'',ok:k===y.a,why:(y.trap||[])[k]||''}))),why:y.why,keys:y.ln.map((_,k)=>y.id+'_'+k),first:!s[y.id]}}
  ansExam(q,ok){const r=this.S.y[q.id]=this.S.y[q.id]||{n:0,ok:0};r.n++;if(ok)r.ok++;r.d=this.today;r.t=Date.now();this.log('q');if(ok)this.log('ok');this.save()}
  rare(){const x=this.D.x.find(r=>!this.S.x[r.id])||this.D.x[Math.floor(Math.random()*this.D.x.length)];return x}
  gotRare(id){if(!this.S.x[id]){this.S.x[id]=this.today;this.save();return true}return false}
  /* a short review: due words and one or two due ladders */
  reviewSet(n){const due=this.dueWords().slice(0,n);const out=due.map(i=>this.wordQ(i,0));if(out.length<n){const g=this.GA.filter(x=>this.learned(x.id)).sort((a,b)=>this.S.l[a.id].d-this.S.l[b.id].d).slice(0,n-out.length);g.forEach(x=>out.push(this.rungQ(x,x.r.length-1,'review','g')))}if(out.length<n){const m=Object.keys(this.S.w).filter(i=>!due.includes(+i)&&this.S.w[i].d<GONE).sort((a,b)=>this.S.w[a].b-this.S.w[b].b).slice(0,n-out.length);m.forEach(i=>out.push(this.wordQ(+i,1)))}return mix(out)}
  ansAny(q,ok){if(q.kind==='word')this.ansWord(q.i,ok);else if(q.kind==='exam')this.ansExam(q,ok);else{const r=this.S.l[q.id];if(r){if(ok){if(r.d<=this.today){r.b=Math.min(4,r.b+1);r.d=this.iv(r.b)}}else{r.b=0;r.d=this.today+1}r.last=this.today;r.t=Date.now()}this.log('q');if(ok)this.log('ok');this.save()}}
  one(){const s=this.reviewSet(1);return s[0]||this.wordQ(this.nextBasic(new Set()),0)}

  /* ---------- during a fight ---------- */
  /* sentences and card words a turn; a second word when many are waiting to be reviewed */
  limits(){const m=this.dueWords().length>15?1:0;return {light:[1,1],normal:[2,1+m],heavy:[3,2+m]}[this.S.set.q]||[2,1]}
  begin(f){f.lessons=[];f.sDone=[];const k=f.kind==='elite'?'L':'g';const l=this.lesson(k);if(l)f.lessons.push(l);f.lesson=l}
  turn(f){const [s,w]=this.limits();f.sLeft=s+(MT.has(f.run,'recorder')?1:0);f.wLeft=w;f.marked=0}
  drew(){}
  /* light up the seals of the cards whose words need it most */
  mark(f){for(const c of f.hand)c.ask=0;const s=c=>{const r=this.S.w[c.w];return !r?(this.basic(c.w)?2:0):r.d<=this.today?1:3+r.b};const l=f.hand.filter(c=>c.w!=null&&!c.temp&&!c.done1).sort((a,b)=>s(a)-s(b));l.slice(0,f.wLeft).forEach(c=>c.ask=1)}
  current(f){const l=f.lesson;if(l&&l.at<l.qs.length)return {l,q:l.qs[l.at]};
    /* the ladder is finished: go on with reviews, then with sentences built from words he knows, by ear */
    const n=this.lesson(f.kind==='elite'&&f.lessons.length%2?'L':'g',f.lessons.map(x=>x.id));if(n&&(n.m!=='new'||(l&&l.skipped))){f.lessons.push(n);f.lesson=n;return {l:n,q:n.qs[0]}}
    const x=this.extra(f);f.lesson=x;return x?{l:x,q:x.qs[0]}:null}
  /* short sentences he has already met, heard again: which meaning is it? */
  extra(f){const W=this.D.w,seen=f.exs=f.exs||new Set();const ok=i=>{const e=W[i].ex;if(!e||seen.has(e[2])||/\(\s/.test(e[0])||e[0].length>30)return false;const m=/^([fh]\d\d)_/.exec(e[2]);return m?this.learned(m[1])||(this.S.set.f0||0)>0&&this.learned(m[1]):!!this.S.w[i]&&!this.A1.has(i)&&this.ready()};
    let c=Object.keys(this.S.w).map(Number).concat(this.ordB.slice(0,this.A1.size)).filter(ok);if(!c.length)c=this.ordB.filter(i=>W[i].ex&&!seen.has(W[i].ex[2])&&W[i].ex[0].length<16&&/^[fh]0[1-9]_L[01]$/.test(W[i].ex[2]));if(!c.length)return null;
    const pick=mix(c).slice(0,8).sort((a,b)=>((this.S.x2||{})[W[a].ex[2]]||0)-((this.S.x2||{})[W[b].ex[2]]||0)).slice(0,2);const all=this.ordB.filter(i=>W[i].ex&&W[i].ex[1].length<60);
    const qs=pick.map(i=>{const e=W[i].ex;seen.add(e[2]);const o=[e[1]];let g=0;while(o.length<3&&g++<80){const x=W[all[Math.floor(Math.random()*all.length)]].ex[1];if(!o.includes(x)&&Math.abs(x.length-e[1].length)<18)o.push(x)}const m=/^([fh]\d\d)_/.exec(e[2]);return {kind:'ex',id:'ex',mode:'ear',ko:e[0],en:e[1],hl:e[3],gl:m?this.byId[m[1]].gl:null,q:'What did you hear?',o:mix(o.map((t,k)=>({t,e:'',ok:k===0}))),why:'',keys:[e[2]]}});
    return {id:'ex',kind:'x',m:'early',x:{g:'귀로 듣기',lv:1,q:'듣기'},qs,miss:0,at:0}}
  async answer(f,l,q,ok,ear){const fin=this.ansRung(l,q,ok);f.sLeft--;if(ok){await f.imprint(ear?2:1);await f.right(ear?'ear':'read')}else await f.wrong();if(fin&&l.kind==='g'&&l.miss<=1&&f.sDone.length<1){f.sDone.push(l.id)}if(fin&&l.kind==='L')f.lDone=l.id;return fin}
  async word(f,c){if(!c.ask||f.wLeft<=0||c.w==null)return this.linkUp(f,c),null;c.ask=0;f.wLeft--;const i=c.w,src=c.src||c;let res;
    if(!this.S.w[i]&&!this.basic(i)){const k=await this.ui.meet(i);this.met(i,k==='known');src.wc=0;res='met'}
    else{const q=this.wordQ(i,src.wc||0);const due=!!this.S.w[i]&&this.S.w[i].d<=this.today,first=!this.S.w[i];const a=await this.ui.askWord(q);if(a==null)return null;this.ansWord(i,a);if(a){src.wc=(src.wc||0)+1;/* a word that was due, or a quick check, is won with one right answer; a brand-new word takes two */if(due||first||src.wc>=2)await this.finish(f,c,src)}else src.wc=0;res=a?'right':'wrong'}
    {const M=f.metw=f.metw||[];const o=M.find(x=>x[0]===i);if(o)o[1]=res==='right'?o[1]:0;else M.push([i,res==='met'?2:res==='right'?1:0])}
    c.wc=src.wc;this.linkUp(f,c);return res}
  /* a word answered twice in one run is won back: the card gets a mark, and a new word takes its place */
  async finish(f,c,src){const i=src.w;src.lv=Math.min(3,(src.lv||0)+1);c.lv=src.lv;(f.run.wdone=f.run.wdone||[]).push(i);f.run.stats.words++;src.w=this.give(f.run,{maxNew:5});src.wc=0;c.w=src.w;c.wc=0;c.done1=1;if(this.ui.won)await this.ui.won(i,c)}
  linkUp(f,c){const p=f.lastW;f.lastW=c.w;if(p==null||c.w==null)return;const l=this.link(p,c.w);if(l&&!c.temp){f.push(async()=>{await f.fx('link',{l,c});await f.block(3,{raw:1});await f.emit('onLink',{l})})}}
  async exam(f,e){const q=this.examItem();const ok=await this.ui.exam(q,e);this.ansExam(q,!!ok);return ok?'right':'wrong'}
  /* type blocks spell a word you are learning */
  spell(n){const W=this.D.w;const pool=Object.keys(this.S.w).map(Number).filter(i=>[...W[i].l].length===n&&this.S.w[i].d<GONE).sort((a,b)=>this.S.w[a].b-this.S.w[b].b).slice(0,12);let i;if(pool.length)i=pool[Math.floor(Math.random()*pool.length)];else{const c=this.ordB.filter(k=>[...W[k].l].length===n).slice(0,40);i=c[Math.floor(Math.random()*c.length)]}if(i==null)return null;return {i,syl:[...W[i].l],w:W[i].l,en:short(W[i].en)}}
  spelled(sw,ok){const r=this.S.w[sw.i];if(r&&ok){r.ok++;r.n++;this.log('sp')}this.save()}
  counts(){const W=this.S.w;let met=0,won=0;for(const i in W){met++;if(W[i].b>=2)won++}return {met,won,f:this.fN(),h:this.learnedN(this.H),g:this.G.filter(x=>this.learned(x.id)).length,u:this.U.filter(x=>this.learned(x.id)).length,due:this.dueWords().length+this.GA.concat(this.H,this.U).filter(x=>this.learned(x.id)&&this.S.l[x.id].d<=this.today).length,x:Object.keys(this.S.x).length,y:Object.keys(this.S.y).length}}
}
MT.Study=Study;MT.short=short;MT.mix=mix;MT.stripTags=strip;
})(typeof window!=='undefined'?window:globalThis);

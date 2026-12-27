'use strict';
/* Evacuate: the island. A small city, two bridges, two tunnels, two shores, and the open sea to the north.
   One unit is about 4 pixels on a phone. The world moves smoothly and is redrawn 12 times a second. */
(async()=>{
const $=i=>document.getElementById(i),FPS=12,W=100,H=216.4,TAU=Math.PI*2,hyp=Math.hypot;
let seed=11;const rnd=()=>{seed=(seed*1664525+1013904223)>>>0;return seed/4294967296},rand=(a,b)=>a+rnd()*(b-a),clamp=(x,a,b)=>x<a?a:x>b?b:x;
const gauss=()=>Math.sqrt(-2*Math.log(1-rnd()*.999999))*Math.cos(TAU*rnd());
const hex=h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16)/255);
const INK={black:hex('#17110F'),light:hex('#F6EEDD'),road:hex('#C9B48C'),car:hex('#3D3935'),bus:hex('#1F5FA8'),boat:hex('#14607F'),heli:hex('#9A1C5B'),lane:hex('#2D6470'),deck:[.93,.875,.775],gate:hex('#C77A12'),open:hex('#13874A'),shore:hex('#5E9088'),wall:hex('#4C7FAE'),wreck:hex('#8E867B'),red:hex('#B4182E'),drown:hex('#CFE0DC')};
/* tuning */
const K={people:920,each:250,time:300,flood:195,room:1.7,cross:.32,jam:1.1,crawl:.13,mix:.06,clear:.42,pier:11,rush:17,giveup:12,walk:1.05,run:2.35,crash:.035,trains:3,layover:7,cap:8,shove:.9,cool:95,hot:225,burst:1,lead:1};

/* ---------- streets ---------- */
const ne=MAP.edges.length,nn=MAP.nodes.length,ea=[],eb=[],ety=[],eh=[],en=[],eP=[],eC=[],eL=[],NX=MAP.nodes.map(p=>p[0]),NY=MAP.nodes.map(p=>p[1]);
MAP.edges.forEach(([a,b,t,h,n,P],i)=>{ea[i]=a;eb[i]=b;ety[i]=t;eh[i]=h;en[i]=n;eP[i]=P;const C=[0];for(let k=1;k<P.length;k++)C.push(C[k-1]+hyp(P[k][0]-P[k-1][0],P[k][1]-P[k-1][1]));eC[i]=C;eL[i]=C[C.length-1]});
const adj=Array.from({length:nn},()=>[]);for(let i=0;i<ne;i++){adj[ea[i]].push(i);adj[eb[i]].push(i)}
const isX=i=>ety[i]>2,crossings=[];for(let i=0;i<ne;i++)if(isX(i))crossings.push(i);
const isExit=new Uint8Array(nn);for(const i of crossings)isExit[eb[i]]=1;
const area=eL.map((l,i)=>Math.max(isX(i)?6:4,l*eh[i]*2/K.room*(isX(i)?K.cross:1)));
const shut=new Uint8Array(ne),gateOf=new Map(),wet=new Uint8Array(ne),tmp={},FK={close:3,nocars:2,nowalk:1};
const other=(e,n)=>ea[e]===n?eb[e]:ea[e];
function at(e,s,o){const P=eP[e],C=eC[e];let k=0;while(k<P.length-2&&s>C[k+1])k++;const L=C[k+1]-C[k]||1;o.ux=(P[k+1][0]-P[k][0])/L;o.uy=(P[k+1][1]-P[k][1])/L;o.x=P[k][0]+o.ux*(s-C[k]);o.y=P[k][1]+o.uy*(s-C[k]);return o}
function nearEdge(x,y,r,ok){let b=r,e=-1,bs=0;for(let q=0;q<ne;q++){if(ok&&!ok(q))continue;const P=eP[q];for(let k=0;k<P.length-1;k++){const dx=P[k+1][0]-P[k][0],dy=P[k+1][1]-P[k][1],m=dx*dx+dy*dy||1,t=clamp(((x-P[k][0])*dx+(y-P[k][1])*dy)/m,0,1),d=hyp(P[k][0]+dx*t-x,P[k][1]+dy*t-y);if(d<b){b=d;e=q;bs=eC[q][k]+Math.sqrt(m)*t}}}return e<0?null:{e,s:bs,d:b}}
const nearNode=(x,y,ok)=>{let b=1e9,k=-1;for(let i=0;i<nn;i++){if(isExit[i]||ok&&!ok(i))continue;const d=hyp(NX[i]-x,NY[i]-y);if(d<b){b=d;k=i}}return k};
const hq=[],hf=[];const hpush=(v,f)=>{let i=hq.length;hq.push(v);hf.push(f);while(i){const p=(i-1)>>1;if(hf[p]<=f)break;hq[i]=hq[p];hf[i]=hf[p];i=p}hq[i]=v;hf[i]=f};
const hpop=()=>{const v=hq[0],a=hq.pop(),f=hf.pop();const n=hq.length;if(n){let i=0;for(;;){let c=2*i+1;if(c>=n)break;if(c+1<n&&hf[c+1]<hf[c])c++;if(hf[c]>=f)break;hq[i]=hq[c];hf[i]=hf[c];i=c}hq[i]=a;hf[i]=f}return v};
/* D = how far each corner is from a set of places, N = the next street to take */
function spread(D,N,src,bit,cost){D.fill(1e9);N.fill(-1);hq.length=hf.length=0;for(const[v,c]of src)if(c<D[v]){D[v]=c;hpush(v,c)}const done=new Uint8Array(nn);while(hq.length){const w=hpop();if(done[w])continue;done[w]=1;for(const e of adj[w]){if(shut[e]&bit||wet[e])continue;const v=other(e,w),c=D[w]+(cost?cost(e):eL[e]);if(c<D[v]){D[v]=c;N[v]=e;hpush(v,c)}}}}
function way(a,b,bit){const D=new Float64Array(nn),N=new Int32Array(nn);spread(D,N,[[b,0]],bit);if(D[a]>1e8)return null;const P=[];let v=a;while(v!==b){P.push(N[v]);v=other(N[v],v)}return P}

/* ---------- blocks: how many people are still inside ---------- */
const blocks=MAP.blocks.map((b,i)=>{let y0=1e9,y1=-1e9,x0=1e9,x1=-1e9;for(const p of b.p){y0=Math.min(y0,p[1]);y1=Math.max(y1,p[1]);x0=Math.min(x0,p[0]);x1=Math.max(x1,p[0])}return{...b,i,y0,y1,x0,x1,n:0,n0:0,shade:rnd(),line:y0,next:0}});
const homes=blocks.filter(b=>b.k!=='park');

/* ---------- subway ---------- */
const lines=[],stations=MAP.st.map(([x,y],i)=>({i,x,y,L:[],q:0,node:nearNode(x,y)}));
for(const r of MAP.lines){const P=r.p,L=[0];for(let i=1;i<P.length;i++)L.push(L[i-1]+hyp(P[i][0]-P[i-1][0],P[i][1]-P[i-1][1]));const len=L[L.length-1],m=Math.round(len/.6),x=[],y=[],nx=[],ny=[];let j=0;
  for(let i=0;i<=m;i++){const d=len*i/m;while(j<L.length-2&&L[j+1]<d)j++;const f=(d-L[j])/(L[j+1]-L[j]||1);x[i]=P[j][0]+(P[j+1][0]-P[j][0])*f;y[i]=P[j][1]+(P[j+1][1]-P[j][1])*f}
  for(let i=0;i<=m;i++){const a=Math.max(0,i-1),b=Math.min(m,i+1),d=hyp(x[b]-x[a],y[b]-y[a])||1;nx[i]=-(y[b]-y[a])/d;ny[i]=(x[b]-x[a])/d}
  const l={n:r.n,hex:r.c,ink:hex(r.c),len,m,x,y,nx,ny,S:[],X:[],trains:[],i:lines.length};for(const[s,k]of r.s){const q={s,st:stations[k],on:true,l};l.S.push(q);stations[k].L.push(q)}lines.push(l)}
const lp=(l,s,o)=>{const u=clamp(s/l.len*l.m,0,l.m-.001),i=u|0,f=u-i;o.x=l.x[i]+(l.x[i+1]-l.x[i])*f;o.y=l.y[i]+(l.y[i+1]-l.y[i])*f;o.nx=l.nx[i];o.ny=l.ny[i];return o};
for(let i=0;i<lines.length;i++)for(let j=i+1;j<lines.length;j++){const a=lines[i],b=lines[j];for(let p=0;p<a.m;p++)for(let q=0;q<b.m;q++){const A=a.x[p],B=a.y[p],C=b.x[q],D=b.y[q];if(Math.abs(A-C)>1.3||Math.abs(B-D)>1.3)continue;const rx=a.x[p+1]-A,ry=a.y[p+1]-B,sx=b.x[q+1]-C,sy=b.y[q+1]-D,z=rx*sy-ry*sx;if(Math.abs(z)<.03)continue;const t=((C-A)*sy-(D-B)*sx)/z,v=((C-A)*ry-(D-B)*rx)/z;if(t<0||t>=1||v<0||v>=1)continue;
  const sa=(p+t)*a.len/a.m,sb=(q+v)*b.len/b.m,lock={by:null},sn=clamp(Math.abs(z)/.36,.35,1);a.X.push({s:sa,o:b,os:sb,lock,sn,ax:0,ay:0,vx:0,vy:0,gap:0});b.X.push({s:sb,o:a,os:sa,lock,sn,ax:0,ay:0,vx:0,vy:0,gap:0})}}
let cam={x:W/2,y:H/2,z:1},scale=1,boil=0,cssu=4;const cv=$('c'),dpr=()=>cv.width/cv.clientWidth,px=n=>n/cssu;
const Z={};function sizes(){const g=Math.sqrt(clamp(cam.z,1,6));Z.dot=px(2.75*g);Z.carL=px(7*g);Z.carW=px(3.7*g);Z.tL=px(13*g);Z.tW=px(7.6*g);Z.tG=Z.tL*.14;Z.line=px(2.9*g);Z.gauge=px(8.6*g);Z.boat=px(19*g);Z.heli=px(27*g);Z.st=px(5.2*g)}
const CARS=4,trainLen=()=>CARS*(Z.tL+Z.tG)-Z.tG,track=back=>(back?-.5:.5)*Z.gauge;
const trains=[];for(const l of lines)for(let k=0;k<K.trains;k++){const t={l,u:(k+.25)/K.trains*2*l.len,v:0,dwell:0,last:null,cars:[],riders:[],wait:0};trains.push(t);l.trains.push(t)}
const tpos=t=>t.u<t.l.len?{s:t.u,d:1}:{s:2*t.l.len-t.u,d:-1};
const q0={},q1={};
function ripple(l,s,o){for(const x of l.X){if(!x.live)continue;const d=(s-x.s)/(Z.tW*2.8);if(d>3||d<-3)continue;const w=Math.exp(-d*d);o.x+=x.ax*w;o.y+=x.ay*w}return o}
function onTrack(l,s,off,o){lp(l,s,o);o.x+=o.nx*off;o.y+=o.ny*off;return ripple(l,s,o)}
function placeTrain(t){const l=t.l,p=tpos(t),off=track(p.d<0);for(let k=0;k<CARS;k++){const a=onTrack(l,p.s-p.d*k*(Z.tL+Z.tG),off,q0),x=a.x,y=a.y,b=onTrack(l,p.s-p.d*(k*(Z.tL+Z.tG)+Z.tL),off,q1);const dx=x-b.x,dy=y-b.y,m=hyp(dx,dy)||1,c=t.cars[k]||(t.cars[k]={ux:1,uy:0});c.x=(x+b.x)/2;c.y=(y+b.y)/2;if(m>.2){c.ux=dx/m;c.uy=dy/m}}}
const ashore=x=>x<7||x>94;
const DOOR=6.5,REACH=9.5;
/* who can get on here: people you sent and who have arrived nearby come first, then those waiting, then anyone beside it. bx,by is the boat itself */
function atDoor(x,y,node,match,max,bx=x,by=y){if(max<=0)return[];const L=[];for(const p of people){const w=p.st==='wait'&&match(p.at),d2=Math.min(hyp(p.x-x,p.y-y),hyp(p.x-bx,p.y-by));if(!w){if(!evac&&!p.ord||p.halt||p.st!=='walk'&&p.st!=='mill'&&p.st!=='stand'&&!(p.st==='wait'&&p.ord)||p.st==='walk'&&isX(p.e))continue;
    if(p.ord){const here=p.st==='stand'||p.st==='wait'||p.ord.node===node||hyp(p.ord.x-x,p.ord.y-y)<REACH;if(!here||d2>REACH)continue}else if(d2>DOOR)continue}L.push([p,(p.ord?0:100)+(w?0:20)+Math.min(19,d2)])}return L.sort((a,b)=>a[1]-b[1]).slice(0,max).map(a=>a[0])}
/* panic: how many people are out on the streets with nobody directing them. Calm people fill a train; a panicked city shoves at the doors */
let panic=0,shoved=-99;function feel(dt){let n=0;for(const p of people)if((p.st==='walk'||p.st==='wait'||p.st==='mill')&&!p.grp&&!isX(p.e))n++;const w=clamp((n-K.cool)/(K.hot-K.cool),0,1);panic+=(w-panic)*Math.min(1,dt*.6);if(panic>.75&&T-shoved>60){shoved=T;say('Too many people are out at once. They panic and shove, and trains leave half empty.',6)}}const calm=()=>1-panic*K.shove;
const getOn=p=>{if(p.st==='wait')p.at.q--;p.at=null;p.halt=0;p.hold=0;p.e=undefined};
function moveTrain(t,dt){if(t.lost)return;const l=t.l,L=l.len,p=tpos(t),len=trainLen();
  if(evac&&t.cars[1]&&t.cars[1].y<front&&onLand(t.cars[1].x,t.cars[1].y)===1){t.lost=1;t.v=0;for(const r of t.riders)if(r)lose(r);t.riders=[];say(`The water took a ${l.n.toLowerCase()} train.`,4);return}
  if(t.dwell>0){t.dwell-=dt;t.v=0;return}
  let lim=1e9,stop=null;for(const q of l.S){if(!q.on||q===t.last||evac&&q.st.y<front+4)continue;const d=(q.s-p.s)*p.d+len/2;if(d>=0&&d<lim){lim=d;stop=q}}
  for(const o of l.trains)if(o!==t&&!(o.lost)){let d=o.u-t.u;if(d<0)d+=2*L;if(d<len*3+4){const g=d-len*1.3-.5;if(g<lim){lim=Math.max(0,g);stop=null}}}
  for(const x of l.X){const d=(x.s-p.s)*p.d;if(d<-len-Z.tW*2){if(x.lock.by===t)x.lock.by=null}else if(d>0&&d<len*.7+2){if(!x.lock.by||x.lock.by===t||x.lock.by.lost||x.lock.by.v<.3&&t.wait>2||t.wait>4){if(x.lock.by!==t){x.lock.by=t;t.wait=0}}else{const g=d-Z.tW*1.6;if(g<lim&&g>-.3){lim=Math.max(0,g);stop=null}}}}
  /* turn back before running into the water */
  if(evac&&front>0){lp(l,p.s+p.d*7,q0);lp(l,p.s,q1);if(q0.y<front+2&&q0.y<q1.y&&onLand(q0.x,q0.y)===1){t.u=2*L-t.u;t.v=0;t.last=null;for(const x of l.X)if(x.lock.by===t)x.lock.by=null;return}}
  const vt=Math.min(evac?8:6.5,Math.sqrt(2*20*Math.max(0,lim)));t.v+=clamp(vt-t.v,-90*dt,18*dt);if(lim<.03&&!stop)t.v=0;t.wait=t.v<.2?t.wait+dt:Math.max(0,t.wait-dt);const u0=t.u;t.u+=t.v*dt;
  if(stop&&lim-t.v*dt<=.06){t.last=stop;t.v=0;t.dwell=evac?1.5:1.2;const st=stop.st;
    if(!evac)for(let i=0;i<t.riders.length;i++){const r=t.riders[i];if(r&&--r.hops<=0){t.riders[i]=null;r.x=st.x;r.y=st.y;r.at=null;goInside(r,st.node,rand(.2,2))}}
    /* keep seats for people you sent to a stop further along */
    const free=K.cap-t.riders.filter(Boolean).length;let kept=0;for(const q of l.S)if(q.on&&q!==stop&&(q.s-p.s)*p.d>0)for(const g of groups)if(g.go&&g.node===q.st.node)for(const a of people)if(a.grp===g&&(a.st==='wait'||a.st==='walk'))kept++;
    const list=atDoor(st.x,st.y,st.node,o=>o===st,free?99:0);let open=evac?Math.max(0,Math.min(free-kept,Math.round(K.cap*calm(list,st.x,st.y))-t.riders.filter(r=>r&&!r.grp).length)):free,n=0;for(const a of list){if(n>=free)break;if(!a.ord&&open--<=0)continue;let k=0;while(t.riders[k])k++;getOn(a);t.riders[k]=a;a.st='ride';a.t=t;a.k=k;a.hops=1+(rnd()*4|0);n++}t.dwell+=n*.09}
  if(t.last&&Math.abs(t.last.s-tpos(t).s)>len+1)t.last=null;
  /* off the edge of the picture: everyone aboard is out, and the train rests before it comes back */
  if(u0<L&&t.u>=L||t.u>=2*L){t.u=t.u>=2*L?0:L;t.last=null;t.v=0;t.dwell=K.layover;for(const x of l.X)if(x.lock.by===t)x.lock.by=null;for(const r of t.riders)if(r){if(evac)freed(r,'train');else{r.at=null;goInside(r,homes[rnd()*homes.length|0].node,rand(3,12))}}t.riders=[]}}
function moveCrossings(dt){const len=trainLen();for(const l of lines)for(const x of l.X){let on=0,dx=0,dy=0;for(const t of x.o.trains){const p=tpos(t),h=(p.s-x.os)*p.d;if(h>-Z.tW&&h<len+Z.tW*.6){on=1;const c=t.cars[1]||t.cars[0],k=.4+.6*Math.min(1,t.v/7);dx=c.ux*k;dy=c.uy*k}}
    if(on||x.live){const A=Z.tW*1.9;x.vx+=((dx*A-x.ax)*60-x.vx*4)*dt;x.vy+=((dy*A-x.ay)*60-x.vy*4)*dt;x.ax+=x.vx*dt;x.ay+=x.vy*dt;const G=(Z.tW*.5+Z.line*.9+px(2))/x.sn;x.gap=on?G:Math.max(0,x.gap-G*1.9*dt);x.live=on||x.gap>0||hyp(x.ax,x.ay)>Z.tW*.03||hyp(x.vx,x.vy)>Z.tW*.1;if(!x.live)x.ax=x.ay=x.vx=x.vy=0}}}

/* ---------- elastic lines: pull a line onto a station and it hooks there like a pin ---------- */
let elastic=false;const EM=240;
/* a smooth band through its two shores and every pin between them */
function band(P){const o=[];for(let i=0;i<P.length-1;i++){const a=P[Math.max(0,i-1)],p=P[i],q=P[i+1],z=P[Math.min(P.length-1,i+2)],L=hyp(q[0]-p[0],q[1]-p[1]),t=(u,v,w)=>{const x=w[0]-u[0],y=w[1]-u[1],m=hyp(x,y)||1;const f=L*clamp(1.12-L/38,.52,1);return[x/m*f,y/m*f]},A=t(a,p,q),B=t(p,q,z);for(let j=0;j<14;j++){const s=j/14,s2=s*s,s3=s2*s,h1=2*s3-3*s2+1,h2=s3-2*s2+s,h3=-2*s3+3*s2,h4=s3-s2;o.push([h1*p[0]+h2*A[0]+h3*q[0]+h4*B[0],h1*p[1]+h2*A[1]+h3*q[1]+h4*B[1]])}}o.push(P[P.length-1]);return o}
function shape_(l,K2){const P=K2.map(k=>k.p);const C=band(P),L=[0];for(let i=1;i<C.length;i++)L.push(L[i-1]+hyp(C[i][0]-C[i-1][0],C[i][1]-C[i-1][1]));
  const len=L[L.length-1],bx=new Float32Array(EM+1),by=new Float32Array(EM+1);let j=0;for(let i=0;i<=EM;i++){const s=len*i/EM;while(j<L.length-2&&L[j+1]<s)j++;const f=(s-L[j])/(L[j+1]-L[j]||1);bx[i]=C[j][0]+(C[j+1][0]-C[j][0])*f;by[i]=C[j][1]+(C[j+1][1]-C[j][1])*f}return{len,bx,by}}
const nearOn=(l,x,y,from=0,to=EM)=>{let m=1e9,k=0;for(let i=Math.max(0,from|0);i<=Math.min(EM,to);i++){const s=(l.bx[i]-x)**2+(l.by[i]-y)**2;if(s<m){m=s;k=i}}return k};
/* give a line a new shape: what you see keeps its place and springs over to the new one */
function restring(l,K2,extra){const g=shape_(l,K2),old=l.len,heads=l.trains.map(t=>{const p=tpos(t);return{p,end:t.u===0||t.u===old,o:{...lp(l,p.s,{})}}});
  for(let i=0;i<=EM;i++){l.dx[i]=l.x[i]-g.bx[i];l.dy[i]=l.y[i]-g.by[i]}l.bx=g.bx;l.by=g.by;l.len=g.len;l.thin=clamp(Math.sqrt(l.rest/l.len),.6,1);l.busy=true;
  if(extra){const k=nearOn(l,extra[0],extra[1]);for(let i=-3;i<=3;i++)if(l.dx[k+i]!==undefined){l.dx[k+i]=l.dy[k+i]=0;l.vx[k+i]=l.vy[k+i]=0}}
  heads.forEach((h,i)=>{const t=l.trains[i],f=h.p.s/old*EM,k=nearOn(l,h.o.x,h.o.y,f-60,f+60);t.u=h.end?(t.u?l.len:0):h.p.d>0?clamp(k/EM*l.len,.01,l.len-.01):2*l.len-clamp(k/EM*l.len,.01,l.len-.01)});
  l.knots=K2;const last=l.trains.map(t=>t.last&&t.last.st);for(const s of stations)s.L=s.L.filter(q=>q.l!==l);const keep=new Map(l.S.map(q=>[q.st,q.on]));l.S=[];let from=0;for(const k of K2){const i=nearOn(l,k.p[0],k.p[1],from,from+90);from=k.i=i;if(k.st===undefined)continue;const st=stations[k.st],q={s:i/EM*l.len,st,on:keep.has(st)?keep.get(st):true,l};l.S.push(q);st.L.push(q)}l.trains.forEach((t,i)=>{t.last=last[i]&&l.S.find(q=>q.st===last[i])||null});
  cross(l);settle(l)}
/* where this line meets the others now */
function cross(l){for(const o of lines){if(o===l)continue;const was=l.X.filter(x=>x.o===o),wasO=o.X.filter(x=>x.o===l);l.X=l.X.filter(x=>x.o!==o);o.X=o.X.filter(x=>x.o!==l);const a=l,b=o;let n=0;for(let p=0;p<a.m;p++)for(let q=0;q<b.m;q++){const A=a.bx[p],B=a.by[p],C=b.bx[q],D=b.by[q];if(Math.abs(A-C)>1.8||Math.abs(B-D)>1.8)continue;const rx=a.bx[p+1]-A,ry=a.by[p+1]-B,sx=b.bx[q+1]-C,sy=b.by[q+1]-D,z=rx*sy-ry*sx,m=hyp(rx,ry)*hyp(sx,sy)||1;if(Math.abs(z)/m<.09)continue;const t=((C-A)*sy-(D-B)*sx)/z,v=((C-A)*ry-(D-B)*rx)/z;if(t<0||t>=1||v<0||v>=1)continue;
      const s=(p+t)*a.len/a.m,os=(q+v)*b.len/b.m,sn=clamp(Math.abs(z)/m,.35,1),u=was[n],w=wasO[n],lock=u?u.lock:{by:null},f=x=>x?{ax:x.ax,ay:x.ay,vx:x.vx,vy:x.vy,gap:x.gap,live:x.live}:{ax:0,ay:0,vx:0,vy:0,gap:0};a.X.push({s,o:b,os,lock,sn,...f(u)});b.X.push({s:os,o:a,os:s,lock,sn,...f(w)});n++}}}
function settle(l){for(let i=0;i<=EM;i++){l.x[i]=l.bx[i]+l.dx[i];l.y[i]=l.by[i]+l.dy[i]}for(let i=0;i<=EM;i++){const a=Math.max(0,i-1),b=Math.min(EM,i+1),m=hyp(l.x[b]-l.x[a],l.y[b]-l.y[a])||1;l.nx[i]=-(l.y[b]-l.y[a])/m;l.ny[i]=(l.x[b]-l.x[a])/m}}
function twang(dt){let mv=false;if(!elastic)return mv;for(const l of lines){if(!l.busy)continue;let e=0;const h=dt/4,n=EM;for(let r=0;r<4;r++){for(let i=1;i<n;i++){l.vx[i]+=(-95*l.dx[i]+850*((l.dx[i-1]+l.dx[i+1])/2-l.dx[i])-3.6*l.vx[i])*h;l.vy[i]+=(-95*l.dy[i]+850*((l.dy[i-1]+l.dy[i+1])/2-l.dy[i])-3.6*l.vy[i])*h}for(let i=1;i<n;i++){l.dx[i]+=l.vx[i]*h;l.dy[i]+=l.vy[i]*h}}for(let i=1;i<n;i++)e=Math.max(e,Math.abs(l.dx[i])+Math.abs(l.dy[i]),(Math.abs(l.vx[i])+Math.abs(l.vy[i]))*.1);if(e<.03){l.dx.fill(0);l.dy.fill(0);l.vx.fill(0);l.vy.fill(0);l.busy=false}else mv=true;settle(l)}return mv}
/* the two kinds of game. Fixed keeps the subway as drawn; elastic starts with bare lines and empty stations */
function setElastic(on){if(on===elastic)return;elastic=on;for(const s of stations)s.L=[];
  for(const l of lines){const f=l.trains.map(t=>t.u/(2*l.len));if(on){l.fixed=l.fixed||{len:l.len,m:l.m,x:l.x,y:l.y,nx:l.nx,ny:l.ny,S:l.S,X:l.X};const F=l.fixed,on2=new Map(F.S.map(q=>[q.st.i,q.on])),pt=s=>{const u=clamp(s/F.len*F.m,0,F.m-.001),i=u|0,f=u-i;return[F.x[i]+(F.x[i+1]-F.x[i])*f,F.y[i]+(F.y[i+1]-F.y[i])*f]};
      /* exactly the shape and stops of the drawn line */
      const Kn=[{s:0},{s:F.len}];for(const q of F.S)Kn.push({s:q.s,st:q.st.i});for(let s=5;s<F.len-3;s+=5)if(!F.S.some(q=>Math.abs(q.s-s)<2.6))Kn.push({s});Kn.sort((a,b)=>a.s-b.s);for(const k of Kn)k.p=pt(k.s);
      l.m=EM;for(const k of['dx','dy','vx','vy'])l[k]=new Float32Array(EM+1);const g=shape_(l,Kn);l.bx=g.bx;l.by=g.by;l.len=l.rest=g.len;l.x=new Float32Array(EM+1);l.y=new Float32Array(EM+1);l.nx=new Float32Array(EM+1);l.ny=new Float32Array(EM+1);l.S=F.S.map(q=>({st:q.st,on:on2.get(q.st.i)}));l.X=[];l.thin=1;l.busy=false;settle(l);l.knots=Kn}
    else{Object.assign(l,l.fixed);l.thin=1;for(const q of l.S)q.st.L.push(q);for(const x of l.X)Object.assign(x,{ax:0,ay:0,vx:0,vy:0,gap:0,live:0})}
    l.trains.forEach((t,i)=>{t.u=f[i]*2*l.len;t.last=null;t.dwell=0});for(const x of l.X)x.lock.by=null}
  if(on)for(const l of lines)restring(l,l.knots);for(const t of trains)placeTrain(t);redo=true}
/* open the line at a place: what stays on either side, and the shape points in between that give way */
function openAt(l,at_,pin){const K2=l.knots,own=pin!==undefined?K2[pin]:null;let a=(own?pin:at_)-1,b=own?pin+1:at_;const mid=own?own.i:(K2[Math.max(0,a)].i+K2[Math.min(K2.length-1,b)].i)/2,soft=k=>k&&k.st===undefined&&k.p[0]>9&&k.p[0]<91&&Math.abs(k.i-mid)/EM*l.len<30;while(a>0&&soft(K2[a]))a--;while(b<K2.length-1&&soft(K2[b]))b++;
  return{left:K2.slice(0,a+1),right:K2.slice(b),span:[...K2.slice(a+1,own?pin:at_),...(own&&own.gone||[]),...K2.slice(own?pin+1:at_,b)]}}

/* ---------- where is land, where is water ---------- */
const GS=1,GX=-24,GY=0,GW=148,GH=218,ground=new Uint8Array(GW*GH),room=new Uint8Array(GW*GH);
const gcell=(x,y)=>clamp((y-GY)/GS|0,0,GH-1)*GW+clamp((x-GX)/GS|0,0,GW-1),cxy=c=>[GX+(c%GW+.5)*GS,GY+((c/GW|0)+.5)*GS];
MAP.land.forEach((g,k)=>{for(let t=0;t<g.t.length;t+=3){const[a,b,c]=[0,1,2].map(i=>g.p[g.t[t+i]]),x0=Math.max(0,(Math.min(a[0],b[0],c[0])-GX)|0),x1=Math.min(GW-1,Math.max(a[0],b[0],c[0])-GX+1|0),y0=Math.max(0,Math.min(a[1],b[1],c[1])|0),y1=Math.min(GH-1,Math.max(a[1],b[1],c[1])+1|0),A=(b[0]-a[0])*(c[1]-a[1])-(c[0]-a[0])*(b[1]-a[1]);if(!A)continue;for(let j=y0;j<=y1;j++)for(let i=x0;i<=x1;i++){const x=GX+i+.5,y=GY+j+.5,u=((b[0]-x)*(c[1]-y)-(c[0]-x)*(b[1]-y))/A,v=((c[0]-x)*(a[1]-y)-(a[0]-x)*(c[1]-y))/A;if(u>=-.001&&v>=-.001&&u+v<=1.001)ground[j*GW+i]=k+1}}});
const onLand=(x,y)=>ground[gcell(x,y)];   // 0 water, 1 island, 2 west shore, 3 east shore
{let Q=[];for(let i=0;i<GW*GH;i++)if(ground[i])Q.push(i);else room[i]=9;for(let d=1;d<6;d++){const N=[];for(const c of Q)for(const o of[1,-1,GW,-GW]){const n=c+o;if(n>=0&&n<GW*GH&&room[n]===9){room[n]=d;N.push(n)}}Q=N}}
const coast=[[],[]];for(let i=0;i<GW*GH;i++)if(room[i]===2){const[x,y]=cxy(i);if(x<-6||x>106||y<24||y>205)continue;let isl=0,main=0;for(let a=-3;a<=3;a++)for(let b=-3;b<=3;b++){const g=onLand(x+a,y+b);if(g===1)isl=1;if(g>1)main=1}if(isl)coast[0].push([x,y]);if(main)coast[1].push([x,y])}
const nearCoast=(k,x,y)=>{let b=1e9,r=null;for(const p of coast[k]){const d=(p[0]-x)**2+(p[1]-y)**2;if(d<b){b=d;r=p}}return r.slice()};
const nearSea=(x,y)=>{let c=gcell(x,y);if(room[c]>1)return c;let b=1e9,k=c;for(let i=0;i<GW*GH;i++)if(room[i]>1){const[a,d]=cxy(i),m=(a-x)**2+(d-y)**2;if(m<b){b=m;k=i}}return k};
const sG=new Float32Array(GW*GH),sF=new Int32Array(GW*GH),sD=new Uint8Array(GW*GH);
function sail(x0,y0,x1,y1){const a=nearSea(x0,y0),b=nearSea(x1,y1);sG.fill(1e9);sF.fill(-1);sD.fill(0);hq.length=hf.length=0;sG[a]=0;const bx=b%GW,by=b/GW|0,h=c=>hyp(c%GW-bx,(c/GW|0)-by);hpush(a,h(a));
  while(hq.length){const c=hpop();if(sD[c])continue;sD[c]=1;if(c===b)break;for(let k=0;k<8;k++){const o=[1,-1,GW,-GW,GW+1,GW-1,-GW+1,-GW-1][k],n=c+o;if(n<0||n>=GW*GH||room[n]<2||sD[n])continue;const g=sG[c]+(k<4?1:1.414)*(1+Math.max(0,4-room[n])*.35);if(g<sG[n]){sG[n]=g;sF[n]=c;hpush(n,g+h(n))}}}
  let P=[];for(let c=b;c>=0;c=sF[c])P.push(cxy(c));P.reverse();if(P.length<2)P=[cxy(a),cxy(b)];return P}

/* ---------- ferries and helicopters: each has a route you can shape ---------- */
const craft=[],NP=36;
function resample(P,n){const L=[0];for(let i=1;i<P.length;i++)L.push(L[i-1]+hyp(P[i][0]-P[i-1][0],P[i][1]-P[i-1][1]));const T2=L[L.length-1]||1,o=[];let j=0;for(let i=0;i<n;i++){const d=T2*i/(n-1);while(j<L.length-2&&L[j+1]<d)j++;const f=(d-L[j])/((L[j+1]-L[j])||1);o.push([P[j][0]+(P[j+1][0]-P[j][0])*f,P[j][1]+(P[j+1][1]-P[j][1])*f])}return o}
function measure(P){const L=[0];for(let i=1;i<P.length;i++)L.push(L[i-1]+hyp(P[i][0]-P[i-1][0],P[i][1]-P[i-1][1]));P.L=L;P.len=L[L.length-1];return P}
/* through its two ends and whatever bends you gave it */
function routeOf(v,pts){let P=[];if(v.kind==='boat'){for(let i=0;i<pts.length-1;i++){const s=sail(...pts[i],...pts[i+1]);P.push(...(i?s.slice(1):s))}P=resample(P,NP)}else{for(let i=0;i<pts.length-1;i++){const a=pts[Math.max(0,i-1)],b=pts[i],c=pts[i+1],d=pts[Math.min(pts.length-1,i+2)];for(let k=0;k<12;k++){const t=k/12;P.push([0,1].map(m=>.5*(2*b[m]+(c[m]-a[m])*t+(2*a[m]-5*b[m]+4*c[m]-d[m])*t*t+(3*b[m]-a[m]-3*c[m]+d[m])*t**3)))}}P.push(pts[pts.length-1]);P=resample(P,NP)}
  for(let r=0;r<(v.kind==='boat'?4:1);r++)P=P.map((p,i)=>{if(!i||i===P.length-1)return p;const q=[(P[i-1][0]+2*p[0]+P[i+1][0])/4,(P[i-1][1]+2*p[1]+P[i+1][1])/4];return v.kind==='boat'&&onLand(...q)?p:q});return measure(resample(P,NP))}
function lay(v){v.path=routeOf(v,[v.A,...v.via,v.B]);if(!v.show)v.show=v.path.map(p=>[p[0],p[1],0,0]);const n=nearNode(...v.A);v.pick={board:true,node:n,q:v.pick?v.pick.q:0};v.side=onLand(...v.B)||(v.B[0]<50?2:3)}
function addCraft(kind,A,B,f){const v={kind,cap:kind==='boat'?8:3,A:kind==='boat'?nearCoast(0,...A):A,B:kind==='boat'?nearCoast(1,...B):B,via:[],riders:[],ux:1,uy:0,v:0,st:'go',to:'b',s:0,big:1};lay(v);v.leg=v.path;v.s=f*v.path.len;v.x=v.A[0];v.y=v.A[1];craft.push(v);return v}
addCraft('boat',[21,90],[14,108],.3);addCraft('boat',[38,134],[30,146],.6);addCraft('boat',[79,90],[87,106],.2);addCraft('boat',[62,134],[71,146],.5);
addCraft('heli',[44,70],[2,92],.4);addCraft('heli',[60,122],[99,124],.7);
const rev=P=>measure(P.slice().reverse().map(p=>[p[0],p[1]]));
function send(v,to){v.to=to;const e=to==='b'?v.B:v.A,f=to==='b'?v.A:v.B;v.leg=hyp(v.x-f[0],v.y-f[1])<1.5?(to==='b'?v.path:rev(v.path)):routeOf(v,[[v.x,v.y],e]);v.s=0;v.st='go'}
function turn(v,dx,dy,k){const m=hyp(dx,dy);if(m<1e-4)return;let x=v.ux+(dx/m-v.ux)*k,y=v.uy+(dy/m-v.uy)*k;const q=hyp(x,y);if(q<.05){x=-v.uy;y=v.ux}const r=hyp(x,y);v.ux=x/r;v.uy=y/r}
function moveCraft(v,dt){if(v.st==='sink'){v.w-=dt;v.big*=1-dt*.7;return}
  if(v.st==='load'){v.w-=dt;v.v=0;if(v.to==='a'&&v.riders.length<v.cap){const L=atDoor(NX[v.pick.node],NY[v.pick.node],v.pick.node,o=>o.board&&o.node===v.pick.node,evac?99:v.cap-v.riders.length,v.x,v.y).slice(0,99);let open=evac?Math.round(v.cap*calm(L))-v.riders.filter(r=>!r.grp).length:99;for(const p of L){if(v.riders.length>=v.cap)break;if(!p.ord&&open--<=0)continue;p.bx=p.x;p.by=p.y;p.bt=T;getOn(p);p.st='fly';v.riders.push(p);v.w=Math.max(v.w,.7)}if(v.riders.length>=v.cap)v.w=Math.min(v.w,.75)}
    if(v.w<0&&!(evac&&v.to==='a'&&(!v.riders.length||v.riders.length<2&&v.w>-8)))send(v,v.to==='a'?'b':'a');return}
  const P=v.leg,left2=P.len-v.s,top=v.kind==='boat'?(evac?5.4:3.6):(evac?9.5:7);v.v+=clamp(Math.min(top,Math.sqrt(2*7*Math.max(0,left2))+.5)-v.v,-25*dt,6*dt);v.s=Math.min(P.len,v.s+v.v*dt);let i=0;while(i<P.length-2&&P.L[i+1]<v.s)i++;const f=(v.s-P.L[i])/((P.L[i+1]-P.L[i])||1),a=P[i],b=P[i+1];v.x=a[0]+(b[0]-a[0])*f;v.y=a[1]+(b[1]-a[1])*f;turn(v,b[0]-a[0],b[1]-a[1],Math.min(1,dt*5));
  if(left2<.08){if(v.to==='b'){for(const p of v.riders){if(evac){p.x=v.x;p.y=v.y;freed(p,v.kind)}else goInside(p,homes[rnd()*homes.length|0].node,rand(3,9))}v.riders=[]}v[v.to==='a'?'ghostA':'ghostB']=0;v.st='load';v.w=v.to==='a'?2.4:1.1}}
/* the route on screen swings after the real one, like a noodle */
function noodles(dt){let mv=false;for(const v of craft){const S=v.show,n=S.length;for(let r=0;r<2;r++){const h=dt/2;for(let i=0;i<n;i++){const p=S[i],t=v.path[i],a=S[Math.max(0,i-1)],b=S[Math.min(n-1,i+1)],e=i===0||i===n-1?260:70;p[2]+=((t[0]-p[0])*e+((a[0]+b[0])/2-p[0])*160-p[2]*7)*h;p[3]+=((t[1]-p[1])*e+((a[1]+b[1])/2-p[1])*160-p[3]*7)*h}for(const p of S){p[0]+=p[2]*h;p[1]+=p[3]*h;if(hyp(p[2],p[3])>.25)mv=true}}}return twang(dt)||mv}

/* ---------- people ---------- */
const people=[],cars=[];let left=K.time,evac=false,speed=1,evT=0,safe=0,lost=0,goal0=0,redo=true,front=-9,T=0,shake=0,alarm=0;const tally={};
const cntP=new Uint16Array(ne),cntC=new Float32Array(ne),cntS=new Uint16Array(ne);
const allD=new Float64Array(nn),allN=new Int32Array(nn),onD=new Float64Array(nn),onN=new Int32Array(nn),carD=new Float64Array(nn),carN=new Int32Array(nn);
for(const b of blocks){let c=0;b.node=-1;for(const e of b.e)if(rnd()<1/++c)b.node=ea[e];if(b.node<0)b.node=nearNode(...b.c)}
const streetE=[];for(let i=0;i<ne;i++)if(!isX(i))streetE.push(i);
const newP=(x,y)=>({r:rand(.88,1.14),k0:rnd(),sp:rand(.78,1.24),side:rnd()<.5?1:-1,lat:rand(.15,.85),x,y,st:'in',w:0,n:0,wild:0});
const unmark=p=>{p.ord=p.grp=null;p.halt=0};
function goInside(p,n,w){unmark(p);p.st='in';p.n=n;p.w=w;p.path=null;p.e=undefined}
function stroll(p,n){if(p.ord)return follow(p,n);p.n=n;p.path=null;p.pi=0;p.at=null;const g=p.g;if(g&&g.n===n&&g.P&&T-g.t<8&&!(shut[g.P[0]]&1)){p.path=g.P;p.at=g.a;stepOn(p,n);return}const r=rnd();let goal=-1;if(r<.22){let b=1e9,s=null;for(const q of stations)if(q.L.some(k=>k.on)){const d=hyp(q.x-NX[n],q.y-NY[n])+rnd()*22;if(d<b){b=d;s=q}}if(s){goal=s.node;p.at=s}}else if(r<.29){const v=craft[rnd()*craft.length|0];goal=v.pick.node;p.at=v.pick}
  if(goal<0){for(let k=0;k<6;k++){const e=streetE[rnd()*streetE.length|0];if(hyp(NX[ea[e]]-NX[n],NY[ea[e]]-NY[n])<34){goal=ea[e];break}}}if(goal<0||goal===n){p.at=null;goInside(p,n,1);return}const P=way(n,goal,1);if(!P||!P.length){p.at=null;goInside(p,n,2);return}p.path=P;p.pi=0;if(g)Object.assign(g,{n,P,a:p.at,t:T});stepOn(p,n)}
function stepOn(p,n){p.n=n;const e=p.path[p.pi];if(e===undefined){if(p.at)waitAt(p,p.at,n);else goInside(p,n,rand(1,7));return}if(shut[e]&1){stroll(p,n);return}p.pi++;setE(p,e,n)}
function setE(p,e,n){if(p.st==='walk'&&p.e!==undefined&&cntP[p.e])cntP[p.e]--;cntP[e]++;p.e=e;p.d=ea[e]===n?1:0;p.s=0;p.st='walk';p.hold=0}
function queueSpot(p){const A=adj[p.n].filter(e=>!isX(e)),e=A[rnd()*A.length|0];if(e===undefined){p.tx=NX[p.n];p.ty=NY[p.n];return}const s=rnd()*Math.min(eL[e],.8+p.at.q*.42),o=at(e,ea[e]===p.n?s:eL[e]-s,tmp),w=(rnd()*2-1)*eh[e]*.85;p.tx=o.x-o.uy*w;p.ty=o.y+o.ux*w}
function waitAt(p,o,n){p.st='wait';p.at=o;p.n=n;p.w=evac?rand(18,45):rand(15,40);o.q++;queueSpot(p)}
/* what everyone wants once the siren goes: the nearest way off. They know nothing about the crowds ahead */
function fields(){const ex=[];for(let i=0;i<nn;i++)if(isExit[i])ex.push([i,0]);const S=ex.slice();for(const v of craft)if(v.st!=='sink'&&NY[v.pick.node]>front)S.push([v.pick.node,9]);for(const s of stations)if(s.y>front+4&&s.L.some(q=>q.on))S.push([s.node,12]);
  const c=e=>eL[e]*(eh[e]>.8&&!isX(e)?.8:1)+(gateOf.has(e)?1:0);spread(allD,allN,S,1,c);spread(onD,onN,ex,1,c);spread(carD,carN,ex,2)}
const dens=e=>(cntP[e]+(isX(e)?0:cntC[e]*.7))/area[e];
const mixed=e=>cntP[e]>1&&cntC[e]>.9,flow=new Float32Array(ne);
/* wrecks are towed off a crossing that is closed to cars */
let tow=0;function towing(dt){if((tow-=dt)>0)return;tow=1.6;for(const e of crossings)if(shut[e]&2){const i=cars.findIndex(c=>c.e===e&&(c.st==='wreck'||c.st==='go'&&c.v<.6));if(i>=0){const k=cars[i];if(k.st==='go')wreck(k);cars.splice(i,1)}}}
/* tell the player what is wrong and what fixes it */
const told={};let quiet=6;function coach(dt){quiet-=dt;for(const e of crossings){const j=mixed(e);flow[e]=clamp(flow[e]+(j?dt:-dt*2),0,3);if(quiet<0&&flow[e]>2.5&&!wet[e]&&!told[e]){told[e]=1;quiet=9;say(`Cars and people are jamming the ${en[e].toLowerCase()}. Tap No cars, then tap it.`,7)}if(told[e]===1&&shut[e]&3&&!cntC[e]&&cntP[e]>1){told[e]=2;if(quiet<4){quiet=7;say(`The ${en[e].toLowerCase()} is moving.`,3)}}}}
function count(){cntP.fill(0);cntC.fill(0);cntS.fill(0);for(const p of people)if(p.st==='walk'){cntP[p.e]++;if(p.slow)cntS[p.e]++}for(const c of cars)if(c.st!=='out'&&c.st!=='home')cntC[c.e]+=c.st==='wreck'?(isX(c.e)?1.4:c.aside>=1?.4:1.2):c.bus?2:1}
/* people travel in clumps: the first one to a corner chooses, the rest follow */
function flee(p,n){if(p.ord)return follow(p,n);const g=p.g;if(g&&!isExit[n]&&g.n===n&&T-g.t<9){if(g.at){if(g.at.q<24){waitAt(p,g.at,n);return}}else if(g.e>=0&&!wet[g.e]&&!(shut[g.e]&1)){p.path=null;p.n=n;if(dens(g.e)>K.jam*1.5&&p.st==='walk'){p.hold=1;return}p.wild=g.w;setE(p,g.e,n);return}}
  fleeOne(p,n);if(g){if(p.st==='walk'&&!p.hold)Object.assign(g,{n,e:p.e,at:null,t:T,w:p.wild});else if(p.st==='wait')Object.assign(g,{n,e:-1,at:p.at,t:T})}}
function fleeOne(p,n){p.n=n;p.path=null;if(isExit[n]){p.x=NX[n];p.y=NY[n];freed(p,en[adj[n][0]].toLowerCase());return}
  /* blind panic: run anywhere */
  if(p.wild>0){p.wild--;const A=adj[n].filter(e=>!(shut[e]&1)&&!wet[e]&&!isX(e)&&dens(e)<K.jam);if(A.length){setE(p,A[rnd()*A.length|0],n);return}}
  if(!p.walks||onD[n]>1e8){for(const s of stations)if(s.node===n&&s.y>front+4&&s.q<24&&s.L.some(q=>q.on)&&(allN[n]<0||rnd()<.45)){waitAt(p,s,n);return}for(const v of craft)if(v.pick.node===n&&v.st!=='sink'&&(allN[n]<0||rnd()<.6)){waitAt(p,v.pick,n);return}}
  const only=p.walks&&onD[n]<1e8,D=only?onD:allD,N=only?onN:allN;let e=N[n];if(e<0){p.st='mill';p.w=rand(.4,1.4);p.wild=rnd()<.5?3:0;return}
  if(rnd()<.25||dens(e)>K.jam)for(const a of adj[n])if(a!==e&&!(shut[a]&1)&&!wet[a]&&D[other(a,n)]+eL[a]*.3<D[n]&&rnd()<.6)e=a;
  if(dens(e)>K.jam&&p.st==='walk'&&(isX(e)||rnd()>.02)){p.hold=1;if(rnd()<.004)p.wild=4;return}
  setE(p,e,n)}
function freed(p,how){unmark(p);p.st='out';p.at=null;p.t=null;safe++;tally[how]=(tally[how]||0)+1;if(how==='train'){p.st='gone';return}ashoreGrid(p)}
function lose(p){unmark(p);if(p.st==='wait'&&p.at)p.at.q--;p.at=null;p.st='swim';p.w=rand(3,9);lost++}
/* the shores are left blank, but people spread through them as if their streets were there */
const BU=8.5,BV=4.6,gA=[0,0,.16,-.14],gp=(k,i,j)=>{const c=Math.cos(gA[k]),s=Math.sin(gA[k]);return[i*BU*c-j*BV*s,i*BU*s+j*BV*c]};
function ashoreGrid(o){const k=o.k2=o.x<50?2:3,c=Math.cos(gA[k]),s=Math.sin(gA[k]),i0=Math.round((o.x*c+o.y*s)/BU),j0=Math.round((-o.x*s+o.y*c)/BV);let b=1e9;o.gi=i0;o.gj=j0;for(let i=-2;i<=2;i++)for(let j=-3;j<=3;j++){const[x,y]=gp(k,i0+i,j0+j);if(onLand(x,y)===k){const d=hyp(x-o.x,y-o.y);if(d<b){b=d;o.gi=i0+i;o.gj=j0+j}}}o.di=0;o.dj=1;o.ns=rnd()<.42?-1:1;o.go=rand(.25,.65);o.lx=(rnd()<.5?-1:1)*rand(.1,.6)}
function roam(o,dt,v){const k=o.k2,w=k===2?-1:1;let[tx,ty]=gp(k,o.gi,o.gj);if(o.dj)tx+=o.lx;else ty+=o.lx;const dx=tx-o.x,dy=ty-o.y,m=hyp(dx,dy),go=v*dt;if(m>go+.03){o.x+=dx/m*go;o.y+=dy/m*go;return m}
  o.x=tx;o.y=ty;const okk=(i,j)=>{const[x,y]=gp(k,i,j);return x<-22||x>122||y>214||onLand(x,y)===k};let di=0,dj=0;if(rnd()<o.go)di=w;else dj=o.ns;if(!okk(o.gi+di,o.gj+dj)){di=0;dj=o.ns;if(!okk(o.gi,o.gj+dj)){o.ns=-o.ns;dj=0;di=w}}o.di=di;o.dj=dj;o.gi+=di;o.gj+=dj}
function fillCity(){for(let i=0;i<46;i++){const e=streetE[rnd()*streetE.length|0],g={n:-1},sp=rand(.85,1.15),f=rnd();for(let k=0;k<3;k++){const p=newP(NX[ea[e]],NY[ea[e]]);p.g=g;p.sp=sp;p.side=k&1?1:-1;people.push(p);p.fresh=1;stroll(p,ea[e]);if(p.st==='walk')p.s=clamp(f*eL[p.e]+k*.9,0,eL[p.e])}}
  for(let i=0;i<46;i++){const e=streetE[rnd()*streetE.length|0],c={bus:i%12===0,v:0,w:0,tone:rnd(),x:0,y:0,ux:1,uy:0,sp:rand(.85,1.15),fresh:1,k:i%12===0?3:1,st:'go',path:[],pi:0};cars.push(c);c.e=e;c.d=rnd()<.5?1:0;c.s=rnd()*eL[e]}
  let n=K.people-people.length-cars.reduce((a,c)=>a+c.k,0);const big2=homes.filter(b=>b.k),plain=homes.filter(b=>!b.k),want={hospital:64,school:50,church:20};for(const b of big2){b.n=want[b.k];n-=b.n}const A=plain.reduce((a,b)=>a+b.a*(.6+b.shade),0);let used=0;for(const b of plain){b.n=Math.floor(n*b.a*(.6+b.shade)/A);used+=b.n}plain[0].n+=n-used;for(const b of homes){b.n0=b.n;for(let t=K.flood;t>0;t-=.5)if(fY(t)>b.y0-1){b.hit=t;break}}goal0=K.people}

/* ---------- the evacuation ---------- */
const fY=t=>{const k=clamp((K.flood-t)/K.flood,0,1);return k<=0?-9:50+106*k+3.2*Math.sin(k*42)+1.6*Math.sin(k*97)};
const trouble=[];
/* shelter in place: nobody leaves a covered block until you rub the colour off it */
let shelter=false,nag=-99;const pip=(P,x,y)=>{let r=false;for(let i=0,j=P.length-1;i<P.length;j=i++)if((P[i][1]>y)!==(P[j][1]>y)&&x<(P[j][0]-P[i][0])*(y-P[i][1])/(P[j][1]-P[i][1])+P[i][0])r=!r;return r};
const toPoly=(P,x,y)=>{if(pip(P,x,y))return 0;let b=1e9;for(let i=0,j=P.length-1;i<P.length;j=i++){const dx=P[i][0]-P[j][0],dy=P[i][1]-P[j][1],t=clamp(((x-P[j][0])*dx+(y-P[j][1])*dy)/(dx*dx+dy*dy||1),0,1);b=Math.min(b,hyp(P[j][0]+dx*t-x,P[j][1]+dy*t-y))}return b};
for(const b of blocks){b.held=false;b.tr=1e3;b.tx=b.c[0];b.ty=b.c[1];b.cars=[];b.back=0;b.wait=0;b.hit=0}
const nearHome=(x,y)=>{let d=1e9,r=homes[0];for(const b of homes){if(b.gone)continue;const q=hyp(b.c[0]-x,b.c[1]-y)-Math.sqrt(b.a)*.5;if(q<d){d=q;r=b}}return r};
function goHome(o){const b=nearHome(o.x,o.y);o.st='home';o.hb=b;o.path=[];o.e=o.car?o.e:undefined;let f=0;while(f<1&&!pip(b.p,o.x+(b.c[0]-o.x)*f,o.y+(b.c[1]-o.y)*f))f+=.1;f=Math.min(1,f+.1);o.tx=o.x+(b.c[0]-o.x)*f;o.ty=o.y+(b.c[1]-o.y)*f}
const homeward=(o,dt,v)=>{const dx=o.tx-o.x,dy=o.ty-o.y,m=hyp(dx,dy);if(m<=v*dt+.05)return true;o.x+=dx/m*v*dt;o.y+=dy/m*v*dt;return false};
function setShelter(on){shelter=on;if(on){for(const b of homes)if(!b.gone){b.held=true;b.tr=-1;b.broke=0}
    for(const p of people)if(!p.grp&&(p.st==='walk'&&!isX(p.e)||p.st==='mill'||p.st==='wait'&&!evac)){if(p.st==='wait')p.at.q--;p.at=null;goHome(p)}for(const c of cars)if(c.st==='go'&&!isX(c.e)){c.car=1;goHome(c)}}
  else for(const b of homes)if(b.held)release(b,b.c[0],b.c[1])}
function release(b,x,y,broke){if(!b.held)return;b.held=false;b.tx=x;b.ty=y;b.tr=.4;b.next=rand(0,.5);b.wait=rand(.2,1);if(broke){b.broke=1;b.rate*=2;if(T-nag>7){nag=T;say('Some people won\'t wait any longer. They are leaving on their own.',4.5)}}}
/* cars and strollers come back out of a block once it is open */
function reopen(dt){for(const b of homes){if(b.held||b.gone||!b.cars.length&&!(b.back>0&&!evac))continue;if((b.wait-=dt)>0)continue;b.wait=rand(.8,2.2);if(b.cars.length){const c=b.cars.pop(),e=b.e[rnd()*b.e.length|0];if(wet[e]){b.cars.push(c);continue}c.st='go';c.e=e;c.d=rnd()<.5?1:0;c.s=rnd()*eL[e];c.path=[];c.pi=0;c.v=0;c.w=0;c.x=b.c[0];c.y=b.c[1];cars.push(c)}
    else{const g={n:-1},sp=rand(.85,1.15);for(let k=0;k<3&&b.back>0&&b.n>0;k++){b.back--;b.n--;const p=newP(b.c[0],b.c[1]);p.g=g;p.sp=sp;p.n=b.node;p.side=k&1?1:-1;people.push(p);stroll(p,b.node);if(p.st==='walk')p.s=k*.9}}}}

/* circle a crowd, then tap where it should go */
const GCOL=['#F27A12','#E23F96','#12A4C6','#2BAE4A','#F2C200','#FFFFFF'].map(hex),groups=[];let active=null;
const canMark=p=>p.st==='walk'||p.st==='wait'||p.st==='mill'||p.st==='stand';
function circle(P){const M=people.filter(p=>canMark(p)&&pip(P,p.x,p.y));if(!M.length)return 0;const used=new Set(groups.map(g=>g.c));let k=0;while(k<GCOL.length-1&&used.has(k))k++;const g={c:k,ink:GCOL[k],poly:P.concat([P[0]]),go:false,t:T,node:-1,D:new Float64Array(nn),N:new Int32Array(nn),n:M.length};
  for(const p of M){if(p.st==='wait'){p.at.q--;p.at=null}if(p.st!=='walk'){p.st='stand';p.tx=p.x;p.ty=p.y;p.e=undefined}p.grp=g;p.ord=null;p.halt=1;p.path=null}groups.push(g);active=g;tidy();return M.length}
function sendGroup(g,kind,node,x,y){g.x=x===undefined?NX[node]:x;g.y=y===undefined?NY[node]:y;g.spot=0;
  g.v=kind==='pier'?craft.find(v=>v.pick.node===node&&v.st!=='sink'):null;g.kind=kind;g.node=node;g.go=true;g.t=T;spread(g.D,g.N,[[node,0]],1);let n=0;for(const p of people)if(p.grp===g){n++;p.halt=0;p.ord=g;p.wild=0;p.walks=0;p.hold=0;p.stay=0;if(p.st==='walk'){const a=p.d?eb[p.e]:ea[p.e],b=other(p.e,a);if(g.D[b]+p.s<g.D[a]+eL[p.e]-p.s){p.d=p.d?0:1;p.s=eL[p.e]-p.s;p.n=b}}else{p.e=undefined;follow(p,p.n)}}if(active===g)active=groups.filter(q=>!q.go).pop()||null;return n}
function follow(p,n){const o=p.ord;p.n=n;p.path=null;if(isExit[n]){if(evac){p.x=NX[n];p.y=NY[n];freed(p,en[adj[n][0]].toLowerCase())}else goInside(p,homes[rnd()*homes.length|0].node,rand(3,9));return}
  if(n===o.node){let w=null;if(o.kind==='pier'){const v=craft.find(v=>v.pick.node===n&&v.st!=='sink');w=v&&v.pick}else if(o.kind==='station'){w=stations.find(s=>s.node===n&&s.L.some(q=>q.on)&&!(evac&&s.y<front+4))}if(w){waitAt(p,w,n);p.w=240}else if(o.kind!=='corner'&&o.kind!=='spot'){unmark(p);evac?flee(p,n):stroll(p,n)}else{p.st='stand';p.e=undefined;gather(p,o)}return}
  const e=o.N[n];if(e<0||wet[e]||shut[e]&1){unmark(p);evac?flee(p,n):stroll(p,n);return}if(dens(e)>K.jam&&p.st==='walk'&&isX(e)){p.hold=1;return}setE(p,e,n)}
/* a place to stand close to the tap: on the ground, never inside a building or the water */
function gather(p,o){for(let k=0;k<30;k++){const i=o.spot++,r=.62*Math.sqrt(i),a=i*2.4,x=o.x+r*Math.cos(a),y=o.y+r*Math.sin(a);if(i>700)break;if(onLand(x,y)===1&&!inHouse(x,y)){p.tx=x;p.ty=y;return}}const a=rnd()*TAU;p.tx=NX[o.node]+Math.cos(a)*1.2;p.ty=NY[o.node]+Math.sin(a)*1.2}
const inHouse=(x,y)=>blocks.some(b=>b.k!=='park'&&x>b.x0&&x<b.x1&&y>b.y0&&y<b.y1&&pip(b.p,x,y));
function tidy(){for(const g of groups)if(g.go&&g.v){if(!craft.includes(g.v)||g.v.st==='sink'){const o=craft.find(v=>v.pick.node===g.node&&v.st!=='sink');if(o)g.v=o;else{g.v=null;say('That boat is gone. Send them somewhere else.',4);for(const p of people)if(p.grp===g&&canMark(p)){if(p.st==='wait'){p.at.q--;p.at=null}if(p.st!=='walk'){p.st='mill';p.w=rand(0,.5);p.e=undefined}unmark(p)}}}else if(g.v.pick.node!==g.node){g.node=g.v.pick.node;g.x=NX[g.node];g.y=NY[g.node];spread(g.D,g.N,[[g.node,0]],1);for(const p of people)if(p.grp===g&&(p.st==='wait'||p.st==='stand'||p.st==='mill')){if(p.st==='wait'&&p.at)p.at.q--;p.at=null;p.e=undefined;follow(p,p.n)}}}for(let i=groups.length;i--;){const g=groups[i];if(!people.some(p=>p.grp===g&&(canMark(p)||p.st==='ride'||p.st==='fly'))||!g.go&&T-g.t>40){for(const p of people)if(p.grp===g){unmark(p);if(p.st==='stand'){p.st='mill';p.w=rand(0,.6)}}if(active===g)active=null;groups.splice(i,1)}}}

function startEvac(){evac=true;evT=0;alarm=1;shake=1;count();fields();for(const p of people){p.wild=1+(rnd()*3|0);p.path=null;if(p.st==='in')p.w=rand(0,1.5);else if(p.st==='wait')p.w=rand(1,20);else if(p.st==='walk')p.at=null}for(const c of cars)c.w=0;for(const b of homes){b.next=rand(0,1.2);b.leave=b.k?b.hit+K.lead*{church:52,school:58,hospital:74}[b.k]:1e9;b.open=0;b.rate=b.k?b.n/(26*K.lead)/4.4:Math.max(.05,b.n/rand(35,120)/4.4);b.nv=rnd()<.65?rand(14,48):0}}
const late={};
function runEvac(dt){evT+=dt;alarm=Math.max(0,alarm-dt/14);count();const f=fY(left);if(f>front){front=f}
  let ch=redo;for(let e=0;e<ne;e++)if(!wet[e]){at(e,eL[e]*.5,tmp);if(tmp.y<front){wet[e]=1;ch=true}}if(ch||(evT*2|0)!==((evT-dt)*2|0)){fields();for(const g of groups)if(g.go)spread(g.D,g.N,[[g.node,0]],1);redo=false}
  /* everyone pours out. The holdouts wait */
  for(const b of homes){if(b.gone)continue;if(b.y1<front){b.gone=1;{const n=b.n+b.cars.reduce((a,c)=>a+c.k,0);lost+=n;for(let k=0;k<n;k++){const p=newP(b.c[0]+(rnd()-.5)*(b.x1-b.x0)*.8,b.c[1]+(rnd()-.5)*(b.y1-b.y0)*.7);p.st='swim';p.w=rand(4,10);people.push(p)}}b.cars=[];b.held=false;b.tr=1e3;continue}if(b.held){if(b.nv&&left<b.hit+b.nv){b.nv=0;release(b,b.c[0],b.c[1],true)}continue}if(b.n<=0||!b.rate)continue;if(b.k&&!b.open){if(left>b.leave)continue;b.open=1;if(!late[b.k]){late[b.k]=1;say({church:'The churches are finally leaving.',school:'The schools are finally leaving.',hospital:'The hospitals are finally leaving. They walk slowly.'}[b.k],4)}}b.next-=dt*b.rate*K.burst;
    if(b.next<0){b.next+=1;const e=b.e[rnd()*b.e.length|0];if(wet[e]||shut[e]&1&&rnd()<.7||cntP[e]>area[e]*(b.k?4:.8)){b.next=Math.max(b.next,.12);continue}const m=Math.min(b.n,3+(rnd()*4|0)),g={n:-1,t:0},s0=rnd()*eL[e],dr=rnd()<.5?1:0,sp=rand(.85,1.15)*(b.k==='hospital'?.5:b.k==='school'?.75:1),w=b.broke?2:b.k==='hospital'?0:rnd()*3|0;
      for(let k=0;k<m;k++){b.n--;const s=clamp(s0+(k-m/2)*.8,0,eL[e]);at(e,s,tmp);const p=newP(tmp.x+(b.c[0]-tmp.x)*.4,tmp.y+(b.c[1]-tmp.y)*.4);p.g=g;p.sp=sp;p.side=k&1?1:-1;p.lat=rand(.25,.7);p.st='walk';p.e=e;p.d=dr;p.s=dr?s:eL[e]-s;p.n=dr?eb[e]:ea[e];p.wild=w;if(b.k==='hospital')p.slow=1;if(b.k==='school')p.kid=1;people.push(p);cntP[e]++}}
    b.line=b.y0+(1-b.n/b.n0)*(b.y1-b.y0)}
  feel(dt);piers(dt);giveUp(dt);towing(dt);coach(dt);
  if((evT*3|0)!==((evT-dt)*3|0)){for(const p of people)if(p.y<front&&p.st!=='out'&&p.st!=='gone'&&p.st!=='swim'&&p.st!=='ride'&&p.st!=='fly'&&p.st!=='home')lose(p);for(const c of cars)if(c.y<front&&c.st!=='out'&&c.st!=='lost'){if(c.st!=='wreck'){lost+=c.k;for(let k=0;k<c.k;k++){const p=newP(c.x+rand(-.8,.8),c.y+rand(-.8,.8));p.st='swim';p.w=rand(4,10);people.push(p)}}c.st='lost';c.v=0}
    for(let i=people.length;i--;){const p=people[i];if(p.st==='gone'||p.st==='out'&&(p.x<-21||p.x>121||p.y>213)){people[i]=people[people.length-1];people.pop()}}for(let i=cars.length;i--;)if(cars[i].st==='out'&&(cars[i].x<-21||cars[i].x>121||cars[i].y>213))cars.splice(i,1)}}
/* a pier with too many people can't load. Left alone, they rush the boat and it goes down */
function piers(dt){trouble.length=0;for(const v of craft){if(v.st==='sink'){if(v.w<0){craft.splice(craft.indexOf(v),1);redo=true;if(sel===v)sel=null;for(const p of people)if(p.st==='wait'&&p.at.board&&p.at.node===v.pick.node&&!craft.some(c=>c.pick.node===p.at.node)){p.at=null;p.walks=1;p.st='mill';p.w=rand(0,1)}return}continue}
    let q=0;for(const p of people)if(p.st==='wait'&&!p.ord&&p.at.board&&p.at.node===v.pick.node)q++;const k=v.kind==='heli'?.8:1,here=v.st==='load'&&v.to==='a';v.full=q>K.pier*k;if(v.full){trouble.push([NX[v.pick.node],NY[v.pick.node],q>K.rush*k]);if(here&&!v.told){v.told=1;say(v.kind==='boat'?'Too many people at a ferry. Move its pickup.':'Too many people at a helicopter. Move its pickup.',4)}}else v.told=0;
    if(here&&q>K.rush*k){v.rush=(v.rush||0)+dt;if(v.rush>8){v.st='sink';v.w=2.2;v.full=false;shake=Math.max(shake,.6);for(const p of v.riders){p.e=undefined;p.walks=1;p.x=NX[v.pick.node];p.y=NY[v.pick.node];p.st='mill';p.w=rand(0,1);p.n=v.pick.node}v.riders=[];say(v.kind==='boat'?'The crowd rushed a ferry. It sank.':'The crowd rushed a helicopter. It is wrecked.',4)}}else v.rush=0}}
function wreck(c){c.st='wreck';c.v=0;c.aside=0;for(let k=0;k<c.k;k++){const p=newP(c.x,c.y);p.st='walk';p.e=c.e;p.d=c.d;p.s=clamp(c.s+rand(-1,1),0,eL[c.e]);p.n=c.d?eb[c.e]:ea[c.e];p.wild=1;people.push(p)}}
function giveUp(dt){for(const c of cars){if(c.st==='wreck'){c.aside=Math.min(1,c.aside+dt/12);continue}if(c.st==='go'&&c.w>K.giveup+c.tone*9)wreck(c)}}
const leftIn=()=>Math.max(0,goal0-safe-lost);
function step(dt){T+=dt;shake=Math.max(0,shake-dt*.7);if(evac)runEvac(dt);else if(redo){for(const g of groups)if(g.go)spread(g.D,g.N,[[g.node,0]],1);redo=false}reopen(dt);if((T*2|0)!==((T-dt)*2|0)){tidy();if(!evac)for(let i=people.length;i--;)if(people[i].st==='gone'){people[i]=people[people.length-1];people.pop()}}for(const t of trains){moveTrain(t,dt);placeTrain(t)}moveCrossings(dt);moveCars(dt);movePeople(dt);for(const v of craft.slice())moveCraft(v,dt)}
const gateOpen=g=>((T+g.t0)%10)<5;
function movePeople(dt){for(const p of people){
    if(p.st==='ride'){const c=p.t.cars[p.k%4],h=boil*7.3+p.k0*99,A=((p.k>3?-.23:.23)+.03*Math.sin(h))*Z.tL,B=.07*Math.cos(h*1.7)*Z.tW;p.x=c.x+c.ux*A-c.uy*B;p.y=c.y+c.uy*A+c.ux*B;p.fresh=1;continue}
    if(p.st==='fly'||p.st==='gone')continue;
    if(p.st==='out'){roam(p,dt,1.7*p.sp);continue}
    if(p.st==='swim'){p.w-=dt;p.y+=dt*.8*p.sp;p.x+=Math.sin(T*2+p.k0*9)*dt*.5;if(p.w<0)p.st='gone';continue}
    if(p.st==='in'){if((p.w-=dt)<0){p.fresh=1;p.x=NX[p.n];p.y=NY[p.n];if(shelter)goHome(p);else if(evac)flee(p,p.n);else stroll(p,p.n)}continue}
    if(p.st==='home'){if(homeward(p,dt,2.6)){const b=p.hb;b.n++;b.back++;b.n0=Math.max(b.n0,b.n);p.st='gone';p.shut=1}continue}
    if(p.st==='stand'){if(evac&&p.y<front+8){unmark(p);p.wild=0;p.st='mill';p.w=0;continue}if(!p.halt){const dx=p.tx-p.x,dy=p.ty-p.y,m=hyp(dx,dy),k=m>.01?Math.min(1,dt*(evac?3.4:2.2)/m):0;p.x+=dx*k;p.y+=dy*k}continue}
    if(p.halt){if(evac&&p.y<front+5)unmark(p);else continue}
    if(p.st==='mill'){if((p.w-=dt)<0){if(evac)flee(p,p.n);else stroll(p,p.n)}continue}
    if(p.st==='wait'){if(rnd()<dt*.12)queueSpot(p);const k=Math.min(1,dt*(evac?2.6:1.6));p.x+=(p.tx-p.x)*k;p.y+=(p.ty-p.y)*k;const o=p.at,dead=!o.board&&!o.L.some(q=>q.on)||evac&&!o.board&&o.y<front+4||o.board&&!craft.some(v=>v.pick.node===o.node);
      if((p.w-=dt)<0||dead&&rnd()<dt*3){o.q--;p.at=null;p.e=undefined;unmark(p);if(evac){p.walks=!dead&&rnd()<.7;p.wild=dead?2+(rnd()*3|0):0;flee(p,p.n)}else{p.fresh=0;stroll(p,p.n)}}continue}
    const e=p.e;let v=(evac?K.run*(p.wild?1.15:1):p.ord?1.8:K.walk)*p.sp;
    if(evac){let d;if(isX(e)&&!gateOf.has(e)){d=dens(e);d=mixed(e)?1.15-K.mix:Math.min(d,1.15-K.clear)}else{const n=p.d?eb[e]:ea[e],f=p.wild?-1:(p.ord?p.ord.N:p.walks?onN:allN)[n];d=f<0?0:dens(f)*(1-Math.min(1,(eL[e]-p.s)/7));d=Math.max(d,dens(e)*.75)}v*=clamp(1.15-d,p.ord&&!isX(e)?.6:K.crawl,1);v*=1-.4*panic*(p.ord?0:1);if(cntS[e]&&!p.slow)v*=Math.max(.42,1-cntS[e]*.16);if(isX(e))v*=.8}
    const g=gateOf.get(e),m=isX(e)?(p.d?1.6:eL[e]-1.6):eL[e]/2;if(g&&!gateOpen(g)&&p.s<m&&p.s+v*dt+.3>=m)v=0;
    if(shut[e]&1&&p.s<m&&p.s>m-.9){p.d=p.d?0:1;p.s=eL[e]-p.s;p.path=null;p.n=p.d?eb[e]:ea[e]}
    p.s+=v*dt;if(p.s>=eL[e]){const n=p.d?eb[e]:ea[e],ov=p.s-eL[e];if(evac){flee(p,n);if(p.st!=='walk')continue;if(p.hold)p.s=eL[e];else p.s=Math.min(ov,eL[p.e]*.5)}else if(p.ord){follow(p,n);if(p.st!=='walk')continue;if(p.hold)p.s=eL[e]}else if(p.path)stepOn(p,n);else stroll(p,n);if(p.st!=='walk')continue}
    at(p.e,p.d?p.s:eL[p.e]-p.s,tmp);const w=eh[p.e]*(evac?p.lat*1.05:.7+.25*p.lat)*p.side*(isX(p.e)?.85:1),x=tmp.x-tmp.uy*w,y=tmp.y+tmp.ux*w,k=p.fresh?1:Math.min(1,dt*(evac?5:4));p.fresh=0;p.x+=(x-p.x)*k;p.y+=(y-p.y)*k}}
/* ---------- traffic ---------- */
const QQ=new Map();
function pickStreet(c,n){if(shelter&&!evac&&!isExit[n]){c.car=1;goHome(c);return -1}if(evac){if(isExit[n]){c.st='out';safe+=c.k;tally.car=(tally.car||0)+c.k;c.x=NX[n];c.y=NY[n];ashoreGrid(c);return -1}return carN[n]}
  let e=c.path[c.pi];if(e!==undefined&&!(shut[e]&2)){c.pi++;return e}for(let k=0;k<4;k++){const g=rnd()<.22?crossings[rnd()*crossings.length|0]:streetE[rnd()*streetE.length|0],b=isX(g)?(isExit[ea[g]]?ea[g]:eb[g]):ea[g];if(b===n)continue;const P=way(n,b,2);if(P&&P.length){c.path=P;c.pi=1;return P[0]}}return -1}
function moveCars(dt){QQ.clear();for(const c of cars){if(c.st==='out'||c.st==='lost'||c.st==='home'||c.st==='wreck'&&c.aside>=1)continue;const k=c.e*2+c.d,L=QQ.get(k);L?L.push(c):QQ.set(k,[c])}for(const L of QQ.values())if(L.length>1)L.sort((a,b)=>b.s-a.s);
  for(const L of QQ.values())for(let i=0;i<L.length;i++){const c=L[i];if(c.st!=='go')continue;const e=c.e,len=eL[e],need=Z.carL*(c.bus?1.75:1.18);let lim=1e9;if(i)lim=L[i-1].s-c.s-need;const m=len/2;
      if(c.s<m){if(shut[e]&2&&m-c.s<1.6){c.d=c.d?0:1;c.s=len-c.s;c.path=[];c.pi=0;continue}const g=gateOf.get(e);if(g&&!gateOpen(g))lim=Math.min(lim,m-c.s-1)}
      const n=c.d?eb[e]:ea[e];if(c.s>len-2.6){const f=evac?carN[n]:c.path[c.pi];if(f>=0&&f!==undefined){const M=QQ.get(f*2+(ea[f]===n?1:0));if(M&&M.length&&c.w<4)lim=Math.min(lim,len-c.s+M[M.length-1].s-need)}if(!evac&&c.s>len-1.3&&adj[n].length>2&&((T*.2+(n%7)/7)%1<.5)===(Math.abs(NX[ea[e]]-NX[eb[e]])>Math.abs(NY[ea[e]]-NY[eb[e]])))lim=Math.min(lim,len-c.s-.3)}
      const top=(evac?4.4:2.4)*c.sp*(isX(e)?1.4:1)*(c.bus?.8:1)*(evac?isX(e)&&cntP[e]>1?.07:clamp(1.05-cntP[e]/area[e]*1.7,.17,1):1);c.v+=clamp(Math.min(top,Math.sqrt(2*12*Math.max(0,lim)))-c.v,-50*dt,8*dt);if(lim<.02)c.v=0;c.w=c.v<(evac?.45:.1)?c.w+dt:Math.max(0,c.w-dt*2);c.s+=c.v*dt;
      if(c.s>=len){const ov=c.s-len;if(evac&&evT>1.5&&!isX(e)&&rnd()<K.crash*(evT<45?1.6:.7)){c.s=len;wreck(c);shake=Math.max(shake,.12);continue}const f=pickStreet(c,n);if(c.st==='out'||c.st==='home')continue;if(f<0){c.s=len;c.v=0;c.w+=dt;continue}c.e=f;c.d=ea[f]===n?1:0;c.s=Math.min(ov,eL[f]*.4)}}
  for(let i=cars.length;i--;){const c=cars[i];if(c.st==='home'){turn(c,c.tx-c.x,c.ty-c.y,Math.min(1,dt*5));if(homeward(c,dt,3)){c.hb.cars.push(c);cars.splice(i,1)}}}
  for(const c of cars){if(c.st==='lost'||c.st==='home')continue;if(c.st==='out'){const x=c.x,y=c.y;roam(c,dt,3.4*c.sp);turn(c,c.x-x,c.y-y,Math.min(1,dt*6));continue}at(c.e,c.d?c.s:eL[c.e]-c.s,tmp);const g=c.d?1:-1,w=eh[c.e]*.42+(c.aside||0)*eh[c.e]*.45,X=tmp.x-tmp.uy*w*g,Y=tmp.y+tmp.ux*w*g,k=c.fresh?1:Math.min(1,dt*8);c.fresh=0;c.x+=(X-c.x)*k;c.y+=(Y-c.y)*k;turn(c,tmp.ux*g+(c.aside||0)*(c.tone-.5)*1.4,tmp.uy*g+(c.aside||0)*(c.tone-.3),k)}}

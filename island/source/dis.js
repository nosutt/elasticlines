/* ---------- disasters ---------- */
/* doom: when each patch of ground turns deadly, in seconds after the siren. The flood from the north keeps its own line, front */
const BIG=typeof dp==='function',DP=BIG?dp:y=>y,TS=K.time/300,SZ=BIG?1.5:1;
const doom=new Float32Array(GW*GH).fill(1e9);let doomNew=true;
/* rubble kills when it falls, closes the street for a while, and is then cleared */
const RUB=DID==='kraken'||DID==='meteors'||DID==='ufos',CLEAR=20;
const bad=(x,y,pad=0)=>{if(DP(y)<front+pad)return true;const d=doom[gcell(x,y)];return d<=evT+pad*1.2&&!(RUB&&evT-d>CLEAR)},deadly=(x,y)=>{if(DP(y)<front)return true;const d=doom[gcell(x,y)];return d<=evT&&!(RUB&&evT-d>.8)};
const cells=(x,y,r,f)=>{for(let j=Math.floor((y-r-GY)/GS);j<=(y+r-GY)/GS;j++)for(let i=Math.floor((x-r-GX)/GS);i<=(x+r-GX)/GS;i++){if(i<0||j<0||i>=GW||j>=GH)continue;const d=hyp(GX+(i+.5)*GS-x,GY+(j+.5)*GS-y);if(d<=r)f(j*GW+i,d)}};
/* the city and its bridges can be scarred. Open water can't */
let solid=null;const scar=(x,y,r)=>{if(!solid){solid=ground.map(g=>g===1?1:0);for(let e=0;e<ne;e++)if(ety[e]===3||ety[e]===5)for(let s=0;s<=eL[e];s+=.5){at(e,s,tmp);cells(tmp.x,tmp.y,eh[e]+.7,c=>{solid[c]=1})}}cells(x,y,r,c=>{if(solid[c]&&(doom[c]>evT||RUB&&evT-doom[c]>1)){doom[c]=evT;doomNew=true}})};
/* does this track still lead off the map from here, going this way? */
const gq={};function goes(l,s,d){for(let q=s;q>0&&q<l.len;q+=d*1.6){lp(l,q,gq);if(onLand(gq.x,gq.y)===1&&(DP(gq.y)<front+2||doom[gcell(gq.x,gq.y)]<=evT+3))return false}return d>0?l.out1:l.out0}
/* a line cut on both sides takes nobody anywhere, so nobody waits for it */
let cutAt=0;function cuts(dt){if(BIG||RUB||DID==='flood'||DID==='virus'||(cutAt-=dt)>0)return;cutAt=1;for(const l of lines)for(const q of l.S){const c=!goes(l,q.s,1)&&!goes(l,q.s,-1);if(c!==!!q.cut){q.cut=c;redo=true}}for(const s of stations)s.cut=s.L.some(q=>q.on)&&s.L.every(q=>!q.on||q.cut)}
const shutSt=s=>bad(s.x,s.y,4)||s.cut;
/* turn round where it stands: the last car becomes the first, and it slides over to the other track */
function turnBack(t,p,len){const l=t.l,L=l.len,held=T-(t.tb===undefined?-99:t.tb)<5;/* danger at both ends: it stays put and lets everyone off */
  if((held&&!(BIG&&DID==='flood')||DID!=='flood'&&!goes(l,p.s,-p.d))&&t.riders.some(Boolean)){const c=t.cars[2]||t.cars[0],n=nearNode(c.x,c.y,k=>!bad(NX[k],NY[k],3)&&adj[k].some(e=>!wet[e]));if(n>=0&&hyp(NX[n]-c.x,NY[n]-c.y)<9){for(const r of t.riders)if(r){unmark(r);r.at=null;r.t=null;r.e=undefined;r.n=n;r.st='mill';r.w=rand(0,.8);r.fresh=0;r.walks=1}t.riders=[];if(!l.told){l.told=1;say(`The ${lname(l)} line is cut off. Everyone is getting off.`,4)}}}
  if(held){t.v=0;t.dwell=1.5;return}t.tb=T;
  const s=clamp(p.s-p.d*len,.01,L-.01);t.u=p.d>0?2*L-s:s;t.swT=1.1;/* everyone keeps their own seat */const N=[];for(const r of t.riders)if(r){r.k=7-r.k;N[r.k]=r}t.riders=N}
const onFoot=p=>p.st==='walk'||p.st==='wait'||p.st==='mill'||p.st==='stand';
/* where the most people are standing around, seen from a place */
function crowdNear(x,y,far,skip){const B=new Map();for(const p of people)if(onFoot(p)&&onLand(p.x,p.y)===1){const k=(p.x/6|0)*1000+(p.y/6|0),b=B.get(k);if(b){b[0]++;b[1]+=p.x;b[2]+=p.y}else B.set(k,[1,p.x,p.y])}let best=null,m=0;for(const[n,a,b]of B.values()){const X=a/n,Y=b/n;if(skip&&skip.some(s=>hyp(s[0]-X,s[1]-Y)<9))continue;const w=n/(1+hyp(X-x,Y-y)/far);if(w>m){m=w;best=[X,Y,n]}}return best}
const LO=blocks.reduce((a,b)=>Math.min(a,b.y0),1e9),HI=blocks.reduce((a,b)=>Math.max(a,b.y1),-1e9),XL=blocks.reduce((a,b)=>Math.min(a,b.x0),1e9),XH=blocks.reduce((a,b)=>Math.max(a,b.x1),-1e9);
/* how long a sick person lasts */const ILL=k=>(32+k*14)*(BIG?1.1:1);
function getOff(p){if(p.st==='ride'){for(const t of trains){const k=t.riders.indexOf(p);if(k>=0)t.riders[k]=null}}else if(p.st==='fly')for(const v of craft){const k=v.riders.indexOf(p);if(k>=0){v.riders.splice(k,1);p.x=v.x;p.y=v.y}}p.t=null}
/* virus: hospitals and churches hold on until their clock runs out, and by then everyone inside has it */
const PLG=b=>DID==='virus'&&(b.k==='hospital'||b.k==='church');
const edgeB=[];for(const b of homes)for(const e of b.e)(edgeB[e]=edgeB[e]||[]).push(b);
const sickIn=()=>{let n=0;for(const p of people)if(p.sick&&p.st!=='out'&&p.st!=='gone'&&p.st!=='swim')n++;for(const b of homes)if(!b.gone)n+=PLG(b)?b.open?Math.round(b.n*rotF(b)):b.n:Math.min(b.n,b.ail?b.ail.length:0);return n};
/* each building's neighbours, and how long the virus takes to get to each one */
function spread0(src){const gap=(a,b)=>hyp(Math.max(a.x0-b.x1,0,b.x0-a.x1),Math.max(a.y0-b.y1,0,b.y0-a.y1));for(const b of homes){b.nb=[];b.hot=0;b.cat=1e9}
  for(const b of homes)for(const[d,o]of homes.filter(o=>o!==b&&Math.abs(o.c[0]-b.c[0])<40&&Math.abs(o.c[1]-b.c[1])<40).map(o=>[gap(b,o),o]).sort((p,q)=>p[0]-q[0]).slice(0,5))if(!b.nb.some(q=>q[1]===o)){const w=(1+d*.25)*rand(.6,1.5);b.nb.push([w,o]);o.nb.push([w,b])}
  const D=new Map(src.map(b=>[b,0])),Q=[...src];while(Q.length){Q.sort((a,b)=>D.get(a)-D.get(b));const b=Q.shift();for(const[w,o]of b.nb){const t=D.get(b)+w;if(!D.has(o)||t<D.get(o)-1e-9){D.set(o,t);if(!Q.includes(o))Q.push(o)}}}
  const V=[...D.values()].sort((a,b)=>a-b),k=K.time*FRONT/V[V.length*.9|0];for(const b of homes)for(const q of b.nb)if(!q.k){q[0]*=k;q.k=1}for(const b of src)taint(b)}
const FRONT=.72;
function taint(b){b.hot=evT+.01;if(b.n>0&&!PLG(b)){b.ail=b.ail||[];for(let k=Math.min(b.n-b.ail.length,Math.max(1,Math.ceil(b.n*.25)));k-->0;)b.ail.push([evT,rnd()])}for(const[w,o]of b.nb)if(!o.hot)o.cat=Math.min(o.cat,evT+w)}
/* how much of a building has it. A hospital or church fills up as its clock runs down, and stops there if you open it early */
const rotF=b=>{const f=b.hot?clamp((evT-b.hot)/5,.12,1):0;return PLG(b)?Math.max(f,b.open?b.f0:clamp(1-(left-b.leave)/(K.time-b.leave),0,1)):f};
/* tap a hospital or church, or its clock, to open it early */
const doorAt=(x,y)=>{if(DID!=='virus'||!evac||over)return null;let r=null,m=1;for(const b of homes)if(PLG(b)&&clockOf(b)>0){const R=signR(b)*1.12,d=Math.min(hyp(x-b.c[0],y-b.c[1])/Math.max(px(17),R+px(5)),Math.max(Math.abs(x-b.c[0])/px(22),Math.abs(y-b.c[1]-R-px(13))/px(12)));if(d<m){m=d;r=b}}
  if(r){const D=Math.min(hyp(x-r.c[0],y-r.c[1]),hyp(x-r.c[0],y-r.c[1]-signR(r)*1.12-px(13)));for(const s of stations)if(hyp(s.x-x,s.y-y)<Math.min(D,px(14)))return null;for(const v of craft)if(v.st!=='sink'&&hyp(v.x-x,v.y-y)<Math.min(D,px(14)))return null}return r};
function openEarly(b){if(!PLG(b)||b.open||b.gone||!(b.n>0))return;const f=rotF(b);if(b.held)release(b,b.c[0],b.c[1]);b.f0=f;b.open=1;b.next=0;dirty=true;say(`You opened the ${b.k}. About ${Math.max(1,Math.round(f*100))}% of the people inside are infected.`,6)}
/* how far up the green comes in a building. It rises through it, and it stays */
const green=b=>{if(DID!=='virus'||!evac||b.gone||b.k==='park')return 1e4;const f=rotF(b);return f?b.y1-f*(b.y1-b.y0+.6)-.3:1e4};
let DD={};const MR=(a,b)=>a+Math.random()*(b-a);   /* true chance: different every game */
const holdouts=()=>{for(const b of homes)if(b.k&&!b.open)b.leave=b.hit+K.lead*{church:52,school:58,hospital:74}[b.k]};
const DIS={
 flood:{},
 waves:{start(){for(let i=0;i<GW*GH;i++){const[x,y]=cxy(i),l=(BIG?y-LO+6:HI+6-y)+2.6*Math.sin(x*.16)+1.4*Math.sin(x*.41+2);doom[i]=l<0?125*TS:(125+l/((HI-LO)*.62)*170)*TS}},tick(){if(!DD.said&&evT>112*TS){DD.said=1;shake=.8;say(`A second wave is coming from the ${BIG?'north':'south'}.`,6)}}},
 fire:{start(){/* which block every patch belongs to, and which blocks touch */
    const own=new Int16Array(GW*GH).fill(-1),N=new Map(),KEY=1e4,BK=new Map(),bk=(x,y)=>(x/8|0)*1000+(y/8|0);blocks.forEach((q,k)=>{for(let x=q.x0-7;x<=q.x1+14;x+=8)for(let y=q.y0-7;y<=q.y1+14;y+=8){const c=bk(Math.min(x,q.x1+7),Math.min(y,q.y1+7));BK.has(c)?BK.get(c).add(k):BK.set(c,new Set([k]))}});
    for(let i=0;i<GW*GH;i++)if(ground[i]===1){const[x,y]=cxy(i),C=BK.get(bk(x,y));if(!C)continue;let b=1e9;for(const k of C){const q=blocks[k],d=hyp(Math.max(q.x0-x,0,x-q.x1),Math.max(q.y0-y,0,y-q.y1))+hyp(q.c[0]-x,q.c[1]-y)*.15;if(d<b){b=d;own[i]=k}}}
    for(let i=0;i<GW*GH;i++)if(own[i]>=0)for(const o of[1,GW]){const j=i+o;if(own[j]>=0&&own[j]!==own[i]){const k=Math.min(own[i],own[j])*KEY+Math.max(own[i],own[j]),[x,y]=cxy(i),q=N.get(k);if(q){q[0]++;q[1]+=x;q[2]+=y}else N.set(k,[1,x,y])}}
    const L=[];for(const[k,[n,x,y]]of N){const a=k/KEY|0,b=k%KEY,e=nearEdge(x/n,y/n,6);L.push({a,b,e:e?e.e:-1,r:rand(.75,1.3)})}
    /* sparks jump the water to whatever is closest */
    const root=blocks.map((_,i)=>i),fr=i=>{while(root[i]!==i)i=root[i]=root[root[i]];return i};for(const l of L)root[fr(l.a)]=fr(l.b);for(let t=0;t<40;t++){const R0=fr(0);let m=1e9,q=null;for(let a=0;a<blocks.length;a++)if(fr(a)===R0)for(let b=0;b<blocks.length;b++)if(fr(b)!==R0){const d=hyp(blocks[a].c[0]-blocks[b].c[0],blocks[a].c[1]-blocks[b].c[1]);if(d<m){m=d;q=[a,b]}}if(!q)break;L.push({a:q[0],b:q[1],e:-1,r:1.25});root[fr(q[1])]=R0}
    const ig=new Float64Array(blocks.length).fill(1e9),from=new Int32Array(blocks.length).fill(-1);const s=blocks.indexOf(homes[Math.random()*homes.length|0]),wa=Math.random()*TAU;ig[s]=4;
    DD={own,L,ig,from,k:1,wx:Math.cos(wa),wy:Math.sin(wa)};this.burn();const V=[...ig].filter(v=>v<1e8).sort((a,b)=>a-b);DD.k=Math.min(185*TS/V[V.length*.55|0],292*TS/V[V.length-1]*1.12);ig.fill(1e9);ig[s]=4;this.burn();for(const b of blocks)b.fireN=0},
   /* it runs faster with the wind. A road closed to everyone is a firebreak */
   burn(){const{own,L,ig,from,k}=DD,done=new Uint8Array(ig.length);for(let i=0;i<ig.length;i++)if(ig[i]>evT&&evT>0)ig[i]=1e9;for(;;){let b=-1,m=1e8;for(let i=0;i<ig.length;i++)if(!done[i]&&ig[i]<m){m=ig[i];b=i}if(b<0)break;done[b]=1;for(const l of L){if(l.a!==b&&l.b!==b)continue;const o=l.a===b?l.b:l.a;if(done[o])continue;const A=blocks[b].c,B=blocks[o].c,dx=B[0]-A[0],dy=B[1]-A[1],d=hyp(dx,dy),w=1-.42*((dx*DD.wx+dy*DD.wy)/(d||1)),t=Math.max(ig[b]+d*k*w*l.r*(l.e>=0&&(shut[l.e]&3)===3?3.2:1)*(blocks[o].k==='park'?1.6:1),evT+1);if(t<ig[o]){ig[o]=t;from[o]=b}}}
     for(let i=0;i<GW*GH;i++){const b=own[i];if(b<0||doom[i]<=evT&&evT>0)continue;const f=from[b],[x,y]=cxy(i),c=f>=0?blocks[f].c:blocks[b].c,q=blocks[b].c,L0=hyp(q[0]-c[0],q[1]-c[1]);doom[i]=ig[b]+(hyp(x-c[0],y-c[1])-L0)*.9*TS+rand(-.8,.8)}doomNew=true},
   wind(){return['east','southeast','south','southwest','west','northwest','north','northeast'][Math.round(Math.atan2(DD.wy,DD.wx)/(Math.PI/4)+8)%8]},
   fence(){if(evac)this.burn()}},
 virus:{start(){DD={next:0};const src=[],S=homes.filter(b=>!b.k&&b.n>4).sort((a,b)=>a.y0-b.y0),n=S.length;for(const f of BIG?[.06,.2,.34,.48,.62,.76,.9]:[.18,.5,.82])src.push(S[f*n|0]);spread0(src);let k=0;for(const p of people)if(onFoot(p)&&k<(BIG?24:8)&&rnd()<.12){p.sick=evT+.01;k++}},
   tick(dt){if((DD.next-=dt)>0)return;DD.next=.25;const B=new Map(),VR=BIG?1.15:1.9,VC=VR*1.16,K2=(x,y)=>((x+40)/VC|0)*1000+((y+40)/VC|0);for(const p of people)if(p.sick&&evT-p.sick>(BIG?12:10)&&onFoot(p)){const k=K2(p.x,p.y);B.has(k)?B.get(k).push(p):B.set(k,[p])}
     /* the sick die when their time is up, wherever they are: in the street, on a train, on a boat, or indoors */
     let d=0;for(const p of people){if(p.sick){if(evT-p.sick>ILL(p.k0)&&p.st!=='out'&&p.st!=='gone'&&p.st!=='swim'){getOff(p);lose(p);tally.virus=(tally.virus||0)+1;d++}continue}if(!onFoot(p))continue;const i=(p.x+40)/VC|0,j=(p.y+40)/VC|0;let hit=0;for(let a=-1;a<2&&!hit;a++)for(let b=-1;b<2&&!hit;b++){const L=B.get((i+a)*1000+j+b);if(L)for(const q of L)if(hyp(q.x-p.x,q.y-p.y)<VR&&rnd()<(BIG?.0015:.0045)){hit=1;break}}if(hit)p.sick=evT}
     /* from building to building, as fire goes from block to block. Indoors it runs through everyone */
     for(const b of homes){if(b.gone)continue;if(!b.hot){if(evT>=b.cat)taint(b);continue}if(b.ail&&b.ail.length&&b.n>b.ail.length&&!PLG(b)){const q=1-Math.exp(-(BIG?.032:.04)*b.ail.length/b.n);for(let k=b.n-b.ail.length;k-->0;)if(rnd()<q)b.ail.push([evT,rnd()])}}
     if(!DD.in&&evT>12&&homes.some(b=>b.hot>1)){DD.in=1;say('The virus is moving from building to building. Get people out before it reaches them.',6)}
     for(const p of people)if(p.sick&&p.st==='walk'&&evT-p.sick>(BIG?12:10)&&rnd()<(BIG?.0015:.002)){const L=(edgeB[p.e]||[]).filter(b=>!b.gone&&!b.hot);if(L.length)taint(L[rnd()*L.length|0])}
     for(const b of homes)if(b.ail&&b.ail.length){const m=b.ail.filter(q=>evT-q[0]<=ILL(q[1])),k=Math.min(b.n,b.ail.length-m.length);b.ail=m;if(k&&!b.gone){b.n-=k;lost+=k;tally.virus=(tally.virus||0)+k;d+=k}}
     if(d&&!DD.d){DD.d=1;say('People are dying of the virus. Keep the green ones away from the rest.',6)}
     for(const R of[...trains.map(t=>t.riders),...craft.map(v=>v.riders)]){const s=R.filter(r=>r&&r.sick).length;if(s)for(const r of R)if(r&&!r.sick&&rnd()<.004*s)r.sick=evT}}},
 kraken:{start(){const c=homes.reduce((a,b)=>b.c[1]<a.c[1]?b:a).c;DD={x:BIG?26:c[0]+18,y:BIG?200:LO-34,ux:BIG?.6:0,uy:BIG?-.8:1,v:0,next:0,goal:null,at:10,T:[]}},
   tick(dt){const k=DD;if(evT<k.at)return;if(!k.said){k.said=1;say('Something is climbing out of the sea.',5)}if((k.next-=dt)<0||!k.goal){k.next=5;const c=crowdNear(k.x,k.y,26*SZ);k.goal=c||[50,(LO+HI)/2]}
     const dx=k.goal[0]-k.x,dy=k.goal[1]-k.y,d=hyp(dx,dy)||1;if(d<1.2)k.next=Math.min(k.next,.4);k.v+=((d<1?0:evT<k.at+16?3.4:BIG?1.35:1.7)-k.v)*Math.min(1,dt*1.5);const t=Math.min(1,dt*1.1),ux=k.ux+(dx/d-k.ux)*t,uy=k.uy+(dy/d-k.uy)*t,m=hyp(ux,uy)||1;k.ux=ux/m;k.uy=uy/m;k.x+=k.ux*k.v*dt;k.y+=k.uy*k.v*dt;
     if(onLand(k.x,k.y)===1||ety.some((t,e)=>{if(t<3)return false;at(e,eL[e]/2,tmp);return hyp(tmp.x-k.x,tmp.y-k.y)<5})){scar(k.x,k.y,2.7*SZ);if((k.st=(k.st||0)-dt)<0){k.st=1.1;shake=Math.max(shake,.22)}}
     for(const b of homes)if(!b.gone&&hyp(b.c[0]-k.x,b.c[1]-k.y)<(BIG?1.1:2.6)+Math.sqrt(b.a)*.16)b.crush=1;for(const v of craft)if(v.st!=='sink'&&hyp(v.x-k.x,v.y-k.y)<4.4*SZ){v.st='sink';v.w=2;for(const p of v.riders){p.x=v.x;p.y=v.y;lose(p)}v.riders=[];say(`The kraken took a ${v.kind==='boat'?'ferry':'helicopter'}.`,4)}}},
 meteors:{start(){DD={next:7,M:[]}},tick(dt){if((DD.next-=dt)<0&&left>8){DD.next=Math.max(2.9,6.8-evT/60/TS)*rand(.7,1.3)/(BIG?1.35:1);const c=rnd()<.45?crowdNear(rand(XL,XH),rand(LO,HI),60):null;let x,y;if(c){x=c[0]+rand(-3,3);y=c[1]+rand(-3,3)}else for(let i=0;i<60;i++){x=rand(XL,XH);y=rand(LO,HI);if(onLand(x,y)===1&&!bad(x,y))break}DD.M.push({x,y,r:rand(3,5)*(BIG?1.05:1),t:6.5})}
     for(const m of DD.M){m.t-=dt;if(m.t<0&&!m.hit){m.hit=1;scar(m.x,m.y,m.r);shake=Math.max(shake,.45);for(const b of homes)if(!b.gone&&hyp(b.c[0]-m.x,b.c[1]-m.y)<m.r*(BIG?.36:.62))b.crush=1;for(const v of craft)if(v.st!=='sink'&&hyp(v.x-m.x,v.y-m.y)<m.r*.8){v.st='sink';v.w=2;for(const p of v.riders){p.x=v.x;p.y=v.y;lose(p)}v.riders=[]}}}DD.M=DD.M.filter(m=>m.t>-1.4)}},
 nuke:{start(){/* nobody knows where, or when */const h=homes[Math.random()*homes.length|0];DD={x:h.c[0]+MR(-3,3),y:h.c[1]+MR(-3,3),t:MR(45,105)*(BIG?1.3:1),off:0}},
   tick(){const D=DD;if(D.off&&!D.again&&evT>D.off+4){D.again=1;say('Radiation is spreading from the blast. Get everyone away from it.',6)}if(D.off||evT<D.t)return;D.off=evT;shake=1;alarm=1;let far=0;for(const b of blocks)far=Math.max(far,hyp(b.c[0]-D.x,b.c[1]-D.y));const R0=(HI-LO)*(BIG?.06:.085),T1=K.time-8-evT;
     for(let i=0;i<GW*GH;i++){const[x,y]=cxy(i),a=Math.atan2(y-D.y,x-D.x),d=hyp(x-D.x,y-D.y)*(1+.07*Math.sin(a*3+D.t)+.05*Math.sin(a*7+D.x));doom[i]=d<R0?evT:evT+2+Math.pow((d-R0)/(far*1.02-R0),1.12)*T1}doomNew=true;
     for(const b of homes)if(!b.gone){const d=doom[gcell(...b.c)];b.hit=d<K.time?K.time-d:0}holdouts();redo=true;say('The bomb went off. The radiation is spreading. Get everyone away from it.',7)}},
 ufos:{start(){DD={next:6,S:[],B:[]}},
   tick(dt){const D=DD;if((D.next-=dt)<0){D.next=Math.max(5,13-evT/28/TS)*MR(.8,1.25)/(BIG?1.7:1);/* a straight pass over the city, from any side */
       const a=MR(0,TAU),cx=MR(XL+12,XH-12),cy=MR(LO+12,HI-12),RR=BIG?170:95,ux=Math.cos(a),uy=Math.sin(a);D.S.push({x:cx-ux*RR,y:cy-uy*RR,ux,uy,s:0,f:0,v:MR(12,16)*(BIG?1.7:1),end:RR*2})}
     for(const o of D.S){o.x+=o.ux*o.v*dt;o.y+=o.uy*o.v*dt;o.s+=o.v*dt;if((o.f-=dt)<0){o.f=MR(.28,.75)/(BIG?1.6:1);const x=o.x+MR(-8,8)*SZ,y=o.y+MR(-8,8)*SZ;if(o.y>LO-14&&o.y<HI+14&&x>XL-8&&x<XH+8)D.B.push({x,y,o,t:0,r:MR(1.5,2.6)*(BIG?1.3:1)})}}D.S=D.S.filter(o=>o.s<o.end);
     for(const b of D.B){const t0=b.t;b.t+=dt;if(t0<.22&&b.t>=.22&&onLand(b.x,b.y)<2){scar(b.x,b.y,b.r);shake=Math.max(shake,.14);for(const h of homes)if(!h.gone&&hyp(h.c[0]-b.x,h.c[1]-b.y)<b.r*(BIG?.38:.62))h.crush=1;for(const v of craft)if(v.st!=='sink'&&hyp(v.x-b.x,v.y-b.y)<b.r*.8){v.st='sink';v.w=2;for(const p of v.riders){p.x=v.x;p.y=v.y;lose(p)}v.riders=[]}}}D.B=D.B.filter(b=>b.t<.8)}}
};
const DNOW=DIS[DID];
function beginDis(){evT=0;if(DNOW.start)DNOW.start();if(DID==='flood')return;for(const b of homes){const d=doom[gcell(...b.c)];b.hit=DID==='waves'?Math.max(b.hit,d<K.time?K.time-d:0):d<K.time?K.time-d:Math.min(30*TS,K.time*.12)}}

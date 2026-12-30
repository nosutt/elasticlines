/* ---------- disasters ---------- */
/* doom: when each patch of ground turns deadly, in seconds after the siren. The flood from the north keeps its own line, front */
const doom=new Float32Array(GW*GH).fill(1e9);let doomNew=true;
/* rubble kills when it falls, closes the street for a while, and is then cleared */
const RUB=DID==='kraken'||DID==='meteors'||DID==='ufos',CLEAR=20;
const bad=(x,y,pad=0)=>{if(y<front+pad)return true;const d=doom[gcell(x,y)];return d<=evT+pad*1.2&&!(RUB&&evT-d>CLEAR)},deadly=(x,y)=>{if(y<front)return true;const d=doom[gcell(x,y)];return d<=evT&&!(RUB&&evT-d>.8)};
const cells=(x,y,r,f)=>{for(let j=Math.floor(y-r);j<=y+r;j++)for(let i=Math.floor(x-r);i<=x+r;i++){const d=hyp(i+.5-x,j+.5-y);if(d<=r)f(gcell(i+.5,j+.5),d)}};
/* the city and its bridges can be scarred. Open water can't */
let solid=null;const scar=(x,y,r)=>{if(!solid){solid=ground.map(g=>g===1?1:0);for(const e of crossings)if(ety[e]===3)for(let s=0;s<=eL[e];s+=.5){at(e,s,tmp);cells(tmp.x,tmp.y,eh[e]+.7,c=>{solid[c]=1})}}cells(x,y,r,c=>{if(solid[c]&&(doom[c]>evT||RUB&&evT-doom[c]>1)){doom[c]=evT;doomNew=true}})};
const onFoot=p=>p.st==='walk'||p.st==='wait'||p.st==='mill'||p.st==='stand';
/* where the most people are standing around, seen from a place */
function crowdNear(x,y,far,skip){const B=new Map();for(const p of people)if(onFoot(p)&&onLand(p.x,p.y)===1){const k=(p.x/6|0)*1000+(p.y/6|0),b=B.get(k);if(b){b[0]++;b[1]+=p.x;b[2]+=p.y}else B.set(k,[1,p.x,p.y])}let best=null,m=0;for(const[n,a,b]of B.values()){const X=a/n,Y=b/n;if(skip&&skip.some(s=>hyp(s[0]-X,s[1]-Y)<9))continue;const w=n/(1+hyp(X-x,Y-y)/far);if(w>m){m=w;best=[X,Y,n]}}return best}
const LO=blocks.reduce((a,b)=>Math.min(a,b.y0),1e9),HI=blocks.reduce((a,b)=>Math.max(a,b.y1),-1e9);
let DD={};const MR=(a,b)=>a+Math.random()*(b-a);   /* true chance: different every game */
const holdouts=()=>{for(const b of homes)if(b.k&&!b.open)b.leave=b.hit+K.lead*{church:52,school:58,hospital:74}[b.k]};
const DIS={
 flood:{},
 waves:{start(){for(let i=0;i<GW*GH;i++){const[x,y]=cxy(i),l=HI+6-y+2.6*Math.sin(x*.16)+1.4*Math.sin(x*.41+2);doom[i]=l<0?125:125+l/((HI-LO)*.62)*170}},tick(){if(!DD.said&&evT>112){DD.said=1;shake=.8;say('A second wave is coming from the south.',6)}}},
 fire:{start(){/* which block every patch belongs to, and which blocks touch */
    const own=new Int16Array(GW*GH).fill(-1),N=new Map();for(let i=0;i<GW*GH;i++)if(ground[i]===1){const[x,y]=cxy(i);let b=1e9;for(let k=0;k<blocks.length;k++){const q=blocks[k],d=hyp(Math.max(q.x0-x,0,x-q.x1),Math.max(q.y0-y,0,y-q.y1))+hyp(q.c[0]-x,q.c[1]-y)*.15;if(d<b){b=d;own[i]=k}}}
    for(let i=0;i<GW*GH;i++)if(own[i]>=0)for(const o of[1,GW]){const j=i+o;if(own[j]>=0&&own[j]!==own[i]){const k=Math.min(own[i],own[j])*1e3+Math.max(own[i],own[j]),[x,y]=cxy(i),q=N.get(k);if(q){q[0]++;q[1]+=x;q[2]+=y}else N.set(k,[1,x,y])}}
    /* sparks jump water between two islands */
    for(const e of crossings)if(!isExit[eb[e]]){const f=n=>{let b=0,m=1e9;blocks.forEach((q,k)=>{const d=hyp(q.c[0]-NX[n],q.c[1]-NY[n]);if(d<m){m=d;b=k}});return b};const a=f(ea[e]),b=f(eb[e]);N.set(Math.min(a,b)*1e3+Math.max(a,b),[1,...blocks[a].c])}
    const L=[];for(const[k,[n,x,y]]of N){const a=k/1e3|0,b=k%1e3,e=nearEdge(x/n,y/n,6);L.push({a,b,e:e?e.e:-1,r:rand(.75,1.3)})}
    const ig=new Float64Array(blocks.length).fill(1e9),from=new Int32Array(blocks.length).fill(-1);const s=blocks.indexOf(homes[Math.random()*homes.length|0]),wa=Math.random()*TAU;ig[s]=4;
    DD={own,L,ig,from,k:1,wx:Math.cos(wa),wy:Math.sin(wa)};this.burn();const V=[...ig].filter(v=>v<1e8).sort((a,b)=>a-b);DD.k=Math.min(185/V[V.length*.55|0],292/V[V.length-1]*1.12);ig.fill(1e9);ig[s]=4;this.burn();for(const b of blocks)b.fireN=0},
   /* it runs faster with the wind. A road closed to everyone is a firebreak */
   burn(){const{own,L,ig,from,k}=DD,done=new Uint8Array(ig.length);for(let i=0;i<ig.length;i++)if(ig[i]>evT&&evT>0)ig[i]=1e9;for(;;){let b=-1,m=1e8;for(let i=0;i<ig.length;i++)if(!done[i]&&ig[i]<m){m=ig[i];b=i}if(b<0)break;done[b]=1;for(const l of L){if(l.a!==b&&l.b!==b)continue;const o=l.a===b?l.b:l.a;if(done[o])continue;const A=blocks[b].c,B=blocks[o].c,dx=B[0]-A[0],dy=B[1]-A[1],d=hyp(dx,dy),w=1-.42*((dx*DD.wx+dy*DD.wy)/(d||1)),t=Math.max(ig[b]+d*k*w*l.r*(l.e>=0&&(shut[l.e]&3)===3?3.2:1)*(blocks[o].k==='park'?1.6:1),evT+1);if(t<ig[o]){ig[o]=t;from[o]=b}}}
     for(let i=0;i<GW*GH;i++){const b=own[i];if(b<0||doom[i]<=evT&&evT>0)continue;const f=from[b],[x,y]=cxy(i),c=f>=0?blocks[f].c:blocks[b].c,q=blocks[b].c,L0=hyp(q[0]-c[0],q[1]-c[1]);doom[i]=ig[b]+(hyp(x-c[0],y-c[1])-L0)*.9+rand(-.8,.8)}doomNew=true},
   wind(){return['east','southeast','south','southwest','west','northwest','north','northeast'][Math.round(Math.atan2(DD.wy,DD.wx)/(Math.PI/4)+8)%8]},
   fence(){if(evac)this.burn()}},
 virus:{start(){DD={next:0};const S=homes.filter(b=>!b.k&&b.n>4).sort((a,b)=>a.y0-b.y0),n=S.length;for(const f of[.18,.5,.82])S[f*n|0].ill=1;let k=0;for(const p of people)if(onFoot(p)&&k<8&&rnd()<.12){p.sick=evT+.01;k++}},
   tick(dt){if((DD.next-=dt)>0)return;DD.next=.25;const B=new Map(),K2=(x,y)=>(x/2.2|0)*1000+(y/2.2|0);for(const p of people)if(p.sick&&evT-p.sick>3&&onFoot(p)){const k=K2(p.x,p.y);B.has(k)?B.get(k).push(p):B.set(k,[p])}
     for(const p of people){if(p.sick){if(evT-p.sick>58+p.k0*26&&(onFoot(p)||p.st==='ride')){if(p.st==='ride'){p.sick=evT-40;continue}lose(p);if(!DD.d){DD.d=1;say('People are dying of the virus. Keep the green ones away from the rest.',6)}}continue}if(!onFoot(p))continue;const i=p.x/2.2|0,j=p.y/2.2|0;let hit=0;for(let a=-1;a<2&&!hit;a++)for(let b=-1;b<2&&!hit;b++){const L=B.get((i+a)*1000+j+b);if(L)for(const q of L)if(hyp(q.x-p.x,q.y-p.y)<1.9&&rnd()<.035){hit=1;break}}if(hit)p.sick=evT}
     for(const R of[...trains.map(t=>t.riders),...craft.map(v=>v.riders)]){const s=R.filter(r=>r&&r.sick).length;if(s)for(const r of R)if(r&&!r.sick&&rnd()<.004*s)r.sick=evT}}},
 kraken:{start(){const c=homes.reduce((a,b)=>b.c[1]<a.c[1]?b:a).c;DD={x:c[0]+18,y:LO-34,ux:0,uy:1,v:0,next:0,goal:null,at:10,T:[]}},
   tick(dt){const k=DD;if(evT<k.at)return;if(!k.said){k.said=1;say('Something is climbing out of the sea.',5)}if((k.next-=dt)<0||!k.goal){k.next=5;const c=crowdNear(k.x,k.y,26);k.goal=c||[50,(LO+HI)/2]}
     const dx=k.goal[0]-k.x,dy=k.goal[1]-k.y,d=hyp(dx,dy)||1;if(d<1.2)k.next=Math.min(k.next,.4);k.v+=((d<1?0:evT<k.at+16?3.4:1.7)-k.v)*Math.min(1,dt*1.5);const t=Math.min(1,dt*1.1),ux=k.ux+(dx/d-k.ux)*t,uy=k.uy+(dy/d-k.uy)*t,m=hyp(ux,uy)||1;k.ux=ux/m;k.uy=uy/m;k.x+=k.ux*k.v*dt;k.y+=k.uy*k.v*dt;
     if(onLand(k.x,k.y)===1||crossings.some(e=>{at(e,eL[e]/2,tmp);return hyp(tmp.x-k.x,tmp.y-k.y)<5})){scar(k.x,k.y,2.7);if((k.st=(k.st||0)-dt)<0){k.st=1.1;shake=Math.max(shake,.22)}}
     for(const b of homes)if(!b.gone&&hyp(b.c[0]-k.x,b.c[1]-k.y)<2.6+Math.sqrt(b.a)*.16)b.crush=1;for(const v of craft)if(v.st!=='sink'&&hyp(v.x-k.x,v.y-k.y)<4.4){v.st='sink';v.w=2;for(const p of v.riders){p.x=v.x;p.y=v.y;lose(p)}v.riders=[];say(`The kraken took a ${v.kind==='boat'?'ferry':'helicopter'}.`,4)}}},
 meteors:{start(){DD={next:7,M:[]}},tick(dt){if((DD.next-=dt)<0&&left>8){DD.next=Math.max(2.9,6.8-evT/60)*rand(.7,1.3);const c=rnd()<.45?crowdNear(rand(20,85),rand(LO,HI),60):null;let x,y;if(c){x=c[0]+rand(-3,3);y=c[1]+rand(-3,3)}else for(let i=0;i<40;i++){x=rand(10,95);y=rand(LO,HI);if(onLand(x,y)===1&&!bad(x,y))break}DD.M.push({x,y,r:rand(3,5),t:6.5})}
     for(const m of DD.M){m.t-=dt;if(m.t<0&&!m.hit){m.hit=1;scar(m.x,m.y,m.r);shake=Math.max(shake,.45);for(const b of homes)if(!b.gone&&hyp(b.c[0]-m.x,b.c[1]-m.y)<m.r*.62)b.crush=1;for(const v of craft)if(v.st!=='sink'&&hyp(v.x-m.x,v.y-m.y)<m.r*.8){v.st='sink';v.w=2;for(const p of v.riders){p.x=v.x;p.y=v.y;lose(p)}v.riders=[]}}}DD.M=DD.M.filter(m=>m.t>-1.4)}},
 nuke:{start(){/* nobody knows where, or when */const h=homes[Math.random()*homes.length|0];DD={x:h.c[0]+MR(-3,3),y:h.c[1]+MR(-3,3),t:MR(45,105),off:0}},
   tick(){const D=DD;if(D.off&&!D.again&&evT>D.off+4){D.again=1;say('Radiation is spreading from the blast. Get everyone away from it.',6)}if(D.off||evT<D.t)return;D.off=evT;shake=1;alarm=1;let far=0;for(const b of blocks)far=Math.max(far,hyp(b.c[0]-D.x,b.c[1]-D.y));const R0=(HI-LO)*.085,T1=292-evT;
     for(let i=0;i<GW*GH;i++){const[x,y]=cxy(i),a=Math.atan2(y-D.y,x-D.x),d=hyp(x-D.x,y-D.y)*(1+.07*Math.sin(a*3+D.t)+.05*Math.sin(a*7+D.x));doom[i]=d<R0?evT:evT+2+Math.pow((d-R0)/(far*1.02-R0),1.12)*T1}doomNew=true;
     for(const b of homes)if(!b.gone){const d=doom[gcell(...b.c)];b.hit=d<K.time?K.time-d:0}holdouts();redo=true;say('The bomb went off. The radiation is spreading. Get everyone away from it.',7)}},
 ufos:{start(){DD={next:6,S:[],B:[]}},
   tick(dt){const D=DD;if((D.next-=dt)<0){D.next=Math.max(5,13-evT/28)*MR(.8,1.25);/* a straight pass over the city, from any side */
       const a=MR(0,TAU),cx=MR(30,74),cy=MR(LO+12,HI-12),ux=Math.cos(a),uy=Math.sin(a);D.S.push({x:cx-ux*95,y:cy-uy*95,ux,uy,s:0,f:0,v:MR(12,16)})}
     for(const o of D.S){o.x+=o.ux*o.v*dt;o.y+=o.uy*o.v*dt;o.s+=o.v*dt;if((o.f-=dt)<0){o.f=MR(.28,.75);const x=o.x+MR(-8,8),y=o.y+MR(-8,8);if(o.y>LO-14&&o.y<HI+14&&x>4&&x<112)D.B.push({x,y,o,t:0,r:MR(1.5,2.6)})}}D.S=D.S.filter(o=>o.s<190);
     for(const b of D.B){const t0=b.t;b.t+=dt;if(t0<.22&&b.t>=.22&&onLand(b.x,b.y)<2){scar(b.x,b.y,b.r);shake=Math.max(shake,.14);for(const h of homes)if(!h.gone&&hyp(h.c[0]-b.x,h.c[1]-b.y)<b.r*.62)h.crush=1;for(const v of craft)if(v.st!=='sink'&&hyp(v.x-b.x,v.y-b.y)<b.r*.8){v.st='sink';v.w=2;for(const p of v.riders){p.x=v.x;p.y=v.y;lose(p)}v.riders=[]}}}D.B=D.B.filter(b=>b.t<.8)}}
};
const DNOW=DIS[DID];
function beginDis(){evT=0;if(DNOW.start)DNOW.start();if(DID==='flood')return;for(const b of homes){const d=doom[gcell(...b.c)];b.hit=DID==='waves'?Math.max(b.hit,d<K.time?K.time-d:0):d<K.time?K.time-d:Math.min(30,K.time*.12)}}

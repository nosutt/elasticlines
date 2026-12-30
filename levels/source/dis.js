/* ---------- disasters ---------- */
/* doom: when each patch of ground turns deadly, in seconds after the siren. The flood from the north keeps its own line, front */
const doom=new Float32Array(GW*GH).fill(1e9);let doomNew=true;
/* rubble kills when it falls, closes the street for a while, and is then cleared */
const RUB=DID==='kraken'||DID==='meteors',CLEAR=20;
const bad=(x,y,pad=0)=>{if(y<front+pad)return true;const d=doom[gcell(x,y)];return d<=evT+pad*1.2&&!(RUB&&evT-d>CLEAR)},deadly=(x,y)=>{if(y<front)return true;const d=doom[gcell(x,y)];return d<=evT&&!(RUB&&evT-d>.8)};
const cells=(x,y,r,f)=>{for(let j=Math.floor(y-r);j<=y+r;j++)for(let i=Math.floor(x-r);i<=x+r;i++){const d=hyp(i+.5-x,j+.5-y);if(d<=r)f(gcell(i+.5,j+.5),d)}};
const scar=(x,y,r)=>{cells(x,y,r,c=>{if(doom[c]>evT||RUB&&evT-doom[c]>1){doom[c]=evT;doomNew=true}})};
const onFoot=p=>p.st==='walk'||p.st==='wait'||p.st==='mill'||p.st==='stand';
/* where the most people are standing around, seen from a place */
function crowdNear(x,y,far,skip){const B=new Map();for(const p of people)if(onFoot(p)&&onLand(p.x,p.y)===1){const k=(p.x/6|0)*1000+(p.y/6|0),b=B.get(k);if(b){b[0]++;b[1]+=p.x;b[2]+=p.y}else B.set(k,[1,p.x,p.y])}let best=null,m=0;for(const[n,a,b]of B.values()){const X=a/n,Y=b/n;if(skip&&skip.some(s=>hyp(s[0]-X,s[1]-Y)<9))continue;const w=n/(1+hyp(X-x,Y-y)/far);if(w>m){m=w;best=[X,Y,n]}}return best}
const LO=blocks.reduce((a,b)=>Math.min(a,b.y0),1e9),HI=blocks.reduce((a,b)=>Math.max(a,b.y1),-1e9);
let DD={};
const DIS={
 flood:{},
 waves:{start(){for(let i=0;i<GW*GH;i++){const[x,y]=cxy(i),l=HI+6-y+2.6*Math.sin(x*.16)+1.4*Math.sin(x*.41+2);doom[i]=l<0?125:125+l/((HI-LO)*.62)*170}},tick(){if(!DD.said&&evT>112){DD.said=1;shake=.8;say('A second wave is coming from the south.',6)}}},
 fire:{start(){/* which block every patch belongs to, and which blocks touch */
    const own=new Int16Array(GW*GH).fill(-1),N=new Map();for(let i=0;i<GW*GH;i++)if(ground[i]===1){const[x,y]=cxy(i);let b=1e9;for(let k=0;k<blocks.length;k++){const q=blocks[k],d=hyp(Math.max(q.x0-x,0,x-q.x1),Math.max(q.y0-y,0,y-q.y1))+hyp(q.c[0]-x,q.c[1]-y)*.15;if(d<b){b=d;own[i]=k}}}
    for(let i=0;i<GW*GH;i++)if(own[i]>=0)for(const o of[1,GW]){const j=i+o;if(own[j]>=0&&own[j]!==own[i]){const k=Math.min(own[i],own[j])*1e3+Math.max(own[i],own[j]),[x,y]=cxy(i),q=N.get(k);if(q){q[0]++;q[1]+=x;q[2]+=y}else N.set(k,[1,x,y])}}
    /* sparks jump water between two islands */
    for(const e of crossings)if(!isExit[eb[e]]){const f=n=>{let b=0,m=1e9;blocks.forEach((q,k)=>{const d=hyp(q.c[0]-NX[n],q.c[1]-NY[n]);if(d<m){m=d;b=k}});return b};const a=f(ea[e]),b=f(eb[e]);N.set(Math.min(a,b)*1e3+Math.max(a,b),[1,...blocks[a].c])}
    const L=[];for(const[k,[n,x,y]]of N){const a=k/1e3|0,b=k%1e3,e=nearEdge(x/n,y/n,6);L.push({a,b,e:e?e.e:-1,r:rand(.75,1.3)})}
    const ig=new Float64Array(blocks.length).fill(1e9),from=new Int32Array(blocks.length).fill(-1);let s=0,m=1e9;const sx=LEVEL.fire?LEVEL.fire[0]:56,sy=LEVEL.fire?LEVEL.fire[1]:LO+(HI-LO)*.74;blocks.forEach((q,k)=>{const d=hyp(q.c[0]-sx,q.c[1]-sy);if(d<m){m=d;s=k}});ig[s]=4;
    DD={own,L,ig,from,k:1};this.burn();const V=[...ig].filter(v=>v<1e8).sort((a,b)=>a-b);DD.k=Math.min(185/V[V.length*.55|0],292/V[V.length-1]*1.12);ig.fill(1e9);ig[s]=4;this.burn();for(const b of blocks)b.fireN=0},
   /* the wind blows north and a little west. A road closed to everyone is a firebreak */
   burn(){const{own,L,ig,from,k}=DD,done=new Uint8Array(ig.length);for(let i=0;i<ig.length;i++)if(ig[i]>evT&&evT>0)ig[i]=1e9;for(;;){let b=-1,m=1e8;for(let i=0;i<ig.length;i++)if(!done[i]&&ig[i]<m){m=ig[i];b=i}if(b<0)break;done[b]=1;for(const l of L){if(l.a!==b&&l.b!==b)continue;const o=l.a===b?l.b:l.a;if(done[o])continue;const A=blocks[b].c,B=blocks[o].c,dx=B[0]-A[0],dy=B[1]-A[1],d=hyp(dx,dy),w=1-.42*((-dy*.94-dx*.34)/(d||1)),t=Math.max(ig[b]+d*k*w*l.r*(l.e>=0&&(shut[l.e]&3)===3?3.2:1)*(blocks[o].k==='park'?1.6:1),evT+1);if(t<ig[o]){ig[o]=t;from[o]=b}}}
     for(let i=0;i<GW*GH;i++){const b=own[i];if(b<0||doom[i]<=evT&&evT>0)continue;const f=from[b],[x,y]=cxy(i),c=f>=0?blocks[f].c:blocks[b].c,q=blocks[b].c,L0=hyp(q[0]-c[0],q[1]-c[1]);doom[i]=ig[b]+(hyp(x-c[0],y-c[1])-L0)*.9+rand(-.8,.8)}doomNew=true},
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
 nuke:{start(){let x=0,y=0,a=0;for(const b of blocks){x+=b.c[0]*b.a;y+=b.c[1]*b.a;a+=b.a}const g=homes.reduce((p,b)=>hyp(b.c[0]-x/a,b.c[1]-y/a)<hyp(p.c[0]-x/a,p.c[1]-y/a)?b:p).c;DD={x:g[0],y:g[1],R:[(HI-LO)*.32,(HI-LO)*.49,(HI-LO)*.68],b:0}},
   end(dt){/* the last second: who was far enough */
     if(!DD.b){DD.b=.001;shake=1;const w=(px_,py)=>{const d=hyp(px_-DD.x,py-DD.y);return d<DD.R[0]?1:d<DD.R[1]?.6:d<DD.R[2]?.2:0};for(const p of people)if(onFoot(p)||p.st==='ride'||p.st==='fly'||p.st==='in'||p.st==='home'){if(rnd()<w(p.x,p.y))lose(p);else{safe++;tally.survived=(tally.survived||0)+1;p.st='gone'}}for(const b of homes)if(!b.gone){const n=b.n+b.cars.reduce((a,c)=>a+c.k,0),q=w(...b.c),l=Math.round(n*(q===1?1:q*.5));lost+=l;safe+=n-l;b.n=0;b.cars=[]}for(const c of cars)if(c.st==='go'||c.st==='wreck'&&0){const l=rnd()<w(c.x,c.y);if(l)lost+=c.k;else safe+=c.k;c.st='lost'}for(const c of craft)c.riders=[];for(const t of trains)t.riders=[]}
     DD.b+=dt||1/24;return DD.b<2.6}},
 ufos:{start(){DD={S:[8,55,110].map((t,i)=>({t0:t,x:i%2?-20:118,y:LO-20+i*30,s:'far',t:0,goal:null,up:[],n:0}))}},
   tick(dt){for(const s of DD.S){if(evT<s.t0)continue;if(!s.said){s.said=1;if(!DD.said){DD.said=1;say('They take people from the biggest crowds. Keep crowds small, or indoors.',7)}}
     if(s.s!=='beam'){if(!s.goal||(s.t-=dt)<0){s.t=1.6;s.goal=crowdNear(s.x,s.y,45,DD.S.filter(o=>o!==s&&o.goal).map(o=>o.goal))}if(s.goal){const dx=s.goal[0]-s.x,dy=s.goal[1]-s.y,d=hyp(dx,dy);if(d<.8){s.s='beam';s.t=5;s.n=0}else{const v=Math.min(8.5,d*1.6+1)*dt;s.x+=dx/d*Math.min(v,d);s.y+=dy/d*Math.min(v,d)}}}
     else{s.t-=dt;if(s.t<4.2&&rnd()<dt*2.8&&s.n<8){const p=people.find(p=>onFoot(p)&&hyp(p.x-s.x,p.y-s.y)<3.4);if(p){unmark(p);if(p.st==='wait'&&p.at)p.at.q--;p.at=null;p.st='gone';lost++;s.n++;s.up.push({x:p.x,y:p.y,t:0})}}if(s.t<0){s.s='go';s.t=0;s.goal=null}}
     for(const u of s.up){u.t+=dt*1.1;u.x+=(s.x-u.x)*dt*1.6;u.y+=(s.y-u.y)*dt*1.6}s.up=s.up.filter(u=>u.t<1)}}}
};
const DNOW=DIS[DID];
function beginDis(){evT=0;if(DNOW.start)DNOW.start();if(DID==='flood')return;for(const b of homes){const d=doom[gcell(...b.c)];b.hit=DID==='waves'?Math.max(b.hit,d<K.time?K.time-d:0):d<K.time?K.time-d:Math.min(30,K.time*.12)}}

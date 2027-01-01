# where the city is joined to the land, two highways lead out. In the calm they carry traffic. The moment the evacuation starts they fill with cars and trucks and stop for good.
# also the daily's name box. Runs after wail.py, before boats.py, island game only. The roads themselves are laid by world/roads.py
import json
F='/home/claude/elasticlines/island/index.html';s=open(F).read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:90],s.count(a));s=s.replace(a,b)
k=s.index('const LEVELS={')+len('const LEVELS=');j,n=json.JSONDecoder().raw_decode(s[k:]);H=j['sandyhook'];H['help']=H['help'].replace('<b>One way to run.</b>','<b>By land.</b> Two highways run down the strip, but the moment the evacuation starts they jam with cars and trucks. Nothing will clear them.</p><p><b>One way to run.</b>',1);s=s[:k]+json.dumps(j,ensure_ascii=False).replace('</','<\\/')+s[k+n:]
R("</style>","/* the daily's name is long, and Safari gave it three lines of room */\n#ui #pick{height:44px;max-height:44px;align-self:end;white-space:nowrap;overflow:hidden}\n</style>")
R("const shut=new Uint8Array(ne),gateOf=","const isH=e=>ety[e]===5,HWY=crossings.filter(isH);for(const e of HWY)area[e]=46;\nconst shut=new Uint8Array(ne),gateOf=")
# nobody knows the road is stuck until they get there: it looks like the near way out
R("const c=e=>eL[e]*(eh[e]>.8&&!isX(e)?.8:1)+(gateOf.has(e)?1:0);","const c=e=>isH(e)?16:eL[e]*(eh[e]>.8&&!isX(e)?.8:1)+(gateOf.has(e)?1:0);");R("spread(carD,carN,ex,2)}","spread(carD,carN,ex,2,e=>isH(e)?10:eL[e])}")
# the city's own cars: not out on the highway in the calm (it has its own traffic), and stuck at the foot of it in the evacuation
R("const g=rnd()<.22?crossings[rnd()*crossings.length|0]:","const g=rnd()<.22?XO[rnd()*XO.length|0]:");R("function pickStreet(c,n){","const XO=crossings.filter(e=>!isH(e));\nfunction pickStreet(c,n){")
R("return carN[n]}\n  let e=c.path[c.pi];","{const f=carN[n];return f>=0&&isH(f)?-1:f}}\n  let e=c.path[c.pi];")
# people get a little way in among the cars, then no further
R("    p.s+=v*dt;if(p.s>=eL[e]){const n=p.d?eb[e]:ea[e],ov=p.s-eL[e];","    if(isH(e)&&p.d){if(p.ord?p.ord.N[ea[e]]!==e:shut[e]&1){p.d=0;p.s=eL[e]-p.s;p.path=null;p.n=ea[e]}else if(p.s>.4+p.k0*Math.min(11,1+cntP[e]*.2))v=0}\n    p.s+=v*dt;if(p.s>=eL[e]){const n=p.d?eb[e]:ea[e],ov=p.s-eL[e];")
R("for(const e of crossings){const j=mixed(e);","for(const e of HWY){flow[e]=evac&&evT>2.5?3:0;if(evac&&evT>5&&!JAM.said&&!wet[e]){JAM.said=1;quiet=7;say(HWY.length>1?'Road jammed. Nothing is moving on the highways.':'Road jammed. Nothing is moving on the highway.',6)}}for(const e of XO){const j=mixed(e);")
R("at(e,eL[e]*.55,tmp);const u=px(1),y=tmp.y-px(17);","at(e,isH(e)?Math.min(15,eL[e]*.5):eL[e]*.55,tmp);const u=px(1),y=tmp.y-(isH(e)?0:px(17));")
# marking it does nothing: the drivers are already on it
R("return say(`${title(q.e)} is ${r==='open'?'open again':'now '+DONE[tool]}.`,3)}","return say(isH(q.e)&&evac&&r!=='open'&&tool!=='close'&&tool!=='nowalk'?`${title(q.e)} is marked, but the cars are jamming it anyway.`:`${title(q.e)} is ${r==='open'?'open again':'now '+DONE[tool]}.`,3)}")
R("\nfunction startEvac(){evac=true;","""
/* ---------- the highways' own traffic ---------- */
const JAM={V:[],said:0,lanes:e=>Math.max(2,Math.round(eh[e]*2/1.02)),off:(e,k)=>{const n=JAM.lanes(e);return(k-(n-1)/2)*(eh[e]*2-.3)/n},
 /* the streets between a house and the foot of the road */
 lead(e){const n=ea[e];for(let k=0;k<12;k++){const b=homes[rnd()*homes.length|0],d=hyp(b.c[0]-NX[n],b.c[1]-NY[n]);if(d<7||d>34)continue;const P=way(b.node,n,0);if(!P||!P.length)continue;let q=b.node;const L=[[b.c[0],b.c[1]]];for(const f of P){const r=ea[f]===q?eP[f]:eP[f].slice().reverse();for(const z of r)L.push(z);q=other(f,q)}return measure(L.map(z=>[z[0],z[1]]))}return measure([[NX[n],NY[n]-.1],[NX[n],NY[n]]])},
 make(e,k,o){const t=rnd(),truck=t<.26,len=truck?rand(3.1,4.3):rand(1.55,1.9);return Object.assign({e,k,truck,len,tone:rnd(),ja:rand(-.05,.05),jo:rand(-.1,.1),sp:rand(.9,1.1),v:0,u:0,goal:null,wait:0,a:0},o)},
 fill(){for(const e of HWY){const n=JAM.lanes(e);for(let k=0;k<n;k++){const dir=k<n/2?1:-1;for(let u=rand(2,9);u<eL[e];u+=rand(9,20))JAM.V.push(JAM.make(e,k,{dir,u,P:JAM.lead(e),a:1}))}}},
 /* everyone at once: a place in the queue for each, the furthest first. Whoever was already on the road stops where they are */
 start(){for(const e of HWY){const n=JAM.lanes(e);for(let k=0;k<n;k++){const old=JAM.V.filter(c=>c.e===e&&c.k===k&&c.u>0).sort((a,b)=>b.u-a.u);let u=eL[e]-1,i=0,d=0;while(u>.9){while(i<old.length&&old[i].u>u+.5)old[i++].gone=1;const o=old[i];if(o&&o.u>u-5.2&&(o.dir<0||o.u+12>u)){const h=o.len;o.goal=o.dir<0?Math.min(u-h/2,o.u):u-h/2;u=Math.min(u,o.goal+h/2)-h-rand(.25,.6);i++;continue}
   const c=JAM.make(e,k,{dir:1,P:JAM.lead(e)});c.goal=u-c.len/2;if(c.goal<.7)break;if(c.goal>56){c.u=c.goal-rand(6,16);c.a=0}else{c.u=-c.P.len;c.wait=d;d+=rand(.06,.24)+(k<n/2?0:.05)}JAM.V.push(c);u-=c.len+rand(.25,.6)}}}JAM.V=JAM.V.filter(c=>!c.gone)},
 step(dt){for(const c of JAM.V){if(c.wait>0){c.wait-=dt;continue}c.a=Math.min(1,c.a+dt*3);
   if(c.goal!==null){const d=(c.goal-c.u)*c.dir;if(d<=.01){c.v=0;continue}const top=Math.min((c.u<0?11:14)*c.sp,Math.sqrt(2*16*d)+.2);c.v+=clamp(top-c.v,-60*dt,16*dt);c.u+=Math.min(d,c.v*dt)*c.dir;continue}
   if(evac){c.goal=c.u>0?c.u:null;if(c.goal===null){c.a=Math.max(0,c.a-dt*6);c.out=1}continue}
   const top=(c.u<0?2.6:5.2)*(c.truck?.85:1)*c.sp,nose=JAM.V.reduce((m,o)=>{if(o===c||o.e!==c.e||o.k!==c.k||o.dir!==c.dir||o.u<0!==c.u<0)return m;const g=(o.u-c.u)*c.dir;return g>0&&g<m?g-(o.len+c.len)/2:m},30);c.v+=clamp(Math.min(top,Math.max(0,nose-.8)*2.2)-c.v,-20*dt,3*dt);c.u+=c.v*dt*c.dir;
   if(c.dir>0&&c.u>eL[c.e]-.5||c.dir<0&&c.u<-c.P.len+.3){const n=JAM.make(c.e,c.k,{dir:c.dir,P:JAM.lead(c.e)});n.u=c.dir>0?-n.P.len:eL[c.e]-.6;Object.assign(c,n)}}
  JAM.V=JAM.V.filter(c=>!(c.out&&c.a<=0))},
 where(c,u,o){if(u>=0){at(c.e,Math.min(u,eL[c.e]),o);const f=JAM.off(c.e,c.k)+c.jo*.6,q=clamp(u/5,0,1)*f;o.x-=o.uy*q;o.y+=o.ux*q}else{const P=c.P,s=Math.max(0,P.len+u);let i=0;while(i<P.length-2&&P.L[i+1]<s)i++;const L=(P.L[i+1]-P.L[i])||1,f=(s-P.L[i])/L;o.ux=(P[i+1][0]-P[i][0])/L;o.uy=(P[i+1][1]-P[i][1])/L;o.x=P[i][0]+(P[i+1][0]-P[i][0])*f-o.uy*.42*c.dir;o.y=P[i][1]+(P[i+1][1]-P[i][1])*f+o.ux*.42*c.dir}return o},
 roads(){for(const e of HWY){const on=evac&&!wet[e]&&flow[e]>1.2;ribbon(eP[e],eh[e]*2+.3,on?JAMC:INK.road,on?.84:.62)}ribbons();for(const e of HWY){const n=JAM.lanes(e);for(let k=1;k<n;k++){const w=(JAM.off(e,k)+JAM.off(e,k-1))/2,mid=Math.abs(k-n/2)<.1,key=e+'_'+k;const P=JAM[key]=JAM[key]||eP[e].map((_,i)=>{const s=eC[e][i];at(e,Math.min(s,eL[e]-.01),tmp);return[tmp.x-tmp.uy*w,tmp.y+tmp.ux*w]});if(mid)ribbon(P,px(1.3),INK.light,.75);else dashed(P,px(1.1),INK.light,.7,px(6),px(8))}}ribbons()},
 draw(){const t=JAM.t=JAM.t||{};for(const c of JAM.V){if(c.wait>0||c.a<=0)continue;JAM.where(c,c.u,t);if(!inView(t.x,t.y,5))continue;let ux=t.ux*c.dir-t.uy*c.ja*c.dir,uy=t.uy*c.dir+t.ux*c.ja*c.dir;const near=c.u<0?clamp((c.P.len+c.u)/2.4,0,1):1,z=clamp(Z.carW/1.0,.78,1)*(.4+.6*near),A=.84*c.a*(.2+.8*near),L=c.len*z,W=(c.truck?.98:.9)*z,ink=c.tone>.84?INK.gate:c.tone<.2?INK.red:c.tone<.36?INK.bus:INK.car;
   if(c.truck){const b=L*.70,h=L*.22;shape(t.x-ux*(L-b)/2,t.y-uy*(L-b)/2,ux,uy,b/2,W/2,1+.4*((c.tone*13.7)%1),.1,c.tone>.62?INK.wreck:c.tone>.4?INK.road:ink,A);shape(t.x+ux*(L-h)/2,t.y+uy*(L-h)/2,ux,uy,h/2,W*.46,1+.4*((c.tone*7.1)%1),.16,INK.car,A)}
   else shape(t.x,t.y,ux,uy,L/2,W/2,1+.4*((c.tone*13.7)%1),W*.2,ink,A)}shapes(1)}};
function startEvac(){evac=true;JAM.start();""")
R("function step(dt){T+=dt;","function step(dt){T+=dt;if(HWY.length){if(!JAM.on){JAM.on=1;JAM.fill()}JAM.step(dt)}")
R("  for(const e of crossings)if(ety[e]===3){span(e)}ribbons();","  if(HWY.length)JAM.roads();\n  for(const e of crossings)if(ety[e]===3){span(e)}ribbons();")
R("INK.car,.82);shapes(1);\n  for(const l of lines){l.mk","INK.car,.82);shapes(1);if(HWY.length)JAM.draw();\n  for(const l of lines){l.mk")
open(F,'w').write(s);print('highways')

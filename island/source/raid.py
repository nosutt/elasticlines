# UFOs fly in, fire all over the city, and fly off. Every shot has a target. Late in the game they hunt trains, boats, helicopters and cars. Both games
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:90],s.count(a));s=s.replace(a,b)
for F,ny in(('/home/claude/elasticlines/island/index.html',0),('/home/claude/nyc2/out/index.html',1)):
    s=open(F).read()
    i=s.index("   tick(dt){const D=DD;if((D.next-=dt)<0){D.next=Math.max(5,13-evT/28/TS)");j=s.index("     for(const b of D.B){const t0=b.t;b.t+=dt;",i)
    s=s[:i]+"""   /* how much they go for vehicles: not at all at first, mostly by the end */
   hunt(){return clamp((evT/K.time-.55)/.3,0,1)*.75},
   prey(x,y,r){const D=DD,K_=[[],[],[]],ok=q=>q&&hyp(q.x-x,q.y-y)<r&&!D.B.some(b=>b.t<.3&&b.who===q);const many=f=>f.length>1?f:[];/* never aims at the last one left */for(const t of many(trains.filter(t=>!t.lost))){const c=t.cars[1];if(c&&!t.lost&&ok(c)&&onLand(c.x,c.y)===1&&!D.B.some(b=>b.t<.3&&b.who===t))K_[0].push([t,()=>t.cars[1]])}for(const v of['boat','heli'].flatMap(k=>many(craft.filter(v=>v.st!=='sink'&&(v.kind==='boat')===(k==='boat')))))if(ok(v)&&v.x>XL-14&&v.x<XH+14&&v.y>LO-14&&v.y<HI+14)K_[1].push([v,()=>v]);for(const c of cars)if(!['lost','out','wreck','park'].includes(c.st)&&ok(c)&&onLand(c.x,c.y)===1)K_[2].push([c,()=>c]);const L=K_.filter(k=>k.length);if(!L.length)return null;const k=L[MR(0,L.length)|0];return k[MR(0,k.length)|0]},
   /* the next part of town: somewhere standing, far from where they have just been */
   spot(o){const D=DD;if(Math.random()<this.hunt()){const p=this.prey((XL+XH)/2,(LO+HI)/2,1e3);if(p){const q=p[1]();return[q.x,q.y]}}let best=null,m=-1;for(let k=0;k<14;k++){const b=homes[MR(0,homes.length)|0];if(b.gone&&k<12)continue;const d=Math.min(...(o?[[o.x,o.y],...o.been]:D.heat).map(h=>hyp(h[0]-b.c[0],h[1]-b.c[1])),1e3)+MR(0,10);if(d>m){m=d;best=b.c}}D.heat.push(best);if(D.heat.length>(BIG?9:5))D.heat.shift();return best},
   shoot(o){const D=DD,r=MR(1.5,2.6)*(BIG?1.3:1);if(Math.random()<this.hunt()){const p=this.prey(o.x,o.y,BIG?55:36);if(p){const q=p[1](),a=MR(0,TAU),m=r*(p[0].riders&&p[0].kind?MR(.45,2.6):MR(0,1.35)),ox=Math.cos(a)*m,oy=Math.sin(a)*m;D.B.push({x:q.x+ox,y:q.y+oy,ox,oy,who:p[0],tg:p[1],o,t:0,r});return true}}
    /* a block or a street corner, somewhere under it */
    for(let k=0;k<60;k++){const b=homes[MR(0,homes.length)|0],d=hyp(b.c[0]-o.x,b.c[1]-o.y);if(d>(BIG?30:20)+k*.25||b.gone&&k<40)continue;let x=b.c[0],y=b.c[1];if(Math.random()<.78&&b.node>=0){x=NX[b.node];y=NY[b.node]}x+=MR(-2.2,2.2);y+=MR(-2.2,2.2);if(onLand(x,y)!==1)continue;D.B.push({x,y,o,t:0,r});return true}return false},
   tick(dt){const D=DD,cx=(XL+XH)/2,cy=(LO+HI)/2,RR=BIG?185:112;if(!D.heat)D.heat=[];
     if((D.next-=dt)<0){D.next=Math.max(GAP0,GAP1-evT/28/TS)*MR(.8,1.25)/(BIG?1.7:1);const a=MR(0,TAU);D.S.push({x:cx+Math.cos(a)*RR,y:cy+Math.sin(a)*RR,vx:0,vy:0,v:MR(12,16),n:Math.round(MR(11,16)*(BIG?1.5:1)),f:0,k:3,to:this.spot(),s:0,been:[]})}
     for(const o of D.S){const away=o.n<=0;if(away&&!o.out){const d=hyp(o.x-cx,o.y-cy)||1,a=Math.atan2(o.y-cy,o.x-cx)+MR(-.5,.5);o.out=[cx+Math.cos(a)*RR*1.2,cy+Math.sin(a)*RR*1.2]}
       const q=o.out||o.to,d=hyp(q[0]-o.x,q[1]-o.y)||1,far=!o.out&&!o.near&&d>20,top=(o.out||far?34:27)*(BIG?1.7:1)*(o.out?1:clamp(d/9,.4,1)),k=Math.min(1,dt*(o.out?1.5:2.6));o.vx+=((q[0]-o.x)/d*top-o.vx)*k;o.vy+=((q[1]-o.y)/d*top-o.vy)*k;o.x+=o.vx*dt;o.y+=o.vy*dt;o.s+=dt;
       if(o.out){if(hyp(o.x-cx,o.y-cy)>RR||o.s>90)o.bye=1;continue}
       if(d<5){o.been.push(o.to);o.to=this.spot(o)}if(d<20)o.near=1;
       /* three quick shots, a breath, three more */
       if(o.near&&(o.f-=dt)<0){if(this.shoot(o)){o.n--;if(--o.k<=0){o.k=3;o.f=MR(1.0,1.6)/(BIG?1.5:1)}else o.f=MR(.16,.28)}else o.f=.2}}D.S=D.S.filter(o=>!o.bye);
     /* a shot at something moving follows it until it lands */
     for(const b of D.B)if(b.tg&&b.t<.22){const q=b.tg();if(q){b.x=q.x+b.ox;b.y=q.y+b.oy}}
""".replace('GAP0','8').replace('GAP1','18')+s[j:]
    R("They fly straight across and fire at anything.","They fly in, fire all over the city and leave.")
    R("They cross the city in straight passes, from any side, and fire at random. Their shots smash","They fly in from any side, fire all over the city and leave. Near the end they hunt trains, ferries, helicopters and cars. Their shots smash")
    open(F,'w').write(s);print('raid',ny)

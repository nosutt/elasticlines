# towards the end a UFO comes for a ferry: a yellow funnel of light straight down, the boat rises up it, and off they go together. Drag the boat's route to slip out. Both games
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:90],s.count(a));s=s.replace(a,b)
for F,ny in(('/home/claude/elasticlines/island/index.html',0),('/home/claude/nyc2/out/index.html',1)):
    s=open(F).read()
    R("   tick(dt){const D=DD,cx=(XL+XH)/2,cy=(LO+HI)/2,RR=BIG?185:112;if(!D.heat)D.heat=[];","""   /* the one that steals a ferry. It is quick but it turns badly, so a boat that changes course can slip out of the light */
   tow(dt){const D=DD,cx=(XL+XH)/2,cy=(LO+HI)/2,RR=BIG?185:112,H=17*SZ;if(D.an===undefined)D.an=K.time*MR(.54,.62);
     if(!D.A){if(evT<D.an||left<24)return;const L=craft.filter(v=>v.kind==='boat'&&v.st!=='sink'&&v.x>XL-20&&v.x<XH+20&&v.y>LO-16&&v.y<HI+16);if(!L.length){D.an=evT+3;return}const b=L[MR(0,L.length)|0],a=Math.atan2(b.y-cy,b.x-cx)+MR(-.6,.6);b.dash=0;D.A={x:cx+Math.cos(a)*RR,y:cy+Math.sin(a)*RR,vx:0,vy:0,v:MR(0,9),boat:b,st:'come',g:0,h:7,up:0,on:0,miss:0,t:0};alarm=Math.max(alarm,.6);say('A UFO is after a ferry. Move the boat!',6);return}
     const o=D.A,b=o.boat,leave=m=>{if(m)say(m,3);o.st='go';const a=Math.atan2(o.y-cy,o.x-cx)+MR(-.4,.4);o.out=[cx+Math.cos(a)*RR*1.5,cy+Math.sin(a)*RR*1.5];D.an=evT+MR(26,40)},fly=(X,Y,top,k,fx=0,fy=0)=>{const d=hyp(X-o.x,Y-o.y)||1,t=Math.min(top,d*2.4);o.vx+=((X-o.x)/d*t+fx-o.vx)*Math.min(1,dt*k);o.vy+=((Y-o.y)/d*t+fy-o.vy)*Math.min(1,dt*k);return d};
     if((o.st==='come'||o.st==='beam')&&(b.st==='sink'||!craft.includes(b)))leave();
     /* it copies the boat's course, a moment late. That is how a sharp turn fools it */
     if(o.st==='come'||o.st==='beam'){const k=Math.min(1,dt*(o.st==='come'?4:LAG));o.bx=(o.bx||0)+(b.ux*b.v-(o.bx||0))*k;o.by=(o.by||0)+(b.uy*b.v-(o.by||0))*k}
     if(o.st==='come'){const d=fly(b.x,b.y,38*(BIG?1.3:1),5,o.bx,o.by);o.h+=((d<30*SZ?H:7)-o.h)*Math.min(1,dt*2);if(d<3*SZ&&o.h>H*.8){o.st='beam';o.t=0}}
     else if(o.st==='beam'){o.t+=dt;o.h+=(H-o.h)*Math.min(1,dt*3);const d0=hyp(b.x-o.x,b.y-o.y),d=(fly(b.x,b.y,BIG?5:4.2,2.4,o.bx,o.by),d0);if(d<3.5*SZ){o.g+=dt/2.9;o.miss=0;b.tow=.2}else{o.g=Math.max(0,o.g-dt*.5);o.miss+=dt}
       if(o.g>=1){const S=o.S=Object.assign({},b,{v:0,st:'up',riders:b.riders.slice()});o.dx=b.x-o.x;o.dy=b.y-o.y;for(const p of S.riders)p.bw=null;b.riders=[];b.st='sink';b.w=-1;redo=true;o.st='lift';shake=Math.max(shake,.25);say(S.riders.length?'The UFO has a ferry, with everyone on it.':'The UFO has an empty ferry.',5)}else if(o.miss>2||o.t>17)leave('The ferry got away.')}
     else if(o.st==='lift'){fly(o.x,o.y,0,3);o.up=Math.min(1,o.up+dt/2.6);if(o.up>=1)leave()}
     else{fly(...o.out,(o.S?23:34)*(BIG?1.7:1),o.S?.8:1.5);if(!o.S)o.h+=(7-o.h)*Math.min(1,dt*2)}
     o.on=clamp(o.on+(o.st==='beam'||o.S?dt*2.6:-dt*3),0,1);o.x+=o.vx*dt;o.y+=o.vy*dt;
     if(o.S&&o.st==='go')o.sh=Math.min(1,(o.sh||0)+dt/1.1);
     if(o.S){const S=o.S,u=o.up*o.up*(3-2*o.up),c=Math.cos(dt*.55*(1-.6*(o.st==='go'))),q=Math.sin(dt*.55*(1-.6*(o.st==='go'))),x=S.ux;S.ux=x*c-S.uy*q;S.uy=x*q+S.uy*c;S.big=1+.14*u;S.x=o.x+o.dx*(1-u)-o.vx*.05*u;S.y=o.y+o.dy*(1-u)-u*(H-8.6*SZ);S.riders.forEach((p,k)=>{deck(S,k,sq);p.x=sq.x;p.y=sq.y});
       /* gone for good once they are off the map */
       if(S.riders.length&&(o.x<XL-12||o.x>XH+12||o.y<LO-12||o.y>HI+12||left<2)&&o.st==='go'&&(hyp(o.x-cx,o.y-cy)>RR*.8||left<2)){for(const p of S.riders)lose(p);S.riders=[]}}
     if(o.st==='go'&&hyp(o.x-cx,o.y-cy)>RR*1.2){if(o.S)for(const p of o.S.riders)lose(p);D.A=null}},
   tick(dt){this.tow(dt);const D=DD,cx=(XL+XH)/2,cy=(LO+HI)/2,RR=BIG?185:112;if(!D.heat)D.heat=[];""")
    # nobody else shoots the boat it wants
    R("many(craft.filter(v=>v.st!=='sink'&&(v.kind==='boat')===(k==='boat')))","many(craft.filter(v=>v.st!=='sink'&&!(D.A&&D.A.boat===v)&&(v.kind==='boat')===(k==='boat')))")
    # a ferry you drag while it is being chased guns its engine
    R("lay(v);v.told=0;v.rush=0;","lay(v);v.told=0;v.rush=0;const run_=DD.A&&DD.A.boat===v&&!DD.A.S;if(run_)v.dash=3.6;")
    a="else if(v.st==='go')send(v,v.riders.length?'b':v.to);"
    R(a,a+"if(run_&&v.st==='load')send(v,v.to==='a'?'b':'a');")
    R("  const P=v.leg,left2=P.len-v.s;let j=0;","  if(v.dash>0)v.dash-=dt;if(v.tow>0)v.tow-=dt;const P=v.leg,left2=P.len-v.s;let j=0;")
    R("*clamp((nose-.45)/.45,.004,1);v.v+=","*clamp((nose-.45)/.45,.004,1)*(v.dash>0?1.8:1)*(v.tow>0?.65:1);v.v+=")
    R("-v.v,-25*dt,6*dt)","-v.v,-25*dt,(v.dash>0?18:6)*dt)")
    a="const HU=tint(hex('#6C8093')),GL=[.55,.90,.84];for(const s of DD.S){const x=s.x,y=s.y-7+"
    R(a,"""/* the funnel: narrow under the saucer, wide on the water, with light running up it */
    const A=DD.A;if(A&&A.on>0){const u=A.up*A.up*(3-2*A.up),x=A.x,y0=A.y-A.h+1.2*SZ,sh=(A.sh||0)**2*(3-2*(A.sh||0)),foot=A.y+2.6*SZ,y1=A.S?foot+(A.S.y+2.4*SZ-foot)*sh:foot,M=(y0+y1)/2,L=Math.max(.5,(y1-y0)/2),W=Math.max(4.7*SZ,Z.boat*.66)*(.45+.55*A.on)*(1-.34*sh),a=A.on*(.93+.07*Math.sin(boil*1.7)),YL=[1,.88,.24],Y2=[1,.88,.36];
      shape(x,M,0,1,L,W,3,0,GLOW,.84*a);shapes();shape(x,M,0,1,L,W*.97,3,0,Y2,.62*a);shapes(1);
      for(let i=-2;i<=2;i++){const a0=x+i*.10*W,a1=x+i*.37*W;stamp((a0+a1)/2,M,Math.atan2(y1-y0,a1-a0)+Math.PI/2,W*.24,L*1.03,i&1?3:2,YL,(.55+.25*hsh(i+9,boil>>2))*a,hsh(i+5))}stamp(x,y1,0,W*1.12,W*.36,1,YL,.75*a*(1-sh),.3);stamps(1);
      for(let k=0;k<6;k++){const f=(evT*.7+k/6)%1,w=W*(1-.72*f);stamp(x+(hsh(k,3)-.5)*w*.25,y1-(y1-y0)*f,(hsh(k,4)-.5)*.3,w*(.42+.2*hsh(k,5)),w*.13,1,GLOW,.6*a*Math.sin(Math.PI*f),k*.21)}stamps(0)}
    /* the boat shows inside the light */if(A&&(A.S||A.on>.3&&A.st==='beam'&&craft.includes(A.boat))){hull(A.S||A.boat);shapes()}
    const HU=tint(hex('#6C8093')),GL=[.55,.90,.84];for(const s of A?[...DD.S,A]:DD.S){const x=s.x,y=s.y-(s.h||7)+""")
    R("Near the end they hunt trains, ferries, helicopters and cars.","Near the end they hunt trains, ferries, helicopters and cars. One may come to lift a ferry away in a yellow beam. Drag the ferry somewhere else to shake it off.")
    s=s.replace('LAG','.75')
    open(F,'w').write(s);print('abduct',ny)

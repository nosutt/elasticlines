# the city's cars stay in its streets: a lockdown parks them at the kerb, and in the evacuation most are left where the traffic stopped, in their own colours. No new ones appear. Runs after highway.py
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:90],s.count(a));s=s.replace(a,b)
BODY=r'''# shelter in place: at the kerb, not inside a building. They pull out again when the blocks around them are let go
R("for(const c of cars)if(c.st==='go'&&!isX(c.e)){c.car=1;goHome(c)}}","for(const c of cars)if(c.st==='go'&&!isX(c.e))park(c)}")
R("if(shelter&&!evac&&!isExit[n]){c.car=1;goHome(c);return -1}","if(shelter&&!evac&&!isExit[n]){c.s=Math.min(c.s,eL[c.e]);park(c);return -1}")
R("function setShelter(on){","function park(c){c.st='park';c.v=0;c.aside=c.aside||0;c.path=[];c.pi=0;c.re=rand(.3,3);const b=nearHome(c.x,c.y);c.hb=b}\nfunction setShelter(on){")
R("if(c.st==='out'||c.st==='home')continue;if(f<0)","if(c.st==='out'||c.st==='home'||c.st==='park')continue;if(f<0)")
R("function giveUp(dt){for(const c of cars){","function curbs(dt){for(const c of cars){if(c.st==='park'){c.aside=Math.min(1,c.aside+dt/1.6);if(!(c.hb&&c.hb.held)&&(c.re-=dt)<0)c.st='go'}else if(c.st==='go'&&c.aside>0)c.aside=Math.max(0,c.aside-dt/1.2)}}\n/* is there room to leave a car here? */\nconst kerb=c=>!cars.some(o=>o!==c&&o.e===c.e&&o.d===c.d&&(o.st==='wreck'||o.st==='park')&&Math.abs(o.s-c.s)<Z.carL*(c.bus||o.bus?1.9:1.35));\nfunction giveUp(dt){for(const c of cars){")
i=s.index("function moveCars(dt){")+len("function moveCars(dt){");s=s[:i]+"curbs(dt);"+s[i:]
R("c.st==='home'||c.st==='wreck'&&c.aside>=1)continue;const k=c.e*2+c.d","c.st==='home'||(c.st==='wreck'||c.st==='park')&&c.aside>=1)continue;const k=c.e*2+c.d")
R("c.aside>=1?.4:1.2):c.bus?2:1}","c.aside>=1?.4:1.2):c.st==='park'?.4:c.bus?2:1}")
# the evacuation: eight in ten never make it to a bridge. They stop along the way, the people get out and walk, and the car stays
R("function startEvac(){evac=true;","function startEvac(){evac=true;for(const c of cars){c.stay=rnd()<.82;c.quit=rand(4,42);c.q=rand(.12,.85)}")
R("      const n=c.d?eb[e]:ea[e];if(c.s>len-"+NR+"){const f=evac?carN[n]","      if(evac&&c.stay&&!isX(e)&&c.s>.9&&c.s<len-.9){const f=carN[c.d?eb[e]:ea[e]],by=f>=0&&isX(f);if((evT>c.quit||by&&c.s>len*c.q)&&kerb(c)){wreck(c);continue}}if(evac&&c.stay&&!isX(e)&&c.s>=len-.9){const f=carN[c.d?eb[e]:ea[e]];if(f>=0&&isX(f)"+HW+")c.stay=false}\n      const n=c.d?eb[e]:ea[e];if(c.s>len-"+NR+"){const f=evac?carN[n]")
# left behind, not faded away. Only what the disaster destroyed goes grey
R("c.st==='wreck'||c.st==='lost'?INK.wreck:c.bus?INK.bus","c.st==='lost'?INK.wreck:c.bus?INK.bus")
# a meteor's target: yellow where it will land, lifted off whatever is under it, and a dark ring that tightens until it hits
i=s.index("stamp(m.x,m.y,sd*6,R*1.1,R*1.1,1,[.93,.50,.46],.45+.55*f,sd);stamps(1);");e=".85,sd+.4);stamps(1,1);";j=s.index(e,i)+len(e)
s=s[:i]+"""const hot=m.t<2&&boil%4<2,show=clamp((6.5-m.t)/.5,0,1);stamp(m.x,m.y,sd*6,R*1.16,R*1.12,1,WET,1.25*show,sd);stamp(m.x,m.y,sd*6+1.3,R*1.02,R*1.05,1,WET,1.1*show,sd+.2);stamps(0);
        stamp(m.x,m.y,sd*6,R*1.18,R*1.14,1,hot?[.99,.62,.10]:[1,.80,.13],1.05*show,sd);stamps(1);
        {const g=1-f,Q=R*(1+2.3*g*(.55+.45*g)),K=[.13,.10,.16],w=Math.max(px(2.6),.5)*(1+.5*f),q1=seedL;seedL=sd;const P=ringOf(m.x,m.y,Q,56).map((p,i)=>{const a=i/56*TAU,k=1+.018*Math.sin(a*3+sd*9)+.012*Math.sin(a*5+sd*20);return[m.x+(p[0]-m.x)*k,m.y+(p[1]-m.y)*k]});ribbon(P,w,K,.92*show);
          for(let i=0;i<4;i++){const a=i*TAU/4+sd*.3,c=Math.cos(a),z=Math.sin(a),r0=Q-R*.10,r1=Q-R*.62;ribbon([[m.x+c*r0,m.y+z*r0],[m.x+c*(r0+r1)/2,m.y+z*(r0+r1)/2],[m.x+c*r1,m.y+z*r1]],w*.95,K,.92*show)}ribbons();seedL=q1;for(const p of people)if(!DOTS.has(p.st)&&p.st!=='out'&&hyp(p.x-m.x,p.y-m.y)<R*1.25)dot(p,Z.dot*p.r*(p.kid?.78:1));disc(m.x,m.y,R*.13,K,.92*show);shapes()}"""+s[j:]
open(F,'w').write(s);print('parked',ny)
'''
for F,ny,NR,HW in(('/home/claude/elasticlines/island/index.html',0,'2.6','&&!isH(f)'),('/home/claude/nyc2/out/index.html',1,'1.6','')):
    s=open(F).read();exec(BODY)

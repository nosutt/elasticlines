"""New York = the island's game (core.js, draw.js) on the real city map. Every change is an exact, counted replacement."""
c=open('/home/claude/isl/core.js').read();d=open('/home/claude/isl/draw.js').read()
def rc(a,b,n=1):
    global c;assert c.count(a)==n,('core',c.count(a),a[:90]);c=c.replace(a,b)
def rd(a,b,n=1):
    global d;assert d.count(a)==n,('draw',d.count(a),a[:90]);d=d.replace(a,b)
def cut(s,a,b):i=s.index(a);j=s.index(b,i);return i,j
# ---------- constants
rc("/* Evacuate: the island. A small city, two bridges, two tunnels, two shores, and the open sea to the north.\n   One unit is about 4 pixels on a phone.","/* Evacuate New York: the island's game on the real city. The surge comes up the harbor from the south, and the way out is New Jersey.\n   One unit is about 380 feet, or 4 pixels on a phone.")
rc("FPS=12,W=100,H=216.4,","FPS=12,CX=49,CY=117,VH0=228,BOT=227,dp=y=>BOT-y,")
i,j=cut(c,"const K={","\n");c=c[:i]+"const K={people:3432,each:2500,time:600,flood:390,room:1.15,cross:1.1,jam:1.1,crawl:.13,mix:.06,clear:.5,pier:16,rush:26,giveup:26,walk:.62,run:1.55,crash:.004,layover:7,cap:8,shove:.9,cool:650,hot:1700,burst:1,lead:1.9,calmN:360,cars:150};"+c[j:]
# ---------- streets
rc("const isX=i=>ety[i]>2,","const isX=i=>ety[i]===3||ety[i]===4,")
rc("Math.max(isX(i)?6:4,l*eh[i]*2/K.room*(isX(i)?K.cross:1))","Math.max(isX(i)?6:3,l*eh[i]*2/K.room*(isX(i)?K.cross:1))")
rc("y0,y1,x0,x1,n:0,n0:0","y0:b.y[0],y1:b.y[1],x0:b.x[0],x1:b.x[1],n:0,n0:0");rc("shade:rnd(),line:y0,","shade:rnd(),line:b.y[0],")
# ---------- subway: side by side lines, and ends that lead out
rc("const l={n:r.n,hex:r.c,","const l={n:r.n,g:r.g,lane:r.lane,out0:P[0][0]<-17,out1:P[P.length-1][0]>116&&P[P.length-1][1]<60,hex:r.c,")
rc("const a=lines[i],b=lines[j];for(let p=0;p<a.m;p++)","const a=lines[i],b=lines[j];if(a.hex===b.hex)continue;for(let p=0;p<a.m;p++)")
rc("if(Math.abs(z)<.03)continue;const t=","if(Math.abs(z)<.05)continue;const t=")
rc("sn=clamp(Math.abs(z)/.36,.35,1);a.X.push","sn=clamp(Math.abs(z)/.36,.35,1);if(a.X.some(o=>o.o===b&&Math.abs(o.s-sa)<2))continue;a.X.push")
rc("let cam={x:W/2,y:H/2,z:1}","let cam={x:CX,y:CY,z:1}")
i,j=cut(c,"const Z={};function sizes(){","\n");c=c[:i]+"const Z={};function sizes(){const g=Math.pow(clamp(cam.z,1,8),.62);Z.dot=px(2.05*g);Z.carL=px(4.6*g);Z.carW=px(2.5*g);Z.tL=px(7*g);Z.tW=px(4.3*g);Z.tG=Z.tL*.14;Z.line=px(1.55*g);Z.gauge=px(3.9*g);Z.boat=px(17*g);Z.heli=px(23*g);Z.st=px(2.7*g)}"+c[j:]
rc("track=back=>(back?-.5:.5)*Z.gauge;","track=(l,back)=>(back?-1:1)*(l.lane+.5)*Z.gauge;")
rc("off=track(p.d<0)","off=track(l,p.d<0)")
rc("for(let k=0;k<K.trains;k++){const t={l,u:(k+.25)/K.trains*2*l.len","for(let n=Math.max(2,Math.round(l.len/24)),k=0;k<n;k++){const t={l,u:(k+.25)/n*2*l.len")
rc("const DOOR=6.5,REACH=9.5;","const DOOR=3,REACH=4.6;")
rc("r=.62*Math.sqrt(i)","r=.36*Math.sqrt(i)");rc("&&!inHouse(x,y))","&&nearEdge(x,y,.62))");rc("Math.cos(a)*1.2","Math.cos(a)*.5");rc("Math.sin(a)*1.2","Math.sin(a)*.5")
rc("t.cars[1].y<front&&onLand","dp(t.cars[1].y)<front&&onLand");rc("say(`The water took a ${l.n.toLowerCase()} train.`,4)","say(`The water took a ${lname(l)} train.`,4)")
rc("evac&&q.st.y<front+4)continue;const d=(q.s","evac&&dp(q.st.y)<front+4)continue;const d=(q.s")
rc("if(q0.y<front+2&&q0.y<q1.y&&onLand(q0.x,q0.y)===1){t.u=2*L-t.u;","if(dp(q0.y)<front+2&&q0.y>q1.y&&onLand(q0.x,q0.y)===1){t.u=2*L-t.u;for(const r of t.riders)if(r)r.goal=0;")
rc("evac?8:6.5,","evac?7:5,")
# who gets off, and who may get on: a train only helps if it goes somewhere better
rc("    /* keep seats for people you sent","""    const ahead=p.d>0?stop.up:stop.dn;
    if(evac)for(let i=0;i<t.riders.length;i++){const r=t.riders[i];if(r&&(r.goal===0||r.goal===st||r.goal&&!r.goal.L.some(q=>q.l===l&&q.on))){if(r.goal===0&&ahead&&stop.c[p.d>0?0:1]<=st.best+8){r.goal=ahead.to;continue}t.riders[i]=null;unmark(r);r.x=st.x;r.y=st.y;r.at=null;r.e=undefined;r.off=T;flee(r,st.node)}}
    /* keep seats for people you sent""")
rc("const list=atDoor(st.x,st.y,st.node,o=>o===st,free?99:0);","const go=!evac||ahead&&stop.c[p.d>0?0:1]<=st.best+8,list=atDoor(st.x,st.y,st.node,o=>o===st,free&&go?99:0);")
rc("a.k=k;a.hops=1+(rnd()*4|0);n++}","a.k=k;a.goal=ahead?ahead.to:0;a.hops=1+(rnd()*6|0);n++}")
rc("if(u0<L&&t.u>=L||t.u>=2*L){t.u=t.u>=2*L?0:L;t.last=null;t.v=0;t.dwell=K.layover;","if(u0<L&&t.u>=L||t.u>=2*L){t.u=t.u>=2*L?0:L;t.last=null;t.v=0;const out=t.u?l.out1:l.out0;t.dwell=out?K.layover:2;")
rc("for(const r of t.riders)if(r){if(evac)freed(r,'train');else{r.at=null;goInside(r,homes[rnd()*homes.length|0].node,rand(3,12))}}t.riders=[]}}","if(evac&&!out){for(const r of t.riders)if(r)r.goal=0;return}for(const r of t.riders)if(r){if(evac)freed(r,'train');else{r.at=null;goInside(r,homes[rnd()*homes.length|0].node,rand(3,12))}}t.riders=[]}}\nconst lname=l=>/^(PATH|NJ)/.test(l.n)?l.n:l.g.toLowerCase();")
rc("    const list=atDoor","    const list=atDoor",0)
rc("Math.max(0,Math.min(free-kept,Math.round(K.cap*calm(list,st.x,st.y))-t.riders.filter(r=>r&&!r.grp).length))","Math.max(0,Math.min(free-kept,Math.round(K.cap*calm()+rnd()-.5)-t.riders.filter(r=>r&&!r.grp).length))")
# ---------- elastic
rc("const EM=240;","const EM=380;");rc("for(let s=5;s<F.len-3;s+=5)if(!F.S.some(q=>Math.abs(q.s-s)<2.6))","for(let s=2;s<F.len-1.5;s+=2)if(!F.S.some(q=>Math.abs(q.s-s)<1.2))")
rc("nearOn(l,k.p[0],k.p[1],from,from+90)","nearOn(l,k.p[0],k.p[1],from,from+120)")
rc("for(const o of lines){if(o===l)continue;","for(const o of lines){if(o===l||o.hex===l.hex)continue;")
rc("if(Math.abs(z)/m<.09)continue;","if(Math.abs(z)/m<.14)continue;")
rc("const s=(p+t)*a.len/a.m,os=","const s=(p+t)*a.len/a.m;if(a.X.some(x=>x.o===b&&Math.abs(x.s-s)<2))continue;const os=")
rc("k.p[0]>9&&k.p[0]<91&&Math.abs(k.i-mid)/EM*l.len<30","k.p[0]>-14&&k.p[0]<113&&Math.abs(k.i-mid)/EM*l.len<14")
# ---------- land and water
i,j=cut(c,"const GS=1,GX=-24","/* ---------- ferries and helicopters");c=c[:i]+"""const GS=.5,GX=-19,GY=-12,GW=274,GH=480,ground=new Uint8Array(GW*GH),room=new Uint8Array(GW*GH);
const gcell=(x,y)=>clamp((y-GY)/GS|0,0,GH-1)*GW+clamp((x-GX)/GS|0,0,GW-1),cxy=c=>[GX+(c%GW+.5)*GS,GY+((c/GW|0)+.5)*GS];
for(const g of MAP.land)for(let t=0;t<g.t.length;t+=3){const[a,b,c]=[0,1,2].map(i=>g.p[g.t[t+i]]),I=x=>(x-GX)/GS|0,J=y=>(y-GY)/GS|0,x0=Math.max(0,I(Math.min(a[0],b[0],c[0]))),x1=Math.min(GW-1,I(Math.max(a[0],b[0],c[0]))+1),y0=Math.max(0,J(Math.min(a[1],b[1],c[1]))),y1=Math.min(GH-1,J(Math.max(a[1],b[1],c[1]))+1),A=(b[0]-a[0])*(c[1]-a[1])-(c[0]-a[0])*(b[1]-a[1]);if(!A)continue;for(let j=y0;j<=y1;j++)for(let i=x0;i<=x1;i++){const x=GX+(i+.5)*GS,y=GY+(j+.5)*GS,u=((b[0]-x)*(c[1]-y)-(c[0]-x)*(b[1]-y))/A,v=((c[0]-x)*(a[1]-y)-(a[0]-x)*(c[1]-y))/A;if(u>=-.001&&v>=-.001&&u+v<=1.001)ground[j*GW+i]=g.k}}
const onLand=(x,y)=>ground[gcell(x,y)];   // 0 water, 1 New York, 2 New Jersey
/* water a ferry can really reach, and how far each bit is from land */
{const sea=new Uint8Array(GW*GH),Q=[gcell(18,176)];sea[Q[0]]=1;while(Q.length){const c=Q.pop();for(const o of[1,-1,GW,-GW]){const n=c+o;if(n>=0&&n<GW*GH&&!ground[n]&&!sea[n]){sea[n]=1;Q.push(n)}}}
 let B=[];for(let i=0;i<GW*GH;i++)if(!sea[i])B.push(i);else room[i]=9;for(let d=1;d<8;d++){const N=[];for(const c of B)for(const o of[1,-1,GW,-GW]){const n=c+o;if(n>=0&&n<GW*GH&&room[n]===9){room[n]=d;N.push(n)}}B=N}}
const coast=[[],[]];for(let i=0;i<GW*GH;i++)if(room[i]===1){const[x,y]=cxy(i);if(x<-6||x>104||y<2||y>212)continue;let isl=0,main=0;for(const[a,b]of[[1,0],[-1,0],[0,1],[0,-1]]){const g=onLand(x+a*GS,y+b*GS);if(g===1)isl=1;if(g>1)main=1}if(isl)coast[0].push([x,y]);if(main)coast[1].push([x,y])}
const nearCoast=(k,x,y)=>{let b=1e9,r=null;for(const p of coast[k]){const d=(p[0]-x)**2+(p[1]-y)**2;if(d<b){b=d;r=p}}return r.slice()};
const nearSea=(x,y)=>{let c=gcell(x,y);if(room[c])return c;let b=1e9,k=c;for(let i=0;i<GW*GH;i++)if(room[i]){const[a,d]=cxy(i),m=(a-x)**2+(d-y)**2;if(m<b){b=m;k=i}}return k};
const sG=new Float32Array(GW*GH),sF=new Int32Array(GW*GH),sD=new Uint8Array(GW*GH);
function sail(x0,y0,x1,y1){const a=nearSea(x0,y0),b=nearSea(x1,y1);sG.fill(1e9);sF.fill(-1);sD.fill(0);hq.length=hf.length=0;sG[a]=0;const bx=b%GW,by=b/GW|0,h=c=>hyp(c%GW-bx,(c/GW|0)-by);hpush(a,h(a));
  while(hq.length){const c=hpop();if(sD[c])continue;sD[c]=1;if(c===b)break;for(let k=0;k<8;k++){const o=[1,-1,GW,-GW,GW+1,GW-1,-GW+1,-GW-1][k],n=c+o;if(n<0||n>=GW*GH||!room[n]||sD[n])continue;const g=sG[c]+(k<4?1:1.414)*(1+Math.max(0,5-room[n])*.3);if(g<sG[n]){sG[n]=g;sF[n]=c;hpush(n,g+h(n))}}}
  let P=[];for(let c=b;c>=0;c=sF[c])P.push(cxy(c));P.reverse();if(P.length<2)P=[cxy(a),cxy(b)];return P}

"""+c[j:]
# ---------- ferries and helicopters
rc("const craft=[],NP=36;","const craft=[],NP=72;")
rc("v.side=onLand(...v.B)||(v.B[0]<50?2:3)","v.side=2")
i,j=cut(c,"addCraft('boat',[21,90]","const rev=");U=lambda *a:'['+','.join(str(round(x/3.9,1)) for x in a)+']'
B=[((152,433),(127,375),.1),((112,602),(83,527),.4),((144,647),(70,607),.5),((244,494),(70,600),.2),((247,620),(80,530),.7),((173,646),(66,620),.3),((115,730),(60,640),.6),((222,268),(210,232),.2)]
Hh=[((150,470),(80,470),.3),((236,470),(100,430),.6),((330,230),(230,190),.4)]
c=c[:i]+''.join(f"addCraft('boat',{U(*a)},{U(*b)},{f});" for a,b,f in B)+"\n"+''.join(f"addCraft('heli',{U(*a)},{U(*b)},{f});" for a,b,f in Hh)+"\n"+c[j:]
rc("if(hyp(v.x-f[0],v.y-f[1])<1.5","",0)
rc("top=v.kind==='boat'?(evac?5.4:3.6):(evac?9.5:7)","top=v.kind==='boat'?(evac?6.6:4):(evac?9.5:6)")
rc("Math.round(v.cap*calm(L))","Math.round(v.cap*calm()+rnd()*.6-.3)")
# ---------- people
rc("+rnd()*22;if(d<b)","+rnd()*7;if(d<b)");rc("NY[ea[e]]-NY[n])<34)","NY[ea[e]]-NY[n])<16)")
rc(".8+p.at.q*.42","  .5+p.at.q*.16".strip())
rc("NY[v.pick.node]>front)S.push([v.pick.node,9]);for(const s of stations)if(s.y>front+4&&s.L.some(q=>q.on))S.push([s.node,12]);\n","dp(NY[v.pick.node])>front)S.push([v.pick.node,v.kind==='boat'?14:22]);\n")
rc("spread(allD,allN,S,1,c);spread(onD,onN,ex,1,c);","spread(onD,onN,ex,1,c);rails();for(const s of stations)if(s.best<1e8&&dp(s.y)>front+4)S.push([s.node,s.best+7]);spread(allD,allN,S,1,c);")
rc("/* what everyone wants once the siren goes","""/* where each train leads: out of the city, or to a stop closer to a way out */
function rails(){for(const s of stations)s.best=1e9;const W2=s=>Math.min(s.best,onD[s.node]);for(let r=0;r<3;r++)for(const l of lines){const Q=l.S.slice().sort((a,b)=>a.s-b.s);for(const d of[1,-1]){let to=null,v=(d>0?l.out1:l.out0)?0:1e9,at0=d>0?l.len:0;for(const q of d>0?Q.reverse():Q.reverse()){q.c=q.c||[1e9,1e9];const dry=!evac||dp(q.st.y)>front+4;if(!q.on||!dry){if(d>0)q.up=null;else q.dn=null;q.c[d>0?0:1]=1e9;continue}const cost=v+Math.abs(at0-q.s)*.24+3,ok=cost<onD[q.st.node]*.92;q.c[d>0?0:1]=ok?cost:1e9;if(d>0)q.up=ok?{to}:null;else q.dn=ok?{to}:null;if(ok&&cost<q.st.best)q.st.best=cost;const w=W2(q.st)+3;if(w<v+Math.abs(at0-q.s)*.24-1){v=w;at0=q.s;to=q.st}}}}}
/* what everyone wants once the siren goes""")
rc("g.at.q<24","g.at.q<16")
rc("if(s.node===n&&s.y>front+4&&s.q<24&&s.L.some(q=>q.on)&&(allN[n]<0||rnd()<.45))","if(s.node===n&&dp(s.y)>front+4&&s.q<18&&s.best<1e8&&s.L.some(q=>q.on)&&T-(p.off||-99)>.5&&(allN[n]<0||s.best<allD[n]+12&&rnd()<.35))")
rc("const w=waitAt","",0)
rc("const gA=","",0)
rc("const k=o.k2=o.x<50?2:3,","const k=o.k2=2,");rc("const BU=8.5,BV=4.6,","const BU=5.6,BV=3.1,")
rc("return x<-22||x>122||y>214||onLand(x,y)===k","return x<-18||y<-12||onLand(x,y)===k")
rc("for(let i=0;i<46;i++){const e=streetE[rnd()*streetE.length|0],g={n:-1}","for(let i=0;i<K.calmN/3;i++){const e=streetE[rnd()*streetE.length|0],g={n:-1}")
rc("for(let i=0;i<46;i++){const e=streetE[rnd()*streetE.length|0],c={bus","for(let i=0;i<K.cars;i++){const e=streetE[rnd()*streetE.length|0],c={bus")
rc("f*eL[p.e]+k*.9","f*eL[p.e]+k*.5");rc("p.s=k*.9","p.s=k*.5");rc("s0+(k-m/2)*.8","s0+(k-m/2)*.42")
rc("want={hospital:64,school:50,church:20}","want={hospital:22,school:18,church:7}")
rc("b.a*(.6+b.shade)","b.w*(.75+b.shade*.5)",2)
rc("if(fY(t)>b.y0-1){","if(fY(t)>dp(b.y1)-1){")
rc("return k<=0?-9:50+106*k+3.2*Math.sin(k*42)+1.6*Math.sin(k*97)","return k<=0?-9:2+212*k+3*Math.sin(k*42)+1.5*Math.sin(k*97)")
rc("&&!(evac&&s.y<front+4))}","&&!(evac&&dp(s.y)<front+4))}")
rc("if(tmp.y<front){wet[e]=1","if(dp(tmp.y)<front){wet[e]=1");rc("if(b.y1<front){b.gone=1","if(dp(b.y0)<front){b.gone=1")
rc("if(p.y<front&&p.st!=='out'","if(dp(p.y)<front&&p.st!=='out'");rc("if(c.y<front&&c.st!=='out'","if(dp(c.y)<front&&c.st!=='out'")
rc("(p.x<-21||p.x>121||p.y>213)","(p.x<-18||p.y<-11)");rc("(cars[i].x<-21||cars[i].x>121||cars[i].y>213)","(cars[i].x<-18||cars[i].y<-11)")
rc("evac&&p.y<front+8)","evac&&dp(p.y)<front+6)");rc("if(evac&&p.y<front+5)unmark","if(evac&&dp(p.y)<front+4)unmark");rc("!o.board&&o.y<front+4","!o.board&&dp(o.y)<front+4")
rc("p.y+=dt*.8*p.sp;","p.y-=dt*.8*p.sp;")
rc("b.n/rand(35,120)/4.4","b.n/rand(70,280)/4.4");rc("rnd()<.65?rand(14,48):0","rnd()<.65?rand(20,70):0")
rc("p.ord?1.8:K.walk","p.ord?1.2:K.walk")
rc("homeward(p,dt,2.6)","homeward(p,dt,1.4)");rc("homeward(c,dt,3)","homeward(c,dt,1.8)")
rc("roam(p,dt,1.7*p.sp)","roam(p,dt,1.3*p.sp)");rc("roam(c,dt,3.4*c.sp)","roam(c,dt,2.6*c.sp)")
rc("(eL[e]-p.s)/7)","(eL[e]-p.s)/3)");rc("m=isX(e)?(p.d?1.6:eL[e]-1.6):eL[e]/2","m=isX(e)?(p.d?1.2:eL[e]-1.2):eL[e]/2")
rc("p.s<m&&p.s>m-.9","p.s<m&&p.s>m-.5");rc("p.s+v*dt+.3>=m","p.s+v*dt+.2>=m")
rc("m-c.s<1.6)","m-c.s<.9)");rc("if(c.s>len-2.6)","if(c.s>len-1.6)");rc("c.s>len-1.3&&","c.s>len-.8&&")
rc("(evac?4.4:2.4)*c.sp","(evac?2.9:1.5)*c.sp")
rc("K.crash*(evT<45?1.6:.7)","K.crash*(evT<60?1.4:.5)")
# messages use the real names
rc("the ${en[e].toLowerCase()}. Tap No cars","the ${en[e]}. Tap No cars");rc("say(`The ${en[e].toLowerCase()} is moving.`,3)","say(`The ${en[e]} is moving.`,3)")

# ================= drawing
i,j=cut(d,"/* the sea: calm wash","const pLand=");sea=d[i:j]
sea=sea.replace("vec2 q=w*kz;float h=","vec2 q=w*kz;float Y=227.-w.y;float h=",1);assert sea.count("w.y-storm*60.")==1 and sea.count("float r=w.y+")==1
sea=sea.replace("smoothstep(95.,0.,w.y-storm*60.","smoothstep(75.,0.,Y-storm*60.").replace("float r=w.y+","float r=Y+").replace("smoothstep(46.,8.,w.y)","smoothstep(70.,20.,Y)");assert "smoothstep(70.,20.,Y)" in sea
d=d[:i]+sea.replace("weather rolling down from the north","weather rolling up from the harbor")+d[j:]
# every real block, coloured by the neighborhood it belongs to
i,j=cut(d,"const pBlock=","const pShape=");d=d[:i]+"""const pBlock=prog(`in vec2 a;in float b;uniform highp sampler2D S;out vec2 w;flat out vec4 B;flat out vec3 E;void main(){w=a/250.-vec2(20.,14.);int i=int(b);float s=fract(sin(float(gl_VertexID/4)*0.+b*12.9898)*43758.5453);if(i>65000){B=vec4(s,i==65534?1.:0.,1e4,0.);E=vec3(0.,0.,1e3);}else{vec4 q=texelFetch(S,ivec2(i,0),0);B=vec4(s,0.,q.x,0.);E=q.yzw;}gl_Position=P(w);}`,`in vec2 w;flat in vec4 B;flat in vec3 E;uniform float hot,front;void main(){vec2 q=w*kz;float h=nz(q/150.).a*.75+nz(q/47.).a*.35,cl=nz(q/95.).b*.6+nz(q/30.).g*.3;vec3 blue=mix(vec3(.56,.755,.895),vec3(.70,.845,.94),B.x),c=blue;
if(B.y>.5)c=mix(vec3(.66,.775,.60),vec3(.72,.82,.65),B.x);else{vec3 red=mix(vec3(.80,.27,.25),vec3(.90,.42,.36),B.x);float k=ink(w.y-B.z+rag(w,1.6))*hot;c=mix(c,red,k);if(E.z<900.){float u=ink(distance(w,E.xy)-E.z+rag(w,4.)+nz(q/18.).r*2.5/kz);c=mix(c,mix(vec3(.52,.40,.67),vec3(.64,.52,.77),B.x),u);}}c*=1.+.085*cl+.05*h;O=vec4(c,1.);}`,['a','b']);
"""+d[j:]
i,j=cut(d,"const bv=flat(blocks)","let view=");d=d[:i]+"""const mz=Uint8Array.from(atob(MAP.mesh.z),c=>c.charCodeAt(0)),mr=await new Response(new Blob([mz]).stream().pipeThrough(new DecompressionStream('deflate'))).arrayBuffer(),[mP,mH,mT]=MAP.mesh.h;
const vBlk=vao(()=>{buf(new Uint16Array(mr,mP[0],mP[1]));gl.enableVertexAttribArray(0);gl.vertexAttribPointer(0,2,gl.UNSIGNED_SHORT,false,0,0);buf(new Uint16Array(mr,mH[0],mH[1]));gl.enableVertexAttribArray(1);gl.vertexAttribPointer(1,1,gl.UNSIGNED_SHORT,false,0,0);buf(new Uint32Array(mr,mT[0],mT[1]),gl.ELEMENT_ARRAY_BUFFER)});
const bd=new Float32Array(blocks.length*4),bTex=gl.createTexture();gl.activeTexture(gl.TEXTURE1);gl.bindTexture(gl.TEXTURE_2D,bTex);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA32F,blocks.length,1,0,gl.RGBA,gl.FLOAT,bd);for(const k of[gl.TEXTURE_MIN_FILTER,gl.TEXTURE_MAG_FILTER])gl.texParameteri(gl.TEXTURE_2D,k,gl.NEAREST);for(const k of[gl.TEXTURE_WRAP_S,gl.TEXTURE_WRAP_T])gl.texParameteri(gl.TEXTURE_2D,k,gl.CLAMP_TO_EDGE);gl.activeTexture(gl.TEXTURE0);
"""+d[j:]
# parts of the map that never move are inked once per zoom level
rd("function soak(first){","""const baked={};function bake(key,make){let b=baked[key];if(!b)b=baked[key]={B:gl.createBuffer(),k:0,n:0},b.v=vao(()=>{gl.bindBuffer(gl.ARRAY_BUFFER,b.B);for(let i=0;i<3;i++){gl.enableVertexAttribArray(i);gl.vertexAttribPointer(i,4,gl.FLOAT,false,48,i*16)}});if(!b.k||cssu/b.k>1.22||b.k/cssu>1.22){b.k=cssu;make();b.n=rn/12;gl.bindBuffer(gl.ARRAY_BUFFER,b.B);gl.bufferData(gl.ARRAY_BUFFER,rb.subarray(0,rn),gl.STATIC_DRAW);rn=0}gl.uniform1f(use(pRib).mode,0);gl.bindVertexArray(b.v);gl.drawArrays(gl.TRIANGLES,0,b.n)}
function soak(first){""")
rd("const{x,y}=tmp","const{x,y}=tmp")
rd("off=track(back)","off=track(l,back)")
rd("for(let q=a;;){const o=onTrack(l,q,off,q0);P.push([o.x,o.y]);","for(let q=a;;){const o=onTrack(l,q,off,q0);if(!inView(o.x,o.y,4)){if(P.length>1)ribbon(P,Z.line*(live?1:.62)*(l.thin||1),l.ink,live?1:.8);P=[];if(q>=b)break;q=Math.min(b,q+1.5);continue}P.push([o.x,o.y]);")
rd("Math.max(eh[f.e]*1.15,px(6))","Math.max(eh[f.e]*1.3,px(5.5))")
rd("clamp(Math.min(b.x1-b.x0,b.y1-b.y0)*.36,1.35,2.6)","px(5.4*Math.pow(clamp(cam.z,1,8),.6))")
i,j=cut(d,"function drawStations(){","\nfunction seat(");d=d[:i]+"""function drawStations(){for(const s of stations){if(!inView(s.x,s.y,3))continue;const G=[];for(const q of s.L){const o=G.find(o=>o.l.hex===q.l.hex);if(o)o.on=o.on||q.on;else G.push({l:q.l,on:q.on})}const n=cssu>7?Math.max(1,G.length):1,hot=pull&&pull.snap===s,r=Z.st*(hot?1.9:G.length>2?1.35:1),w=(n-1)*r*.95;s.w=w;for(let k=0;k<(n>1?2:1);k++)shape(s.x,s.y,1,0,w/2+r,r,n>1?1:0,r,INK.black);shape(s.x,s.y,1,0,w/2+r*.7,r*.7,n>1?1:0,r*.7,INK.light);
    if(G.length&&!G.some(q=>q.on)){shape(s.x,s.y,1,0,w/2+r*.7,r*.7,n>1?1:0,r*.7,INK.wreck);for(const g of[1,-1])shape(s.x,s.y,.707,.707*g,r*.62,r*.17,1,0,INK.light)}else if(!G.length)disc(s.x,s.y,r*.42,hot?pull.l.ink:INK.black);else if(n>1||cssu>7)G.forEach((q,i)=>{const x=s.x-w/2+i*r*.95,k=r*.42;if(q.on)disc(x,s.y,k,q.l.ink);else for(const g of[1,-1])shape(x,s.y,.707,.707*g,k*1.05,r*.09,1,0,INK.wreck)})}shapes()}"""+d[j:]
d=d.replace("(s.L.length-1)*Z.st*.47","(s.w||0)/2").replace("(o.L.length-1)*Z.st*.47","(o.w||0)/2").replace("(o.L.length-1)*Z.st*.95/2","(o.w||0)/2")
# the frame
rd("for(const g of MAP.land)if(!g.o){const n=g.p.length;g.o=g.p.map(p=>p).concat([g.p[0]])}","for(const g of MAP.land)if(!g.o)g.o=g.p.slice(0,g.n).concat([g.p[0]]);")
i,j=cut(d,"  for(const g of MAP.land){ribbon(g.o,px(17)","  use(pLand)");d=d[:i]+"""  bake('shore',()=>{for(const g of MAP.land){ribbon(g.o,px(13),INK.shore,.3);ribbon(g.o,px(7),INK.shore,.3)}for(let e=0;e<ne;e++)if(ety[e]===4||ety[e]===6){ribbon(eP[e],eh[e]*2,INK.lane,.22);dashed(eP[e],px(1.6),INK.lane,.8,px(5),px(4))}});
"""+d[j:]
rd("for(const g of MAP.land)ribbon(g.o,px(2.6),INK.shore,.75);ribbons();","bake('edge',()=>{for(const g of MAP.land)ribbon(g.o,px(1.8),INK.shore,.75)});")
i,j=cut(d,"  for(let i=0;i<blocks.length;i++){const b=blocks[i],[o,n]=bo[i]","  if(evac)for(const e of crossings)if(!wet[e]){const jam");d=d[:i]+"""  {let ch=false;blocks.forEach((b,i)=>{if(!b.held&&b.tr<900){b.tr+=.7;if(b.tr>9)b.tr=1e3}if(b.dl===b.line&&b.dt===b.tr)return;b.dl=b.line;b.dt=b.tr;ch=true;bd[i*4]=b.line-.2;bd[i*4+1]=b.tx;bd[i*4+2]=b.ty;bd[i*4+3]=b.tr});gl.activeTexture(gl.TEXTURE1);gl.bindTexture(gl.TEXTURE_2D,bTex);if(ch)gl.texSubImage2D(gl.TEXTURE_2D,0,0,0,blocks.length,1,gl.RGBA,gl.FLOAT,bd);gl.activeTexture(gl.TEXTURE0)}
  {const u=use(pBlock);gl.uniform1i(u.S,1);gl.uniform1f(u.hot,evac?1:0);gl.bindVertexArray(vBlk);gl.drawElements(gl.TRIANGLES,mT[1],gl.UNSIGNED_INT,0)}
  bake('streets',()=>{for(let e=0;e<ne;e++)if(ety[e]<3)ribbon(eP[e],eh[e]*(ety[e]===2?1.9:1.5),INK.deck)});
"""+d[j:]
rd("for(const e of crossings)if(ety[e]===3){ribbon(eP[e],eh[e]*2+px(3),INK.shore);ribbon(eP[e],eh[e]*2,INK.deck)}ribbons();","ribbons();bake('decks',()=>{for(let e=0;e<ne;e++)if(ety[e]===3||ety[e]===5){ribbon(eP[e],eh[e]*2+px(2.6),INK.shore);ribbon(eP[e],eh[e]*2,INK.deck)}});")
rd("for(const e of crossings)if(ety[e]===4)for(const n of[ea[e],eb[e]]){at(e,n===ea[e]?.6:eL[e]-.6,tmp);shape(tmp.x,tmp.y,tmp.ux,tmp.uy,px(3),eh[e]*1.25","for(let e=0;e<ne;e++)if(ety[e]===4||ety[e]===6)for(const n of[ea[e],eb[e]]){at(e,n===ea[e]?.4:eL[e]-.4,tmp);shape(tmp.x,tmp.y,tmp.ux,tmp.uy,px(2.4),eh[e]*1.25")
rd("for(const b of blocks)if(b.k&&b.k!=='park')sign(b);","for(const b of blocks)if(b.k)sign(b);")
rd("for(const c of cars)shape(","for(const c of cars)if(inView(c.x,c.y,1))shape(")
# ---------- camera
i,j=cut(d,"function setCam(){","function resize(){");d=d[:i]+"""function setCam(){scale=cv.height/VH0*cam.z;cssu=scale/dpr();const hw=cv.width/2/scale,hh=cv.height/2/scale;cam.x=hw>67?49:clamp(cam.x,-18+hw,Math.max(117-hw,-18+hw));if(cam.z<1.02&&hw>40)cam.x=CX;cam.y=clamp(cam.y,-11+hh,Math.max(-9+hh,BOT+56-hh))}
"""+d[j:]
rd("Math.round(innerHeight*.62)","Math.round(innerHeight*.61)")
rd("x=clamp(x,-14,114);y=clamp(y,40,190);if(onLand(x,y)>1)","x=clamp(x,-14,112);y=clamp(y,2,210);if(onLand(x,y)>1)");rd("if(a<-14||a>114||d>190)continue;","if(a<-14||d<2||d>210)continue;")
rd("if(b<1.7)v.via=R","if(b<1.1)v.via=R")
rd("`The ${w} will drop people on the ${v.B[0]<50?'west':'east'} shore.`","`The ${w} will drop people there, in New Jersey.`")
rd("if(l.x[i]<2||l.x[i]>98)continue;","")
rd(",1,6):g.z,",",1,8):g.z,");rd("-e.deltaY*.002),1,6)","-e.deltaY*.002),1,8)")
rd("const zoomed=()=>{$('whole').hidden=cam.z<1.05};$('whole').onclick=()=>{cam.z=1;setCam()","const zoomed=()=>{$('whole').hidden=cam.z<1.05&&Math.abs(cam.y-CY)<6};$('whole').onclick=()=>{cam.z=1;cam.x=CX;cam.y=CY;setCam()")
rd("evac-island-mode","evac-nyc-mode",2);rd("evac-island-help","evac-nyc-help",2)
rd("say(`${l.n} line hooked. Its trains stop here now.`,3)","say(`The ${lname(l)} line is hooked. Its trains stop here now.`,3)");rd("`${l.n} line let go of that station.`","`The ${lname(l)} line let go of that station.`")
rd("name='the '+en[e].toLowerCase()","name='the '+en[e]");rd("title=e=>isX(e)?'The '+en[e].toLowerCase():'This street'","title=e=>ety[e]>2?'The '+en[e]:'This street'")
rd("const n=sendGroup(active,kind,node,X,Y);","if(kind==='station'){if(evac)fields();else{spread(onD,onN,crossings.map(e=>[eb[e],0]),1);rails()}const s=stations.find(s=>s.node===node&&s.best<1e8);if(!s)return say('No train from that station gets people any closer to a way out. Try another one.',5)}const n=sendGroup(active,kind,node,X,Y);")
rd("function tap(x,y){let b=px(17),s=null;","function tap(x,y){let b=px(11),s=null;")
rd("s:isX(e)?1.6:eL[e]/2","s:isX(e)?1.2:eL[e]/2")
rd("nearEdge(x,y,px(15),isX)||nearEdge(x,y,px(18))","nearEdge(x,y,px(12),e=>ety[e]>2)||nearEdge(x,y,px(18))")
rd("if(n===0){}","",0)
rd("TAPR=24;","TAPR=22;");rd("const LBL=0,","const LBL=4.2,");rd("const PLACE='the island';","const PLACE='New York';")
# ---------- legend: one switch per colour
i,j=cut(d,"function legend(){","$('allLines').onclick");d=d[:i]+"""const teams=[...new Set(lines.map(l=>l.g))].map(g=>({g,L:lines.filter(l=>l.g===g)}));
function legend(){let any=false;for(const t of teams){const S=t.L.flatMap(l=>l.S),n=S.filter(q=>q.on).length;any=any||n>0;t.btn.setAttribute('aria-pressed',n>0);t.btn.lastChild.textContent=n===S.length&&n?'All stops':n?'Some':'No stops'}const a=$('allLines');a.setAttribute('aria-pressed',any);a.textContent=any?'Stop none':'Stop all';dirty=true}
for(const t of teams){const b=document.createElement('button'),jersey=/^(PATH|NJ)/.test(t.g);b.innerHTML=t.L.filter((l,i)=>t.L.findIndex(o=>o.n===l.n)===i).map(l=>`<b style="background:${l.hex}"${jersey?' class="wide"':''}>${l.n==='NJ Transit'?'NJT':l.n}</b>`).join('')+'<span></span>';b.setAttribute('aria-label',jersey?t.g:t.g+' lines');b.onclick=()=>{const S=t.L.flatMap(l=>l.S),on=!S.some(q=>q.on);for(const q of S)q.on=on;redo=true;legend();say(`${jersey?t.g:t.g+' lines'}: ${on?'all stops.':'no stops.'}`,2.5)};t.btn=b;$('legend').append(b)}
"""+d[j:]
rd("'The sea is coming from the north. Rub off the purple to let people go.':'The sea is coming from the north. Get them to either shore.'","'The water is coming up the harbor. Rub off the purple to let people go.':'The water is coming up the harbor. Get everyone to New Jersey.'")
rd("'The water is over the north shore.'","'The water is over south Brooklyn, and moving north.'")
rd("The island could not load","New York could not load")
rd("$('load').remove();","$('load').remove();zoomed();")
rd("for(let i=0;i<24*12;i++)step(1/24);","for(let i=0;i<24*4;i++)step(1/24);")
rd("get front(){return front},","get front(){return front},rails,fields,dp,get redrawn(){return baked},")
open('core.js','w').write(c);open('draw.js','w').write(d)
# ================= the page
h=open('/home/claude/elasticlines/island/index.html').read();h=h[:h.index('<script src="island-data.js">')]
def rh(a,b,n=1):
    global h;assert h.count(a)==n,('page',h.count(a),a[:90]);h=h.replace(a,b)
import re
rh('<title>Evacuate: the island</title>','<title>Evacuate New York</title>');h=re.sub(r'<meta name="description"[^\n]*\n','<meta name="description" content="Evacuate New York, a hand-inked map game of the real city. 8.58 million people, three ways to New Jersey, and the water coming up the harbor.">\n<!-- Map data: NYC Open Data street centerlines, NYC borough boundaries, MTA subway schedule data (via github.com/kjhealy), GSHHS coastline. Streets are thinned to main streets. Parts of the New Jersey shore, PATH, NJ Transit, piers and heliports are approximate. -->\n',h)
rh('A moving ink map of an island city','A moving ink map of New York City');rh('Drawing the island','Drawing New York');rh('<b>The sea is rising</b>Leave the island now.','<b>The sea is rising</b>Leave New York now.')
rh('Made it to shore','Made it out')
i=h.index('<div id="help"');j=h.index('<button id="go">',i)
h=h[:i]+'''<div id="help" hidden role="dialog" aria-label="How to play"><div><h2>Get them to New Jersey</h2><p>8.58 million people, ten minutes. Each dot is 2,500 people. The water comes up the harbor from the south, so Brooklyn goes first and Inwood last.</p><p><b>Ways out.</b> The Holland Tunnel, the Lincoln Tunnel and the George Washington Bridge. Ferries and helicopters. PATH and NJ Transit trains. Subways that run off the top of the map into the Bronx also get people out. Other trains carry people closer to a way out.</p><p><b>Holdouts.</b> Churches, hospitals and schools won\'t leave with everyone else. The ring on each one runs down to when they go, not long before the water reaches them, so keep a way out open. Zoom in to see the time. Hospital patients walk slowly.</p><p><b>Shelter in place.</b> Everyone stays home and the blocks turn purple. Rub the purple off with your finger to let people go, in any pattern you like. Turn it off to free everyone. When the water gets close, some leave without you.</p><p><b>Panic.</b> The bar under the clock. Too many people out at once and they shove, so trains and boats leave half empty. Keep some sheltered, or circle crowds, and it drops.</p><p><b>Circle a crowd.</b> Draw a circle around people and they take a color. Then tap anywhere to send them to that exact spot. They get on any boat, helicopter or train that stops beside them. You can circle several crowds.</p><p><b>Elastic lines.</b> Choose this before you evacuate. Pull a line onto another station and it hooks there like a pin. Pull it off a station to let go. A longer line means a longer trip.</p><p><b>Bridges and tunnels.</b> Cars and people together crawl. Give each one to people or to cars. You can also close the bridges to Brooklyn and Queens.</p><p><b>Ferries and helicopters.</b> Each route has two ends. Drag the round end to where people get on in the city. Drag the other end to where they get off in New Jersey.</p><p><b>Stations.</b> Tap one to close it or open it. Pinch to zoom, drag to move the map.</p>'''+h[j:]
rh('</style>','''#ui #legend{grid-template-columns:auto auto;gap:3px 4px}#ui #legend #allLines{grid-column:1/3;justify-self:start}
#ui #legend button{min-width:0;min-height:29px;gap:3px;padding:2px 7px 3px 5px;font-size:13px}#ui #legend b{display:grid;place-items:center;width:17px;height:17px;border-radius:9px;color:#fff;font:bold 11px/1 Helvetica,Arial,sans-serif}#ui #legend b.wide{width:auto;padding:0 5px;border-radius:4px}#ui #legend button[aria-pressed="false"] b{opacity:.45}#ui #legend span{margin-left:3px}
#ui #top{flex-direction:row;flex-wrap:wrap;justify-content:flex-end;align-content:flex-start}#ui #top button{min-height:34px;padding:4px 9px;font-size:13.5px}
#ui #time{font-size:21px}#ui #time small{font-size:12px;line-height:13px;margin-left:5px}
</style>''')
open('/home/claude/nyc2/out/index.html','w').write(h+'<script src="nyc-data.js"></script>\n<script>\n'+c+d+'\n</script>\n</body>\n</html>\n')
print('built')

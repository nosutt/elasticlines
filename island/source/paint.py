# the look and the boarding, from the reference video: see-through marker on paper, watercolour washes, smudged dots,
# eight seats to a car, people filing on and off one behind the other. Runs last, on both games.
import re
BOARD=r'''
/* ---------- getting on and off, one behind the other ---------- */
const SEATS=8,NSEAT=CARS*SEATS,FILL=[];for(const c of[1,2,0,3])for(let k=0;k<SEATS;k++)FILL.push(c*SEATS+k);
/* two rows of four in each car */
function carSeat(t,k,p,o){const c=t.cars[k/SEATS|0],r=k%SEATS,h=boil*5.3+p.k0*99,A=((1.5-(r>>1))*.215+.035*(p.k0-.5)+.008*Math.sin(h))*Z.tL,B=((r&1?-.21:.21)+.05*(p.r-1)+.012*Math.cos(h*1.7))*Z.tW;o.x=c.x+c.ux*A-c.uy*B;o.y=c.y+c.uy*A+c.ux*B;return o}
/* follow the marked way at a steady walk. True while still walking */
function walkOn(p,dt,X,Y){const b=p.bw;if((b.w-=dt)>0)return true;b.t=(b.t||0)+dt;let go=K.run*3*(.9+.2*p.k0)*(1+Math.max(0,b.t-2.5))*dt;for(;;){const q=b.P[b.i],x=q?q[0]:X,y=q?q[1]:Y,dx=x-p.x,dy=y-p.y,m=hyp(dx,dy);if(m>go){p.x+=dx/m*go;p.y+=dy/m*go;return true}p.x=x;p.y=y;go-=m;if(!q){p.bw=null;return false}b.i++}}
/* outside a car, level with a seat, on the side the person stands */
function doorway(t,k,sx,sy,p,G){const c=t.cars[k/SEATS|0],g=G||((sx-c.x)*-c.uy+(sy-c.y)*c.ux<0?-1:1),A=(1.5-((k%SEATS)>>1))*.215*Z.tL,B=g*(Z.tW*.5+Z.dot*1.5);return[c.x+c.ux*A-c.uy*B,c.y+c.uy*A+c.ux*B]}
function stepIn(t,p,st,n){const c=t.cars[1],g=(p.x-c.x)*-c.uy+(p.y-c.y)*c.ux<0?-1:1,B=g*(Z.tW*.5+Z.dot*1.5),W=[st.x-c.uy*B,st.y+c.ux*B],D=doorway(t,p.k,W[0],W[1],p,g),far=hyp(p.x-W[0],p.y-W[1])>1.2&&hyp(p.x-D[0],p.y-D[1])>hyp(p.x-W[0],p.y-W[1]);p.bw={P:far?[W,D]:[D],i:0,w:n*.085}}
function stepOff(t,k,r,st,n){const D=doorway(t,k,NX[st.node],NY[st.node],r);r.st='off';r.t=null;r.at=null;r.n=st.node;r.bw={P:[D],i:0,w:n*.1,end:[NX[st.node],NY[st.node]]}}
const boardingAt=t=>t.riders.some(r=>r&&r.bw);
/* seats on a ferry or a helicopter */
function deck(v,k,o){const L=Z[v.kind]*v.big/2,f=v.kind==='boat'?(1.28-(k>>1))*L*.36-L*.12:(.92-k)*L*.42,b=v.kind==='boat'?(k&1?.19:-.19)*L:0;o.x=v.x+v.ux*f-v.uy*b;o.y=v.y+v.uy*f+v.ux*b;return o}
const sq={};function seatCraft(v,dt){for(let k=0;k<v.riders.length;k++){const p=v.riders[k];deck(v,k,sq);if(p.bw){if(walkOn(p,dt,sq.x,sq.y)&&v.st==='load')v.w=Math.max(v.w,.45)}else{p.x=sq.x;p.y=sq.y}}}
/* the line for a train or a boat: two by two, back along the road, first come first */
let qn=0;function spot(p,i){const A=adj[p.n].filter(e=>!isX(e)),gap=Math.max(Z.dot*2.35,.55);if(!A.length){p.tx=NX[p.n];p.ty=NY[p.n];return}const R=5,W=2,e=A[(i/(R*W)|0)%A.length],row=(i/W|0)%R+R*(i/(R*W*A.length)|0),s=Math.min(eL[e]*.94,1+row*gap),o=at(e,ea[e]===p.n?s:eL[e]-s,tmp),w=(i%W?1:-1)*Math.min(eh[e]*.6,Math.max(Z.dot*1.15,eh[e]*.28))+(p.k0-.5)*Z.dot*.5;p.tx=o.x-o.uy*w;p.ty=o.y+o.ux*w}
function queueSpot(p){p.qi=qn++;spot(p,Math.max(0,p.at.q-1))}
function lineUp(){const M=new Map();for(const p of people)if(p.st==='wait'&&p.at){const L=M.get(p.at);L?L.push(p):M.set(p.at,[p])}for(const L of M.values()){L.sort((a,b)=>a.qi-b.qi);L.forEach((p,i)=>spot(p,i))}}
'''
WASH=r'''
const vec3 PAPER=vec3(.945,.897,.800);
/* watercolour: pigment pools and dries in layers, each with a darker rim */
vec3 wash(vec3 c,vec2 w,float grain){vec2 r=mat2(.8,.6,-.6,.8)*w;float n=nz(w/71.).b*.62+nz(r/29.+.37).b*.38+nz(w/19.).g*.10,a=.80;
for(int i=0;i<3;i++){float t=-.26+.27*float(i),d=n-t+.03*nz(w/9.+float(i)*.31).r;a+=.17*smoothstep(0.,.035,d)+.13*exp(-abs(d)*46.)*step(-.02,d);}
a+=.16*nz(r/47.+.6).b+.13*grain;return PAPER*pow(clamp(c/PAPER,.02,1.),vec3(max(a,.35)))*(1.+.055*grain);}
'''
def paint(f,ny):
    s=open(f).read();assert 'one behind the other' not in s
    def R(a,b,n=1):
        nonlocal s;assert s.count(a)==n,(f,s.count(a),a[:110]);s=s.replace(a,b)
    def L(start,new):   # replace a whole line by its start
        nonlocal s;i=s.index('\n'+start)+1;assert s.count('\n'+start)==1,start;j=s.index('\n',i);s=s[:i]+new+s[j:]
    # ---- sizes: cars long enough for eight, dots a little smaller
    # going in close really goes in close: cars, dots and lines grow with the map
    R("const g=Math.sqrt(clamp(cam.z,1,6));" if not ny else "const g=Math.pow(clamp(cam.z,1,8),.62);","const g=Math.pow(clamp(cam.z,1,9),%s),u=Math.pow(clamp(cam.z,1,9),.6);"%('.78' if not ny else '.70'))
    R("Z.st=px(4.5*g)" if not ny else "Z.st=px(2.7*g)","Z.st=px(%s*u)"%('4.5' if not ny else '3.1'))
    s=re.sub(r"clamp\(g\.z\*hyp\((.*?)\)/g\.d,1,[68]\)",r"clamp(g.z*hyp(\1)/g.d,1,9)",s);s=re.sub(r"clamp\(cam\.z\*Math\.exp\(-e\.deltaY\*\.002\),1,[68]\)","clamp(cam.z*Math.exp(-e.deltaY*.002),1,9)",s);assert s.count(",1,9)")>=4,s.count(",1,9)")
    R("Z.tL=px(10.5*g);Z.tW=px(6.2*g)" if not ny else "Z.tL=px(7*g);Z.tW=px(4.3*g)","Z.tL=px(%s*g);Z.tW=px(%s*g)"%(('13.6','7.6') if not ny else ('7.6','4.3')))
    R("Z.dot=px(2.75*g)" if not ny else "Z.dot=px(2.05*g)","Z.dot=px(%s*u)"%('2.15' if not ny else '1.5'))
    R("Z.line=px(2.2*g);Z.gauge=px(6*g)" if not ny else "Z.line=px(1.55*g);Z.gauge=px(3.9*g)","Z.line=px(%s*g);Z.gauge=px(%s*g)"%(('2.9','7.2') if not ny else ('1.6','3.9')))
    R("Z.boat=px(19*g)" if not ny else "Z.boat=px(17*g)","Z.boat=px(%s*g)"%('22' if not ny else '19'))
    R("b.line-.%s"%('3' if not ny else '2'),"b.line+(b.n>0?-.3:2)")
    s,n=re.subn(r'shove:\.\d+','shove:.96' if not ny else 'shove:.9',s);assert n==1;R('layover:7','layover:%d'%(40 if not ny else 30))
    if not ny:R('people:920,each:250','people:1040,each:221')
    R("cap:8,shove","cap:32,shove")
    # ---- boarding
    L("function queueSpot","/* queueSpot: see getting on and off */")
    R("function moveTrain(t,dt){",BOARD.strip()+"\nfunction moveTrain(t,dt){")
    R("  if(t.dwell>0){t.dwell-=dt;","  if(t.dwell>0){t.dwell-=dt;if(t.dwell<.3&&boardingAt(t))t.dwell=.3;")
    R("t.dwell=evac?1.5:1.2;const st=stop.st;","t.dwell=evac?1:1.2;const st=stop.st;let off=0;")
    R("{t.riders[i]=null;r.x=st.x;r.y=st.y;r.at=null;goInside(r,st.node,rand(.2,2))}","{t.riders[i]=null;stepOff(t,i,r,st,off++)}")
    R("let k=0;while(t.riders[k])k++;getOn(a);t.riders[k]=a;a.st='ride';a.t=t;a.k=k;","const k=FILL.find(k=>!t.riders[k]);getOn(a);t.riders[k]=a;a.st='ride';a.t=t;a.k=k;stepIn(t,a,st,n+off*1.2);")
    R("n++}t.dwell+=n*.09}","n++}}")
    R("r.k=7-r.k;N[r.k]=r","r.k=NSEAT-1-r.k;N[r.k]=r")
    i=s.index("    if(p.st==='ride'){const c=p.t.cars");j=s.index('\n',i)
    s=s[:i]+"    if(p.st==='ride'){carSeat(p.t,p.k,p,sq);if(p.bw)walkOn(p,dt,sq.x,sq.y);else{p.x=sq.x;p.y=sq.y}p.fresh=1;continue}\n    if(p.st==='off'){if(!p.bw||!walkOn(p,dt,p.bw.end[0],p.bw.end[1]))goInside(p,p.n,rand(.2,2));continue}"+s[j:]
    R("if(p.st==='out'){roam(","if(p.st==='out'){if(p.lw>0){p.lw-=dt;continue}roam(")
    R("if(rnd()<dt*.12)queueSpot(p);const k=Math.min(1,dt*(evac?2.6:1.6));p.x+=(p.tx-p.x)*k;p.y+=(p.ty-p.y)*k;","{const dx=p.tx-p.x,dy=p.ty-p.y,m=hyp(dx,dy),k=m>.01?Math.min(1,dt*(evac?K.run*1.15:K.walk*1.5)*p.sp/m):0;p.x+=dx*k;p.y+=dy*k}")
    R("if((T*2|0)!==((T-dt)*2|0)){","if((T*2|0)!==((T-dt)*2|0)){lineUp();")
    R("for(const v of craft.slice())moveCraft(v,dt)}","for(const v of craft.slice()){moveCraft(v,dt);seatCraft(v,dt)}}")
    R("p.bx=p.x;p.by=p.y;p.bt=T;getOn(p);p.st='fly';v.riders.push(p);v.w=Math.max(v.w,.7)}","getOn(p);p.st='fly';{const N=[NX[v.pick.node],NY[v.pick.node]],a=hyp(p.x-v.x,p.y-v.y);p.bw={P:hyp(p.x-N[0],p.y-N[1])<a?[N,[v.A[0],v.A[1]]]:[[v.A[0],v.A[1]]],i:0,w:bn++*.15}}v.riders.push(p);v.w=Math.max(v.w,.7)}")
    R("let open=evac?Math.round(v.cap*","let bn=0,open=evac?Math.round(v.cap*")
    R("{for(const p of v.riders){if(evac){p.x=v.x;p.y=v.y;freed(p,v.kind)}else goInside(p,homes[rnd()*homes.length|0].node,rand(3,9))}v.riders=[]}","{let n=0;for(const p of v.riders){if(evac){freed(p,v.kind);p.lw=.3+.16*n++}else{const q=P[P.length-6]||P[0],m=hyp(v.x-q[0],v.y-q[1])||1;p.st='off';p.n=homes[rnd()*homes.length|0].node;p.bw={P:[],i:0,w:.2+.16*n++,end:[v.x+(v.x-q[0])/m*3,v.y+(v.y-q[1])/m*3]}}}v.off=n}")
    R("v.st='load';v.w=v.to==='a'?2.4:1.1}}","v.st='load';v.w=v.to==='a'?2.4:Math.max(1.1,.7+.16*(v.off||0));if(v.to==='b')v.riders=[];v.off=0}}")
    R("function getOff(p){","function getOff(p){p.bw=null;")
    R("function freed(p,how){","function freed(p,how){p.bw=null;");R("function lose(p){","function lose(p){p.bw=null;")
    R("for(const p of v.riders){p.e=undefined;","for(const p of v.riders){p.bw=null;p.e=undefined;")
    # ---- before it all starts the trains are in use: people are already aboard, and more of the walkers are off to catch one
    R("function fillCity(){","function fillCity(){for(const t of trains){placeTrain(t);const n=Math.round(rand(%s));for(let i=0;i<n;i++){const p=newP(0,0),c=[0,1,2,3][(i+trains.indexOf(t))%%4];let k=c*SEATS;while(t.riders[k])k++;p.st='ride';p.t=t;p.k=k;p.n=0;p.hops=1+(rnd()*6|0);t.riders[k]=p;people.push(p)}}"%('8,13' if not ny else '3,7'))
    R("if(r<.22){let b=1e9,s=null;","if(r<.55){let b=1e9,s=null;");R("else if(r<.29){const v=craft","else if(r<.66){const v=craft")
    s,n=re.subn(r"a\.hops=1\+\(rnd\(\)\*\d\|0\)","a.hops=2+(rnd()*6|0)",s);assert n==1
    # ---- drawing: every person is the same smudged dot, on the street or in a seat
    L("function drawPeople","""function dot(p,r){const a=p.k0*TAU,c=Math.cos(a),q=Math.sin(a),v=.9+.24*((p.k0*7.13)%1);if(p.sick){disc(p.x,p.y,r*1.3,p.grp?p.grp.ink:INK.black);disc(p.x,p.y,r*.92,SICK)}else if(p.grp){disc(p.x,p.y,r*1.3,INK.black);disc(p.x,p.y,r*.95,p.grp.ink)}else if(p.slow){disc(p.x,p.y,r*1.25,INK.black);disc(p.x,p.y,r*.82,INK.light)}else shape(p.x,p.y,c,q,r*1.06*v,r*.96/v,-1,p.k0,INK.dot,.97)}
const seatR=()=>Math.min(Z.dot,Z.tW*.165),DOTS=new Set(['in','fly','ride','gone','swim','off']);
function drawPeople(){for(const p of people)if(!DOTS.has(p.st)&&!(p.st==='out'&&p.lw>0)&&inView(p.x,p.y,1))dot(p,Z.dot*p.r*(p.kid?.78:1));shapes()}
function drawRiders(){const S=seatR();for(const p of people)if((p.st==='ride'||p.st==='off')&&inView(p.x,p.y,1))dot(p,p.bw?Math.max(S,Math.min(Z.dot,S*1.25))*p.r:S*(.94+.12*p.r));shapes()}""")
    R("const INK={","const INK={dot:hex('#1B1412'),")
    i=s.index("  for(const t of trains)t.cars.forEach((c,k)=>");j=s.index("shapes();\n",s.index("\n  for(const p of people)if(p.st==='ride'){disc",i))+len("shapes();")
    s=s[:i]+"""  /* cars are the same ink, laid on thicker. Whatever is underneath still shows a little */
  const each=(m,g)=>{for(const t of trains)t.cars.forEach((c,k)=>{if(!inView(c.x,c.y,4))return;const a=.05*Math.sin(boil*2.1+k*2.6+t.u);shape(c.x,c.y,c.ux-c.uy*a,c.uy+c.ux*a,Z.tL/2,Z.tW/2,1,Z.tW*.2,m?t.lost?INK.wreck:t.dark||(t.dark=tint(t.l.ink.map(k=>k*.9))):INK.light,m?1:.55)});shapes(m)};each(0);each(1);
  for(const t of trains)for(const[k,g]of[[0,1],[CARS-1,-1]]){const c=t.cars[k],d=g*Z.tL*.415;shape(c.x+c.ux*d,c.y+c.uy*d,c.ux,c.uy,Z.tL*.026,Z.tW*.27,1,0,INK.light,.9)}shapes();drawRiders();"""+s[j:]
    R("v.st==='sink'?clamp(v.w/2,0,1):1,true);shapes()}","v.st==='sink'?clamp(v.w/2,0,1):1);shapes();const S=Math.min(Z.dot*1.05,Z[v.kind]*.068)*v.big;for(const p of v.riders)dot(p,p.bw?Math.max(S,Z.dot*.9):S)}for(const p of people)if(p.st==='out'&&p.lw>0)dot(p,Z.dot*.95);shapes()")
    # ---- ink that multiplies: two strokes crossing go dark, as on paper
    R("const OVER=()=>","const tint=c=>c.map((v,i)=>Math.min(1,v/[.945,.897,.80][i]*.97+.03));\nfunction mark(m=1){if(!rn)return;const u=use(pRib);gl.uniform1f(u.mode,m);gl.blendFunc(gl.DST_COLOR,gl.ZERO);gl.bindBuffer(gl.ARRAY_BUFFER,rB);gl.bufferData(gl.ARRAY_BUFFER,rb.subarray(0,rn),gl.STREAM_DRAW);gl.bindVertexArray(vR);gl.drawArrays(gl.TRIANGLES,0,rn/12);rn=0;gl.uniform1f(u.mode,0);OVER()}\nconst OVER=()=>")
    R("  gl.enable(gl.STENCIL_TEST);gl.clearStencil(0);gl.clear(gl.STENCIL_BUFFER_BIT);lines.forEach((l,i)=>{drawLine(l);soak(!i)});gl.disable(gl.STENCIL_TEST);","  for(const l of lines){l.mk=l.mk||tint(l.ink);drawLine(l)}mark();")
    s,n=re.subn(r"\(l\.thin\|\|1\),l\.ink,live\?1:\.8\)",r"(l.thin||1),l.mk,live?1:.7)",s);assert n>=1
    i=s.index("float k=clamp(ink(d)*C.a*(1.+.07*nz(w*kz/60.).b)");j=s.index("`,['a','b','c']);",i)
    s=s[:i]+"""float k=clamp(ink(d)*C.a*(C.a>.95?1.:1.+.07*nz(w*kz/60.).b),0.,1.);vec3 c=C.rgb*(1.+.035*nz(w*kz/75.).b+.05*nz(w*kz/47.).a);if(mode>2.5){float x=A.x*sign(C.a),y=-ink(-x-px*.5);k=abs(C.a)*(1.+y)*exp(-max(x,0.)/(A.z*.36))*(.75+.6*nz(w/11.).b+.3*nz(w*kz/40.).r)*step(0.,A.y)*step(A.y,A.w);O=vec4(mix(vec3(1.),C.rgb,clamp(k,0.,1.)),1.);return;}
if(mode>1.5){if(k<.5)discard;}
if(mode>.5&&mode<1.5){float r=abs(A.x)/A.z,t=.90+.17*smoothstep(.45,.95,r)+.13*nz(vec2(A.y*kz/170.,A.x*kz/13.)+C.r).r+.12*nz(w*kz/52.).b+.05*nz(w*kz/47.).a;t+=.16*(1.-smoothstep(0.,A.z*1.1,min(A.y,A.w-A.y)));c=pow(max(C.rgb,.02),vec3(max(t,.4)));O=vec4(mix(vec3(1.),c,k),1.);return;}O=vec4(c,k);}"""+s[j:]
    # ---- shapes: smudged dots, and boxes that can multiply
    L("function shapes()","function shapes(mul=0){if(!sn)return;const u=use(pShape);gl.uniform1f(u.mul,mul);if(mul)gl.blendFunc(gl.DST_COLOR,gl.ZERO);gl.bindBuffer(gl.ARRAY_BUFFER,sB);gl.bufferData(gl.ARRAY_BUFFER,sb.subarray(0,sn),gl.STREAM_DRAW);gl.bindVertexArray(vS);gl.drawArraysInstanced(gl.TRIANGLE_STRIP,0,4,sn/12);sn=0;if(mul)OVER()}")
    R("p=(k*2.-1.)*(h.xy*1.12+px*2.)","p=(k*2.-1.)*(h.xy*(h.z<-.5?1.75:1.12)+px*2.)")
    R("in vec2 w,p;flat in vec4 H,C;","in vec2 w,p;flat in vec4 H,C;uniform float mul;")
    R("void main(){vec2 h=H.xy;float d;if(H.z<.5)","void main(){vec2 h=H.xy;float d;if(H.z<-.5){float m=min(h.x,h.y);vec2 q=w*kz,e=vec2(H.w,H.w*1.7+.3);d=m*(1.-length(p/h))+m*(.30*nz(e*7.3+p/m*.021+floor(boil*.25)*.0013).g+.13*nz(e*3.1+p/m*.06+boil*.0017).r-.03);float s=ink(d),b=smoothstep(-m*.55,m*.1,d+m*.4*nz(e*5.+p/m*.016).g);float a=s*(.93-.16*smoothstep(-.1,.7,nz(q/23.+.4).a+.5*nz(q/31.).b))+(1.-s)*b*.17;O=vec4(C.rgb+.03*(1.-s),a*C.a);return;}if(H.z<.5)")
    R("O=vec4(C.rgb,ink(d)*C.a);}","float k=ink(d)*C.a;if(mul>.5){vec2 q=w*kz;float t=.94+.13*nz(vec2(p.x*kz/150.,p.y*kz/15.)+C.g).r+.15*nz(q/57.).b+.06*nz(q/47.).a+.16*(1.-smoothstep(0.,min(h.x,h.y)*.28,d));O=vec4(mix(vec3(1.),pow(max(C.rgb,.02),vec3(t)),k),1.);return;}vec2 q=w*kz;float m=min(h.x,h.y)*kz;O=vec4(clamp(C.rgb*(1.+smoothstep(3.,9.,m)*step(C.r+C.g+C.b,2.3)*(.20*nz(vec2(p.x*kz/150.,p.y*kz/19.)+C.g).r+.26*nz(q/61.).b+.05*nz(q/47.).a-.16*(1.-smoothstep(0.,m*.25,d*kz)))),0.,1.),k);}")
    # ---- washes
    R("float ink(float d){return smoothstep(-px*.8,px*.8,d);}","float ink(float d){return smoothstep(-px*.8,px*.8,d);}"+WASH)
    s,n=re.subn(r"vec3 c=vec3\(\.655,\.775,\.735\);","vec3 c=vec3(.690,.800,.735);",s);assert n==1
    a="c*=(1.+.07*h)*(1.+.11*nz(w/88.).b+.09*nz(t/37.+.3).b+.05*nz(q/70.).g);";R(a,"c=wash(c,w,h);")
    R("float cl=nz" if False else "vec3 blue=mix(vec3(.56,.755,.895),vec3(.70,.845,.94),B.x)","vec3 blue=mix(vec3(.55,.735,.895),vec3(.68,.825,.93),B.x)")
    R("c*=1.+.085*cl+.05*h;O=vec4(c,1.);","c=wash(c,w*1.7+B.x*37.,h);O=vec4(c,1.);")
    R("vec4(vec3(.915,.862,.762)*(1.+.085*h+.025*nz(q/420.).b),1.)","vec4(PAPER*(.975+.095*h+.03*nz(q/420.).b),1.)")
    if not ny:
        R("ribbon(b.o,px(1),INK.wall,.55)}","if(b.or===undefined){let a=0;for(let i=0,o=b.o;i<o.length-1;i++)a+=o[i][0]*o[i+1][1]-o[i+1][0]*o[i][1];b.or=a>0?1:-1}if(inView(b.c[0],b.c[1],9))ribbon(b.o,px(5),INK.pool,.55*b.or)}mark(3);")
        R("const INK={","const INK={pool:[.50,.64,.80],")
        R("for(const g of MAP.land){ribbon(g.o,px(17),INK.shore,.3);ribbon(g.o,px(9),INK.shore,.3)}","for(const g of MAP.land){ribbon(g.o,px(20),[.80,.89,.875],.75);ribbon(g.o,px(8),[.70,.83,.81],.8)}mark();")
    # ---- moving about: slide the map as far as you like, at any zoom
    if ny:
        L("function setCam","function setCam(){scale=cv.height/VH0*cam.z;cssu=scale/dpr();const hh=cv.height/2/scale;cam.x=clamp(cam.x,8,92);cam.y=clamp(cam.y,Math.min(CY,-40+hh),Math.max(CY,BOT+62-hh))}")
        R("$('whole').hidden=cam.z<1.05&&Math.abs(cam.y-CY)<6}","$('whole').hidden=cam.z<1.05&&Math.abs(cam.y-CY)<6&&Math.abs(cam.x-CX)<6}")
    else:
        i=s.index("if(cam.z<1.02){cam.x=W/2;cam.y=CY0}else{");j=s.index("\n",i)
        s=s[:i]+"cam.x=clamp(cam.x,0,104);cam.y=clamp(cam.y,Math.min(CY0,hh-40),Math.max(CY0,H-hh+45))}"+s[j:]
        R("$('whole').hidden=cam.z<1.05};$('whole').onclick=()=>{cam.z=1;","$('whole').hidden=cam.z<1.05&&hyp(cam.x-W/2,cam.y-CY0)<6};$('whole').onclick=()=>{cam.z=1;cam.x=W/2;cam.y=CY0;")
    # ---- no elastic lines
    s,n=re.subn(r'<div id="mode".*?</div>\n?','',s,count=1);assert n==1
    s=s.replace("$('mode').hidden=true;","");assert "$('mode')" not in s
    s,n=re.subn(r"\{let m=null;try\{m=localStorage\.getItem\('evac-[a-z]+-mode'\)\}catch\(e\)\{\}setMode\(m==='elastic',true\)\}","legend();{/* open close up, on the busiest stop near the middle */const c=stations.filter(o=>o.L.length).sort((a,b)=>hyp(a.x-HX,a.y-HY)-hyp(b.x-HX,b.y-HY)).slice(0,6).sort((a,b)=>b.L.length-a.L.length)[0];if(c){cam.z=ZS;cam.x=c.x;cam.y=c.y;setCam();zoomed()}}".replace('HX',"((XL+XH)/2)").replace('HY',"((LO+HI)/2)").replace('ZS','3.4' if not ny else '5'),s);assert n==1
    s,n=re.subn(r"<p><b>Elastic lines\.</b>.*?</p>","",s);print('help lines removed',n)
    # ---- the far shores and the rails run on past the map
    R("const lv=flat(MAP.land)","const FAR=(()=>{const X=MAP.land.flatMap(g=>g.p.map(p=>p[0])),Y=MAP.land.flatMap(g=>g.p.map(p=>p[1])),lo=(A)=>A.reduce((a,b)=>Math.min(a,b)),hi=(A)=>A.reduce((a,b)=>Math.max(a,b)),x0=lo(X)+%s,x1=hi(X)-%s,y0=%s,y1=hi(Y)-%s,D=500;return MAP.land.map(g=>{const own=hi(g.p.map(p=>p[1])),y2=own>200?Math.min(y1,own-%s):y1,edge=new Set();if(%s&&own>200){/* the bottom edge, from the channel round to the border */const P=g.p,n=P.length,east=hi(P.map(p=>p[0]))>150,A=P.map((p,i)=>i);let a=A.filter(i=>P[i][1]>own-9).reduce((a,b)=>(P[b][0]<P[a][0])===east?b:a),b=A.filter(i=>east?P[i][0]>x1:P[i][0]<x0).reduce((a,b)=>P[b][1]>P[a][1]?b:a);const walk=d=>{const L=[];for(let i=a;;i=(i+d+n)%%n){L.push(i);if(i===b)return L}},low=L=>lo(L.map(i=>P[i][1])),f=walk(1),r=walk(-1);for(const i of low(f)>low(r)?f:r)edge.add(i)}return{...g,o:0,p:g.p.map(([x,y],i)=>[x<x0?x-D:x>x1?x+D:x,y<y0?y-D:y>y2||edge.has(i)?y+D:y])}})})();\nconst lv=flat(FAR)"%(('9','9','-1e9','9','9','1') if not ny else ('1.2','1.8','lo(Y)+.9','1.6','1.6','0')))
    i=s.index("\nfunction draw(){");s=s[:i]+s[i:].replace("MAP.land","FAR")
    if ny:R("vec4(PAPER*(.975+.095*h+.03*nz(q/420.).b),1.)","vec4(PAPER*(.975+.095*h+.03*nz(q/420.).b),1.);{/* past the edge the streets are only roughed in, and fade out */float d=max(max(w.x-118.4,w.y-228.6),(-10.7-w.y)*step(44.,w.x));if(d>0.&&w.x>14.){vec2 r=mat2(.86,.51,-.51,.86)*w+vec2(0.,.12*nz(w/60.).b);r.x+=1.7*floor(r.y/7.);vec2 b=abs(fract(r/vec2(3.1,1.25))-.5)*vec2(3.1,1.25)-vec2(1.38,.51);float k=ink(-max(b.x,b.y)+rag(w,1.))*exp(-d/60.)*(.95+.3*nz(w/50.).b);O.rgb=mix(O.rgb,wash(vec3(.62,.78,.91),w*1.7,h),clamp(k,0.,1.));}}")
    R("o.nx=l.nx[i];o.ny=l.ny[i];return o};","o.nx=l.nx[i];o.ny=l.ny[i];return o};\nconst AFAR=260;/* beyond either end a line carries straight on */\nconst beyond=(l,s,o)=>{const e=s<0?0:l.m-1,k=s<0?Math.min(6,l.m-1):Math.max(0,l.m-7),dx=l.x[e]-l.x[k],dy=l.y[e]-l.y[k],m=hyp(dx,dy)||1,r=s<0?-s:s-l.len;o.x=l.x[s<0?0:l.m]+dx/m*r;o.y=l.y[s<0?0:l.m]+dy/m*r;o.nx=l.nx[e];o.ny=l.ny[e];return o};const offMap=(l,k)=>{const x=l.x[k],y=l.y[k];return %s};"%("x<0||x>100" if not ny else "x<-15||x>115||y>224||y<-7"))
    R("function onTrack(l,s,off,o){lp(l,s,o);","/* a train that leaves the map rides on out of sight, then comes back on the other track */\nconst tseen=t=>{const p=tpos(t);if(!t.away)return p;const e=t.away-t.dwell,h=t.away/2,r=8*(e<h?e:t.dwell),far=t.u>0;return{s:far?t.l.len+r:-r,d:(e<h)===far?1:-1,out:e<h}};\nfunction onTrack(l,s,off,o){(s<0||s>l.len?beyond:lp)(l,s,o);")
    R("function placeTrain(t){const l=t.l,p=tpos(t)","function placeTrain(t){const l=t.l,p=tseen(t)")
    R("for(const t of l.trains){const p=tpos(t);if((p.d<0)!==!!back)continue;","for(const t of l.trains){const p=tseen(t);if((p.d<0)!==!!back)continue;")
    R("if(p.d<0)!==!!back" if False else "cuts.sort((a,b)=>a[0]-b[0]);let s=0;","cuts.sort((a,b)=>a[0]-b[0]);if(l.v0===undefined){l.v0=offMap(l,0)?-AFAR:0;l.v1=l.len+(offMap(l,l.m)?AFAR:0)}let s=l.v0;const E=l.v1;")
    R("run(s,Math.min(a,l.len));s=Math.max(s,b);if(s>=l.len)break}if(s<l.len)run(s,l.len)}}","run(s,Math.min(a,E));s=Math.max(s,b);if(s>=E)break}if(s<E)run(s,E)}}")
    R("if(q>=b)break;let st=st0;","if(q>=b)break;let st=q<-14||q>l.len?%s:st0;"%(12 if not ny else 2.5))
    R("if(t.dwell>0){t.dwell-=dt;","if(t.dwell>0){t.dwell-=dt;if(t.away&&t.dwell<=0){t.away=0;t.ghost=0;t.v=7;return}")
    R("if(evac&&t.cars[1]&&deadly(","if(evac&&!t.away&&t.cars[1]&&deadly(")
    R("t.dwell=out?K.layover:%s;"%('1.5' if not ny else '2'),"t.dwell=out?K.layover:%s;if(out){t.away=t.dwell;t.ghost=t.riders.slice()}"%('1.5' if not ny else '2'))
    R("function drawRiders(){const S=seatR();","function drawRiders(){const S=seatR();for(const t of trains)if(t.ghost&&t.away&&tseen(t).out)t.ghost.forEach((p,k)=>{if(!p)return;carSeat(t,k,p,sq);if(inView(sq.x,sq.y,1))dot({...p,x:sq.x,y:sq.y,grp:null},S*(.94+.12*p.r))});")
    # ---- a helicopter is small on the ground and grows as it climbs; its shadow slides away
    R("const sq={};","const lift=v=>{if(v.kind!=='heli')return 1;if(v.st!=='go')return 0;const a=v.s/7,b=(v.leg.len-v.s)/7,k=clamp(Math.min(a,b),0,1);return k*k*(3-2*k)},hs=v=>v.big*(v.kind==='heli'?.56+.44*lift(v):1);\nconst sq={};")
    R("function deck(v,k,o){const L=Z[v.kind]*v.big/2","function deck(v,k,o){const L=Z[v.kind]*hs(v)/2")
    R("function body(v,x,y,ux,uy,a,full2){const L=Z[v.kind]*v.big/2;","function body(v,x,y,ux,uy,a,full2){const L=Z[v.kind]*(full2?v.big:hs(v))/2;")
    s,n=re.subn(r"(body\(v,[AB]\[0\],[AB]\[1\],tmp\.a,tmp\.b,\.5)\)",r"\1,1)",s);assert n==2,n
    R("for(const v of craft){const L=Z[v.kind]*v.big/2;if(v.kind==='boat'){","for(const v of craft){const L=Z[v.kind]*hs(v)/2,up=lift(v);if(v.kind==='boat'){")
    R("disc(v.x+px(3),v.y+px(5),L*.8,INK.car,.16);","{const q=Z.heli*.5;for(const[k,a]of[[1,.09],[.8,.09],[.6,.08]])shape(v.x+q*(.08+.62*up),v.y+q*(.12+.95*up),v.ux,v.uy,L*k*(1-.12*up),L*k*.62*(1-.12*up),0,0,INK.car,a*(1.25-.5*up))}")
    R("Z[v.kind]*.068)*v.big","Z[v.kind]*.068*(hs(v)/v.big+.12))*v.big")
    # ---- tilt shift, as in the video: sharp across the middle, soft at the top and bottom. Only when you are in close
    R("  gl.blendFunc(gl.DST_COLOR,gl.ZERO);const u=use(pVig);","  tilt();gl.blendFunc(gl.DST_COLOR,gl.ZERO);const u=use(pVig);")
    R("\nfunction draw(){","""
const pTilt=prog(`in vec2 a;out vec2 w;void main(){w=a;gl_Position=vec4(a,0.,1.);}`,`in vec2 w;uniform sampler2D F;uniform vec2 one;uniform float amt;void main(){float t=smoothstep(.40,1.05,abs(w.y-.06))*amt;if(t<.02)discard;vec2 u=w*.5+.5;float r=t*one.y,l=max(0.,log2(max(r*.42,1.)));vec3 c=textureLod(F,u,l).rgb*1.5;float n=1.5;for(int i=0;i<12;i++){float g=float(i)*2.39996,d=sqrt((float(i)+.5)/12.);c+=textureLod(F,u+vec2(cos(g),sin(g))*d*r*vec2(one.x,one.x*one.x/one.x)*vec2(1.,ASPECT),l).rgb;n+=1.;}O=vec4(c/n,smoothstep(0.,.10,t));}`.replace('vec2(one.x,one.x*one.x/one.x)*vec2(1.,ASPECT)','vec2(1.)/vec2(textureSize(F,0))'),['a']);
let fT=null,fW=0,fH=0;function tilt(){const k=clamp((cam.z-1.5)/1.3,0,1);if(!k||window.NOTILT)return;const W1=cv.width,H1=cv.height;gl.activeTexture(gl.TEXTURE3);if(!fT||fW!==W1||fH!==H1){if(fT)gl.deleteTexture(fT);fT=gl.createTexture();fW=W1;fH=H1;gl.bindTexture(gl.TEXTURE_2D,fT);gl.texStorage2D(gl.TEXTURE_2D,5,gl.RGB8,W1,H1);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MAG_FILTER,gl.LINEAR);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE)}else gl.bindTexture(gl.TEXTURE_2D,fT);gl.copyTexSubImage2D(gl.TEXTURE_2D,0,0,0,0,0,W1,H1);gl.generateMipmap(gl.TEXTURE_2D);const u=use(pTilt);gl.uniform1i(u.F,3);gl.uniform2f(u.one,0,9*dpr());gl.uniform1f(u.amt,k);OVER();gl.bindVertexArray(vFull);gl.drawArrays(gl.TRIANGLE_STRIP,0,4);gl.activeTexture(gl.TEXTURE0)}
function draw(){""")
    if ny:R("</style>","/* the Trains button sits top left: keep clear of it */#ui #top{padding-left:92px}</style>")
    open(f,'w').write(s);print('painted',f)
if __name__=='__main__':
    paint('/home/claude/elasticlines/island/index.html',False);paint('/home/claude/nyc2/out/index.html',True)

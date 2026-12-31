# the flood creeps in from the sea on time, shoves the boats ahead of it; crowds squeeze aboard by themselves; uneven building washes; results can be reopened; a new monster every time. Runs last.
import re
BEAST=r'''/* a new monster every time: its own colours, and now and then a crab */
const BEAST=(()=>{const q=new URLSearchParams(location.search).get('beast'),S=[['#8A4CA6','#A874BE','y'],['#1F8A86','#58B7A8','o'],['#C8442E','#E58A4E','y'],['#2F5FB3','#6C97D6','o'],['#C23C7C','#E07FAE','y'],['#7F8A26','#B0B552','r'],['#B8621B','#E0A044','g'],['#3D3F8F','#7C7CC4','r']];let l=-1;try{l=+(localStorage.getItem('evac-beast')??-1)}catch(e){}let i;do i=Math.random()*S.length|0;while(i===l);try{localStorage.setItem('evac-beast',i)}catch(e){}return{crab:q?q==='crab':Math.random()<.4,a:tint(hex(S[i][0])),b:tint(hex(S[i][1])),eye:{y:[1,.82,.22],o:[.99,.62,.20],r:[.93,.34,.24],g:[.62,.88,.42]}[S[i][2]]}})(),KRK=BEAST.a,KRK2=BEAST.b;
function drawCrab(k){const B=4*SZ,t=boil*.30,a=k.ux*.14+.04*Math.sin(t*.8),c=Math.cos(a),s=Math.sin(a),W=(x,y)=>[k.x+(x*c-y*s)*B,k.y+(x*s+y*c)*B+.02*B*Math.sin(t*2.4)],q0=seedL,seg=[],DK=[.50,.33,.46],INKK=tint(INK.black),run=(P,ws,sd)=>{for(let i=0;i<P.length-1;i++){const p=P[i],q=P[i+1],m=[(p[0]+q[0])/2,(p[1]+q[1])/2-.05];seg.push([[W(...p),W(m[0],m[1]),W(...q)],ws[i]*B,(sd+i*.27)%1,i])}},claw=[];
  for(const g of[-1,1]){for(let i=0;i<4;i++){const w=Math.sin(t*2.3+i*1.65+(g>0?1.5:0)),l=.09*w;run([[g*(.86-.07*i),-.18+.23*i],[g*(1.72-.10*i),-.62+.42*i+l],[g*(2.34-.20*i),-.12+.58*i-l],[g*(2.42-.36*i+.05*w),.66+.52*i-l*1.4]],[.30,.23,.13],.13*i+(g>0?.5:0))}
    const n=Math.sin(t*1.05+(g>0?2.2:0)),lift=.10*Math.sin(t*.7+g),o=.10+.42*Math.max(0,n)**.6,wx=g*2.02,wy=-1.72+lift;run([[g*.80,-.48],[g*1.62,-.70],[g*2.18,-1.20+lift*.5],[wx,wy]],[.40,.46,.52],.31+(g>0?.4:0));claw.push([g,wx,wy,o])}
  for(const[P,w]of seg)ribbon(P,w*1.05,WET,.9);ribbons();
  const fin=(f,c,m,al)=>{for(const[g,x,y,o]of claw){let p=W(x-g*.02,y-.42);stamp(p[0],p[1],a-g*.25,B*.60*f,B*.74*f,1,c,al,.2+g*.1);/* the fixed finger, then the one that snaps */
      p=W(x-g*.42+g*o*.18,y-1.42);shape(p[0],p[1],Math.cos(a+g*o*.25),Math.sin(a+g*o*.25),g*B*.98*f,B*1.12*f,6.3,0,c,al);p=W(x-g*(.62+o*.75),y-1.02+o*.10);const r=a-g*(.22+o*.95);shape(p[0],p[1],Math.cos(r),Math.sin(r),-g*B*.60*f,B*.80*f,6.6,0,c,al)}stamps(m)};
  seg.sort((p,q)=>p[3]-q[3]);for(const[P,w,sd,i]of seg){seedL=sd;ribbon(P,w,i>1?KRK2:KRK,1);if(!i){seedL=sd+.4;ribbon(P.slice(0,2),w*.8,DK,.55)}}mark();seedL=q0;
  fin(1.03,WET,0,.93);fin(1,KRK,1,1);for(const[g,x,y]of claw){const p=W(x-g*.02,y-.30);stamp(p[0],p[1],g,B*.40,B*.46,0,KRK2,.6,.3)}stamps(1);
  const m=W(0,0);shape(m[0],m[1],c,s,B*1.42,B*1.10,5.2,0,WET,.96);stamps(0);shape(m[0],m[1],c,s,B*1.40,B*1.08,5.2,0,KRK,1);stamps(1);
  for(let i=0;i<10;i++){const p=W((hsh(i,3)-.5)*1.7,(hsh(i,4)-.4)*1.0),z=B*(.025+.05*hsh(i,5));stamp(p[0],p[1],i,z,z,1,KRK,.75,hsh(i,6))}stamps(1);
  /* sunk black sockets, and narrow eyes that glare inward */
  for(const g of[-1,1]){const p=W(g*.34,-.80);stamp(p[0],p[1],-g*.45,B*.25,B*.17,1,INKK,.95,.2)}stamps(1);for(const g of[-1,1]){const p=W(g*.34+k.ux*.03,-.80);shape(p[0],p[1],Math.cos(a-g*.5),Math.sin(a-g*.5),B*.165,B*.062,0,0,GLOW,1)}shapes();for(const g of[-1,1]){const p=W(g*.34+k.ux*.03,-.80);shape(p[0],p[1],Math.cos(a-g*.5),Math.sin(a-g*.5),B*.17,B*.066,0,0,BEAST.eye,1);shape(p[0]-g*B*.03,p[1],0,1,B*.06,B*.022,0,0,INKK,1)}shapes(1)}
'''
SHOVE=r'''/* the turquoise edge of the water shoves boats along in front of it. They ride it for a moment, then make for the nearest dry bank ahead */
const blue=(x,y)=>!HIGH||!evac?-99:Math.max(front-DP(y)-6,DID==='waves'?evT-doom[gcell(x,y)]-6:-99),FWD=()=>BIG?-1:1;
function ahead(k,x,y){let b=1e9,r=null;for(const p of coast[k]){const d=blue(p[0],p[1])+6;if(d>-5)continue;if(!k){const n=nearNode(p[0],p[1]);if(n<0||bad(NX[n],NY[n],2))continue}const m=hyp(p[0]-x,p[1]-y)+(d<-34?20:0);if(m<b){b=m;r=p}}return r&&r.slice()}
function shove(v,dt){if(v.kind!=='boat'||!HIGH||!evac)return false;const f=front-DP(v.y)-6,s=DID==='waves'?evT-doom[gcell(v.x,v.y)]-6:-99;v.calm=Math.max(0,(v.calm||0)-dt);
  if(!(v.dr>0)){if(f<=0&&s<=0||v.calm>0)return false;v.dr=4.5}
  v.dr-=dt;v.v=0;const x0=v.x,y0=v.y;if(f>0)v.y+=FWD()*Math.min(f,13*dt);if(s>0)v.y-=FWD()*Math.min(s*.8,13*dt);
  if(onLand(v.x,v.y)>1){for(let k=1;k<45;k++){const a=onLand(v.x+k,v.y)<2&&v.x+k<122,b=onLand(v.x-k,v.y)<2&&v.x-k>-22;if(a||b){v.x+=(a?1:-1)*Math.min(k,11*dt);break}}}
  /* broadside on, rocking */
  turn(v,(v.ux<0?-1:1),FWD()*(.22+.35*Math.sin(evT*2.6+v.cap+x0)),Math.min(1,dt*3.2));if(v.st==='load')v.w=Math.max(v.w,.5);
  if(v.dr<=0){let A=v.A,B=v.B,ok=true;if(blue(...A)>-6||bad(NX[v.pick.node],NY[v.pick.node])){A=ahead(0,v.x,v.y);if(!A)ok=false}if(blue(...B)>-6){B=ahead(1,v.x,v.y);if(!B)ok=false}if(!ok){if(!v.riders.length||!B){v.dr=1.5;return true}A=v.A}v.A=A;v.B=B;v.via=[];lay(v);send(v,v.riders.length?'b':v.to);v.calm=3;redo=true}
  return true}
'''
for F,ny in(('/home/claude/elasticlines/island/index.html',0),('/home/claude/nyc2/out/index.html',1)):
    s=open(F).read()
    def R(a,b,n=1):
        global s
        assert s.count(a)==n,(F,a[:80],s.count(a));s=s.replace(a,b)
    # --- the flood sets off from the open sea when the siren goes, and reaches land when it always did
    i=s.index("const fY=t=>{");j=s.index("};",i)+2
    s=s[:i]+"const fY=t=>{if(K.flood<0)return -99;const S0=LEVEL.f[0]-%d;if(t>K.flood){const u=clamp((K.time-t)/(K.time-K.flood),0,1);return S0+(LEVEL.f[0]-S0)*(1-(1-u)**1.25)}const k=clamp((K.flood-t)/K.flood,0,1);return LEVEL.f[0]+LEVEL.f[1]*(DID==='waves'?.6:1)*k+.9*Math.sin(k*42)+.3*Math.sin(k*97)};"%(46 if ny else 74)+s[j:]
    R("redo=true,front=-9,","redo=true,front=-99,");R("if(evac&&front>-5){sea(1)","if(evac&&HIGH){sea(1)")
    if not ny:R("LEVEL.f[1]*(DID==='waves'?.6:1)","LEVEL.f[1]*(DID==='waves'?.6:LID==='manhattan'?1.22:1)")
    # --- no shimmer on the open water
    i=s.index("if(mode<.5){float wv=");j=s.index("O=vec4(c,1.);}",i);s=s[:i]+"if(mode<.5){"+s[j:]
    # --- buildings: pale and dry in one part, thick and wet where it ran to
    i=s.index("vec3 grit(vec3 c,vec2 w,float seed){");j=s.index("/* water: deeper along",i)
    s=s[:i]+r'''vec3 grit(vec3 c,vec2 w,float seed){vec2 u=w+seed*37.;float D=deep.x,e0=D*.26,r=fract(seed*91.7),q=fract(seed*47.3),v=fract(seed*29.1),an=seed*43.;vec2 g=vec2(pool(w+vec2(e0,0.)).x-pool(w-vec2(e0,0.)).x,pool(w+vec2(0.,e0)).x-pool(w-vec2(0.,e0)).x)/(e0*2.);
float n=dab(u/25.).g,m=dab(u/(D*9.)).b,m2=dab(u/(D*4.6)+.4).b,d=max(pool(w).x+D*(.07*n+.12*m2),0.),side=dot(-g,vec2(cos(an),sin(an))),up=smoothstep(-.55,.95,side+.55*m+.30*m2);
/* a narrow rim all round, and a deep soft bleed from the side the paint ran to */
float bleed=exp(-d/(D*(.30+.42*v)))*up,rim=exp(-d/(D*(.07+.05*q)))*(.42+.40*r)+exp(-d/(D*.022))*.22;
return PAPER*pow(clamp(c/PAPER,.02,1.),vec3(max(.13+.17*r+(1.75+.95*q)*bleed+rim+.20*n*(.35+bleed)+.26*max(m2,-.3)*(.5+bleed),.09)));}
'''+s[j:]
    # --- crowds squeeze on without being told
    s,k=re.subn(r"shove:\.9[08]?,","shove:.88,",s);assert k==1,(F,k)
    s,k=re.subn(r"v\.cap\*calm\(L?\)","v.cap*Math.max(.28,calm())",s);assert k==1,(F,k)
    R("else if(h.part==='via')v.via[h.i]=","else if(h.part==='via'&&v.kind==='boat'&&blue(x,y)>-3)say('The water is pushing too hard there.',2);else if(h.part==='via')v.via[h.i]=")
    if not ny:R('people:1040,each:221','people:1250,each:184')
    # --- boats
    R("function moveCraft(v,dt){",SHOVE+"function moveCraft(v,dt){");R("v.big*=1-dt*.7;return}","v.big*=1-dt*.7;return}if(shove(v,dt))return;")
    R("const nearCoast=(k,x,y)=>{let b=1e9,r=null;for(const p of coast[k]){","const nearCoast=(k,x,y)=>{let b=1e9,r=null;const dry=typeof DID==='string'&&hot()&&coast[k].filter(p=>blue(p[0],p[1])<-3);for(const p of dry&&dry.length?dry:coast[k]){")
    R("const nearCoast=(k,x,y)","let ready=0;const hot=()=>ready&&evac&&HIGH,nearCoast=(k,x,y)")
    R("let warned=false;\n","let warned=false;ready=1;\n")
    # --- results: tap outside to see the map, and a button to get them back
    R("$('look').onclick=()=>{$('result').hidden=true};","{const away=()=>{$('result').hidden=true;$('back').hidden=false};$('look').onclick=away;$('result').addEventListener('click',e=>{if(e.target===$('result'))away()});$('back').onclick=()=>{$('result').hidden=false;$('back').hidden=true}}")
    R('<button id="how">How to play</button>','<button id="back" hidden>My results</button><button id="how">How to play</button>')
    # --- monsters: a shell and a claw for the stamp shader
    R("if(I>3.5){float v=q.y*.5+.5","""if(I>5.5){float n=dab(w/9.+V*5.).g,o=1.-length(q),y=length(q-vec2(.50,.10))-.70-.045*abs(sin(atan(q.y-.1,q.x-.5)*11.))+.02*n,e=min(o,y*1.15);m=smoothstep(0.,.05,e);d=clamp(.06+.62*exp(-max(e,0.)/.085)+.25*n+.30*dab(q*.2+V*3.).b+.25*smoothstep(-.2,1.,q.y),0.,1.2);}
else if(I>4.5){float an=atan(q.y,q.x),n=dab(w/13.+.3).g,b=dab(w/34.).b,top=smoothstep(.10,-.25,q.y),l=length(vec2(q.x*(1.+.42*max(q.y,0.)*max(q.y,0.)+.10*abs(q.x)),q.y*(1.06-.12*abs(q.x)))),tooth=abs(fract(an*3.02+.5)-.5)*2.,e=.90-l+top*(.115*tooth-.045)+.012*n;m=smoothstep(0.,.03,e);
float gr=smoothstep(.05,0.,abs(abs(q.x)-.30-.18*q.y*q.y-.03*n))*smoothstep(.62,.2,abs(q.y-.05))+smoothstep(.04,0.,abs(q.y-.02-.30*q.x*q.x))*smoothstep(.55,.2,abs(q.x));
d=clamp(-.12+.95*exp(-max(e,0.)/.17)+.45*exp(-max(e,0.)/.045)+.22*n+.30*b+.28*gr+.35*smoothstep(.1,.9,q.y)+.22*smoothstep(-.3,-.8,q.y),-.2,1.25);}
else if(I>3.5){float v=q.y*.5+.5""")
    s,k=re.subn(r"KRK=tint\(hex\('#8A4CA6'\)\),KRK2=tint\(hex\('#A874BE'\)\),","",s);assert k==1
    R("/* every flame is","%BEAST%/* every flame is",s.count("/* every flame is")) if s.count("/* every flame is") else R("function drawDis(){","%BEAST%function drawDis(){")
    s=s.replace("%BEAST%",BEAST,1).replace("%BEAST%","")
    R("if(DID==='kraken'&&evT>=DD.at){","if(DID==='kraken'&&evT>=DD.at&&BEAST.crab)drawCrab(DD);else if(DID==='kraken'&&evT>=DD.at){")
    R("stamp(x,y,g,B*.29,B*.27,1,FY,1,.2+g*.1)","stamp(x,y,g,B*.29,B*.27,1,BEAST.eye,1,.2+g*.1)")
    s=s.replace("kraken:' from the kraken'","kraken:BEAST.crab?' from the giant crab':' from the kraken'")
    R("window.G={","window.G={BEAST,blue,ahead,")
    open(F,'w').write(s)
print('tide, boats, crowds, washes, monsters')

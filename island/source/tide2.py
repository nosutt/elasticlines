# the flood creeps in from the sea on time, shoves the boats ahead of it; crowds squeeze aboard by themselves; uneven building washes; results can be reopened; a new monster every time. Runs last.
import re
BEAST=r'''/* a new monster every time: its own colours, and now and then a crab */
const BEAST=(()=>{const q=new URLSearchParams(location.search).get('beast'),S=[['#8A4CA6','#B07CC8','y'],['#12908A','#4FC0B0','o'],['#C62F25','#EE8A4A','y'],['#1F5CC4','#62A0E6','o'],['#D42F86','#F08FBE','y'],['#6F9A1E','#B4CC4A','r'],['#D9731A','#F2B24A','g'],['#4A4648','#8D8486','r']];let crab=Math.random()<.5;try{const was=localStorage.getItem('evac-crab');if(was!==null)crab=was!=='1';if(q)crab=q==='crab';if(DID==='kraken')localStorage.setItem('evac-crab',crab?'1':'0')}catch(e){}/* each monster works through all eight colours, shuffled, before any comes back */let i=Math.random()*S.length|0;const DK2=crab?'evac-deck-crab':'evac-deck-kraken';try{let D=JSON.parse(localStorage.getItem(DK2)||'{}'),L=D.left||[];if(!L.length){L=S.map((_,k)=>k);for(let k=L.length-1;k>0;k--){const r=Math.random()*(k+1)|0;[L[k],L[r]]=[L[r],L[k]]}if(L[0]===D.last)L.push(L.shift())}i=L[0];if(DID==='kraken')localStorage.setItem(DK2,JSON.stringify({left:L.slice(1),last:i}))}catch(e){}if(q&&!new URLSearchParams(location.search).has('film'))try{const u=new URL(location.href);u.searchParams.delete('beast');history.replaceState(null,'',u)}catch(e){}return{crab,a:tint(hex(S[i][0])),b:tint(hex(S[i][1])),eye:{y:[1,.82,.22],o:[.99,.62,.20],r:[.93,.34,.24],g:[.62,.88,.42]}[S[i][2]]}})(),KRK=BEAST.a,KRK2=BEAST.b;
/* each claw has its own mind: it opens slowly, holds, and snaps. 0 shut, 1 wide */
function pinch(g,k){const T=boil/12*(g>0?.62:.47)+(g>0?.3:.75),n=Math.floor(T),f=T-n,to=.25+.75*hsh(n+(g>0?40:90),3),hot2=k.hunt&&k.near?1:0,o=f<.5?to*(1-(1-f/.5)**2):f<.78?to:f<.86?to*(1-(f-.78)/.08):0;return clamp(Math.max(o,hot2*(.75+.25*Math.sin(boil*.9+g))*(f<.8?1:0)),0,1)}
/* feeding: the claws take turns bringing something to his mouth. 0 out in front, 1 at the face */
function feed(g,k){if(k.hunt&&k.near)return 0;const f=(boil/12/3.3+(g>0?0:.5))%1,S=x=>x*x*(3-2*x);return f<.16?S(f/.16):f<.40?1:f<.58?1-S((f-.40)/.18):0}
function drawCrab(k){const B=3.9*SZ,t=boil*.30,a=Math.atan2(k.uy,k.ux)+(k.side||0)+.035*Math.sin(t*1.7),c=Math.cos(a),s=Math.sin(a),W=(x,y)=>[k.x+(x*c-y*s)*B,k.y+(x*s+y*c)*B],q0=seedL,seg=[],DK=[.50,.33,.46],INKK=tint(INK.black),run=(P,ws,sd)=>{for(let i=0;i<P.length-1;i++){const p=P[i],q=P[i+1],m=[(p[0]+q[0])/2,(p[1]+q[1])/2-.05];seg.push([[W(...p),W(m[0],m[1]),W(...q)],ws[i]*B,(sd+i*.27)%1,i])}},claw=[];
  for(const g of[-1,1]){/* sideways steps: every leg reaches out along the way he is going, then pulls */for(let i=0;i<4;i++){const ph=t*2.5+i*1.65+(g>0?1.5:0),w=.17*Math.sin(ph),l=.10*Math.max(0,Math.cos(ph));run([[g*(.86-.07*i),-.18+.23*i],[g*(1.72-.10*i)+w*.5,-.60+.42*i-l],[g*(2.34-.20*i)+w,-.12+.58*i-l],[g*(2.44-.36*i)+w*1.35,.66+.52*i-l*1.5]],[.30,.23,.13],.13*i+(g>0?.5:0))}
    const e=feed(g,k),nib=e>.9?.10+.16*Math.abs(Math.sin(boil*.8)):.05,o=pinch(g,k)*(1-e)+nib*e,M=(p,q)=>p+(q-p)*e,sw=.10*Math.sin(t*.55+g*1.3)*(1-e)+(e>.9?.05*Math.sin(boil*.8):0),wx=g*M(1.86+.07*Math.sin(t*.4+g),2.16),wy=M(-1.02,-1.02)+sw,ax=g*M(.02+.10*Math.sin(t*.47+g*2),-1.02);run([[g*.84,-.42],[g*M(1.52,1.60),M(-.44,-.46)],[wx+Math.sin(ax)*.10,wy-.04]],[.44,.60],.31+(g>0?.4:0));claw.push([g,wx,wy,ax,o])}
  for(const[P,w]of seg)ribbon(P,w*1.05,WET,.9);ribbons();
  /* a heavy palm, the great hooked finger on the outside curling in to its point, and the small toothed one inside closing up against it. Each finger swings on its own hinge */
  const KC=1.16,fin=(f,c1,m,al)=>{for(const part of[2,1,0])for(const[g,x,y,ax,o]of claw){const jaw=part===1?-.30+.62*o:part===2?.12-.42*o:0,hinge=part===1?[-.02,-1.10]:[-.34,-.80],ctr=[[0,-.60],[-.56,-1.66],[-.73,-1.06]][part],h=[.80,.92,.68][part],C1=Math.cos(jaw),S1=Math.sin(jaw),dx=ctr[0]-hinge[0],dy=ctr[1]-hinge[1],X=(hinge[0]+dx*C1-dy*S1)*KC,Y=(hinge[1]+dx*S1+dy*C1)*KC,C=Math.cos(ax),S=Math.sin(ax),p=W(x+g*X*C-Y*S,y+g*X*S+Y*C),r=a+ax+g*jaw,z=B*KC*h/1.1/.94*(f>1?1.035:1);shape(p[0],p[1],Math.cos(r),Math.sin(r),g*z,z,8.2+part+.3*(g>0?1:0),0,c1,al)}stamps(m)};
  seg.sort((p,q)=>p[3]-q[3]);for(const[P,w,sd,i]of seg){seedL=sd;ribbon(P,w,i>1?KRK2:KRK,1);if(!i){seedL=sd+.4;ribbon(P.slice(0,2),w*.8,DK,.55)}}mark();seedL=q0;
  fin(1.03,WET,0,.93);fin(1,KRK,1,1);for(const[g,x,y,ax]of claw)for(let q=0;q<6;q++){const X=g*(hsh(q,31)-.42)*.72*KC,Y=-(.35+.62*hsh(q,32))*KC,p=W(x+X*Math.cos(ax)-Y*Math.sin(ax),y+X*Math.sin(ax)+Y*Math.cos(ax)),z=B*(.045+.07*hsh(q,33));stamp(p[0],p[1],q,z,z*1.15,1,KRK,.7,hsh(q,34))}stamps(1);
  const m=W(0,0);shape(m[0],m[1],c,s,B*1.42,B*1.10,5.2,0,WET,.96);stamps(0);shape(m[0],m[1],c,s,B*1.40,B*1.08,5.2,0,KRK,1);stamps(1);
  for(let i=0;i<10;i++){const p=W((hsh(i,3)-.5)*1.7,(hsh(i,4)-.4)*1.0),z=B*(.025+.05*hsh(i,5));stamp(p[0],p[1],i,z,z,1,KRK,.75,hsh(i,6))}stamps(1);
  /* stubby stalks leaning outward, each with a wet black ball on the end */
  const eye=g=>{const w=.03*Math.sin(t*1.9+g*1.4);return[[g*.27,-.78],[g*(.40+w),-1.0],[g*(.47+w),-1.13]]};
  for(const g of[-1,1]){const P=eye(g).map(p=>W(...p));ribbon(P,B*.21,WET,.9)}ribbons();for(const g of[-1,1]){const P=eye(g).map(p=>W(...p));seedL=.3+g*.2;ribbon(P,B*.19,KRK,1);ribbon(P.slice(0,2),B*.15,DK,.6)}mark();seedL=q0;
  for(const g of[-1,1]){const p=W(...eye(g)[2]);stamp(p[0],p[1],a+g,B*.165,B*.155,1,INK.black,1.4,.3+g*.1)}stamps(0);for(const g of[-1,1]){const e=eye(g)[2],p=W(e[0]-.045,e[1]-.05);shape(p[0],p[1],c,s,B*.034,B*.026,0,0,INK.light,.85)}shapes()}
/* in the sea: half under, with rings running off it */
function sunk(k){const w=k.wet||0;if(w<.03)return;const B=3.9*SZ;stamp(k.x,k.y,boil*.004,B*2.5,B*2.1,1,[.58,.78,.78],.66*w,.3);stamps(1,1)}
function rings2(k){const w=k.wet||0;if(w<.03)return;const B=3.9*SZ,q0=seedL;for(let i=0;i<3;i++){const f=(boil*.022+i/3)%1,R=B*(1.5+1.7*f),P=[];for(let j=0;j<=26;j++){const a=i*2.1+j/26*4.6;P.push([k.x+Math.cos(a)*R*(1+.05*Math.sin(a*5+i)),k.y+Math.sin(a)*R*.86*(1+.05*Math.sin(a*4))])}seedL=i*.3+.1;ribbon(P,B*.10*(1-f*.5),WET,.75*w*(1-f)*Math.min(1,f*6))}ribbons();seedL=q0}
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
    R("vec4 t=texture(tips,vec2((u.x+min(I,3.))/4.,u.y));float m=mix(smoothstep(.25,.75,t.g),smoothstep(.05,1.,texture(tips,vec2((u.x+min(I,3.))/4.,u.y),4.).g),wet),d=t.r;","vec2 at=vec2((u.x+(I>7.5?I-8.:min(I,3.)))/4.,(u.y+(I>7.5?1.:0.))*.5);vec4 t=texture(tips,at);float m=mix(smoothstep(.25,.75,t.g),smoothstep(.05,1.,texture(tips,at,4.).g),wet),d=t.r;")
    R("tips.jpg?v=1","tips.jpg?v=2")
    R("if(I>3.5){float v=q.y*.5+.5","""if(I>7.5){float n=dab(w/9.+V*5.).g,b=dab(w/27.+V*3.).b;d=clamp(d*1.05-.10+.26*n+.34*b,-.15,1.25);}
else if(I>5.5){float n=dab(w/9.+V*5.).g,o=1.-length(q),y=length(q-vec2(.50,.10))-.70-.045*abs(sin(atan(q.y-.1,q.x-.5)*11.))+.02*n,e=min(o,y*1.15);m=smoothstep(0.,.05,e);d=clamp(.06+.62*exp(-max(e,0.)/.085)+.25*n+.30*dab(q*.2+V*3.).b+.25*smoothstep(-.2,1.,q.y),0.,1.2);}
else if(I>4.5){float an=atan(q.y,q.x),n=dab(w/13.+.3).g,b=dab(w/34.).b,top=smoothstep(.10,-.25,q.y),l=length(vec2(q.x*(1.+.42*max(q.y,0.)*max(q.y,0.)+.10*abs(q.x)),q.y*(1.06-.12*abs(q.x)))),tooth=abs(fract(an*3.02+.5)-.5)*2.,e=.90-l+top*(.115*tooth-.045)+.012*n;m=smoothstep(0.,.03,e);
float gr=smoothstep(.05,0.,abs(abs(q.x)-.30-.18*q.y*q.y-.03*n))*smoothstep(.62,.2,abs(q.y-.05))+smoothstep(.04,0.,abs(q.y-.02-.30*q.x*q.x))*smoothstep(.55,.2,abs(q.x));
d=clamp(-.12+.95*exp(-max(e,0.)/.17)+.45*exp(-max(e,0.)/.045)+.22*n+.30*b+.28*gr+.35*smoothstep(.1,.9,q.y)+.22*smoothstep(-.3,-.8,q.y),-.2,1.25);}
else if(I>3.5){float v=q.y*.5+.5""")
    s,k=re.subn(r"KRK=tint\(hex\('#8A4CA6'\)\),KRK2=tint\(hex\('#A874BE'\)\),","",s);assert k==1
    R("/* every flame is","%BEAST%/* every flame is",s.count("/* every flame is")) if s.count("/* every flame is") else R("function drawDis(){","%BEAST%function drawDis(){")
    s=s.replace("%BEAST%",BEAST,1).replace("%BEAST%","")
    R("if(DID==='kraken'&&evT>=DD.at){","if(DID==='kraken'&&evT>=DD.at)rings2(DD);if(DID==='kraken'&&evT>=DD.at&&BEAST.crab)drawCrab(DD);else if(DID==='kraken'&&evT>=DD.at){")
    R("\n  if(DID==='meteors')for(const m of DD.M){","\n  if(DID==='kraken'&&evT>=DD.at)sunk(DD);\n  if(DID==='meteors')for(const m of DD.M){")
    # --- it hunts: crowds nobody is leading, and every so often a boat
    R("if((k.next-=dt)<0||!k.goal){k.next=5;","""{/* back into the sea after a ship */const wetNow=onLand(k.x,k.y)===0?1:0;k.wet=(k.wet||0)+(wetNow-(k.wet||0))*Math.min(1,dt*2.2);if(k.side===undefined){k.side=k.ux>=0?0:Math.PI;k.hw=26}k.near=0;
       if(!k.hunt&&(k.hw-=dt)<0){let b=1e9;for(const v of craft)if(v.kind==='boat'&&v.st!=='sink'){const d=hyp(v.x-k.x,v.y-k.y)-(v.riders.length?6:0);if(d<b){b=d;k.hunt=v}}k.hl=BIG?24:19;if(k.hunt){alarm=Math.max(alarm,.6);say(`${BEAST.crab?'The crab':'The kraken'} is going after a ferry. Move the boat!`,5)}else k.hw=20}
       if(k.hunt){const v=k.hunt;if((k.hl-=dt)<0||v.st==='sink'||!craft.includes(v)){if(v.st!=='sink'&&craft.includes(v))say('The ferry got away.',3);k.hunt=null;k.hw=rand(24,36);k.next=0}else{k.goal=[v.x,v.y];k.next=1;k.near=hyp(v.x-k.x,v.y-k.y)<11*SZ?1:0}}}
     if(!k.hunt&&((k.next-=dt)<0||!k.goal)){k.next=5;""")
    R("k.at+16?3.4:BIG?1.35:1.7)-k.v)","k.at+16?3.4:(BIG?1.35:1.7)*(k.hunt?1.35:1)*(1+(k.wet||0)*.95))-k.v)")
    i=s.index("const t=Math.min(1,dt*1.1),ux=k.ux+(dx/d-k.ux)*t");j=s.index("k.x+=k.ux*k.v*dt;",i)
    s=s[:i]+"/* a crab does not turn round to go back: it just scuttles the other way */if(BEAST.crab&&(dx*k.ux+dy*k.uy)/d<-.45&&d>2){k.ux=-k.ux;k.uy=-k.uy;k.side+=Math.PI;k.v*=.15}turn(k,dx,dy,Math.min(1,dt*1.1));"+s[j:]
    # --- loose crowds bolt when it comes near; people you are leading keep their heads
    R("k.x+=k.ux*k.v*dt;k.y+=k.uy*k.v*dt;","k.x+=k.ux*k.v*dt;k.y+=k.uy*k.v*dt;if((k.fr=(k.fr||0)-dt)<0){k.fr=.5;for(const p of people)if(!p.grp&&!p.wild&&(p.st==='walk'||p.st==='wait'||p.st==='mill')&&!isX(p.e)&&hyp(p.x-k.x,p.y-k.y)<(BIG?13:20)&&rnd()<.6){if(p.st==='wait'){p.at.q--;p.at=null;p.st='mill';p.w=rand(0,.3);p.e=undefined}p.wild=4+(rnd()*5|0)}}")
    R("`The kraken took a ${","`${BEAST.crab?'The crab':'The kraken'} took a ${")
    R("for(const p of people)if(onFoot(p)&&onLand(p.x,p.y)===1){const k=(p.x/6|0)","for(const p of people)if(onFoot(p)&&onLand(p.x,p.y)===1&&!(DID==='kraken'&&p.grp)){const k=(p.x/6|0)")
    R("let v=(evac?K.run*(p.wild?1.15:1):","let v=(evac?K.run*(p.wild?1.15:p.ord&&DID==='kraken'?1.3:1):")
    R("stamp(x,y,g,B*.29,B*.27,1,FY,1,.2+g*.1)","stamp(x,y,g,B*.29,B*.27,1,BEAST.eye,1,.2+g*.1)")
    s=s.replace("kraken:' from the kraken'","kraken:BEAST.crab?' from the giant crab':' from the kraken'")
    R("window.G={","window.G={BEAST,blue,ahead,")
    open(F,'w').write(s)
print('tide, boats, crowds, washes, monsters')

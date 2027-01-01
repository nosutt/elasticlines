# the freeze: cold comes in off one side, the shallows turn to ice first, boats lock in place, then the frost crosses the city. Both games
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:90],s.count(a));s=s.replace(a,b)
GL=r"""/* ice. Every crystal has its own middle: six arms shoot out, branches come off them, and the gaps fill in last. k: how much is frozen, how feathery, how close to the crack between two crystals, its own number */
vec4 ice(vec2 w,float cell,float now){vec2 W=w+vec2(nz(w/60.).r,nz(w/60.+.4).g)*.45;w+=vec2(nz(w/60.).r,nz(w/60.+.4).g)*1.6+vec2(dab(w/36.).b,dab(w/36.+.5).b)*1.0+vec2(dab(w/15.).g,dab(w/15.+.3).g)*.25;vec2 g=w/cell,i=floor(g),v=vec2(0.);float b=9.,b2=9.,id=0.;
 for(int y=-1;y<2;y++)for(int x=-1;x<2;x++){vec2 n=i+vec2(x,y),h=fract(sin(vec2(dot(n,vec2(127.1,311.7)),dot(n,vec2(269.5,183.3))))*43758.5453),d=n+.12+.76*h-g;float L=dot(d,d);if(L<b){b2=b;b=L;v=d;id=h.x;}else if(L<b2)b2=L;}
 vec2 sd=w+v*cell,p=W-sd;float t0=textureLod(deeps,(sd-dbox.xy)/dbox.zw,0.).b*300.,r=length(p),a=atan(p.y,p.x)+id*6.2832;a=abs(mod(a+.5236,1.0472)-.5236);vec2 q=r*vec2(cos(a),sin(a));
 float S=cell*.155,x0=q.x-q.y*.577,u=x0/S+.25,db=(.5-abs(fract(u)-.5))*S*.866,s2=S*.62,dc=(.5-abs(fract(q.y/s2+.5)-.5))*s2+step(q.y,s2*.5)*9.,m=dab(w/27.).b;
 float arm=q.y*.8,lace=min(arm,min(db+.06+q.y*.06,dc*1.15+.10+q.y*.05)),x=now-t0+11.-r*1.05-lace*(11.+5.*fract(id*7.3))-m*1.2;
 return vec4(smoothstep(0.,1.,x),exp(-max(lace+.04*m,0.)/(cell*.020))*(.55+.45*exp(-r/(cell*.45))),(sqrt(b2)-sqrt(b))*cell*.5,id);}
vec3 iced(vec2 w,float lev,vec4 k){vec3 C[7]=vec3[7](vec3(.800,.895,.910),vec3(.690,.840,.905),vec3(.580,.765,.885),vec3(.475,.675,.850),vec3(.390,.590,.800),vec3(.315,.505,.735),vec3(.255,.425,.660));vec2 u=w+k.w*61.;
 float tone=.80+.34*(k.w-.5)+.26*dab(u/24.).g+.22*dab(u/40.).b+.38*exp(-k.z/.16)+.22*exp(-k.z/1.1);vec3 c=PAPER*pow(C[int(lev)]/PAPER,vec3(max(tone,.3)));return mix(c,vec3(.965,.975,.965),k.y*(.86+.2*dab(u/17.).b));}
"""
for F,ny in(('/home/claude/elasticlines/island/index.html',0),('/home/claude/nyc2/out/index.html',1)):
    s=open(F).read();cell='11.' if not ny else '9.'
    R('"ufos": {"name": "UFOs"','"freeze": {"name": "Deep freeze", "warn": "The cold is coming", "took": "The cold took", "sea": "A deadly cold is coming.", "go": "The water freezes first. Use the boats before the ice locks them in.", "help": "<p><b>Deep freeze.<\\/b> A killing cold creeps in from one side, a different side every game. The shallow water by the shore turns to ice before the deep water does. A ferry caught in the ice is stuck for good, and the people on it walk to shore over the ice. Then the frost crosses the city, and nobody lives through it.<\\/p>"}, "ufos": {"name": "UFOs"')
    R("/* rising water creeps over the paper",GL+"/* rising water creeps over the paper")
    R("uniform float mode,storm,front;void main(){vec2 q=w*kz;","uniform float mode,storm,front,chill;void main(){vec2 q=w*kz;")
    R("if(mode<.5){O=vec4(c,1.);}","if(mode<.5){if(chill>=0.&&sound(w).b*300.<chill+20.){vec4 k=ice(w,"+cell+",chill);float dusk=exp(-max(0.,sound(w).b*300.-chill)/5.);c=mix(c,mix(c,vec3(.80,.88,.91),.35),dusk);c=mix(c,iced(w,lev,k),k.x);}O=vec4(c,1.);}")
    R("gl.uniform1f(u.mode,m);gl.uniform1f(u.storm,storm);","gl.uniform1f(u.mode,m);if(u.chill)gl.uniform1f(u.chill,DID==='freeze'&&evac?evT/TS:-1);gl.uniform1f(u.storm,storm);")
    R("function drawDoom(){if(!pDoom||DID==='virus'||","""/* frost over the streets and the roofs: see-through, so the city still shows */
const pFrost=DID!=='freeze'?null:prog(`in vec2 a;uniform vec2 half_;out vec2 w;void main(){gl_Position=whole(a,half_,w);}`,`in vec2 w;uniform float chill;void main(){vec4 q=sound(w);if(q.r>.12||q.b*300.>chill+10.)discard;vec4 k=ice(w,"""+('7.' if not ny else '5.')+""",chill-3.);if(k.x<.004)discard;vec2 u=w+k.w*61.;float G=dab(u/24.).g,B=dab(u/40.).b,crack=exp(-k.z/.14);vec3 c=mix(vec3(.66,.82,.93),vec3(.86,.93,.96),clamp(.5+.5*B+.4*(k.w-.5),0.,1.));c=mix(c,vec3(.40,.62,.82),crack*.55);c=mix(c,vec3(.98,.985,.975),k.y*.85);O=vec4(c,k.x*clamp(.50+.20*G+.34*k.y+.25*crack,.2,.93));}`,['a']);
function drawFrost(){const u=use(pFrost);gl.uniform1f(u.chill,evT/TS);gl.uniform2f(u.half_,cv.width/2/scale,cv.height/2/scale);gl.uniform4f(u.cam,cam.x+jx,cam.y+jy,1,1);gl.bindVertexArray(vFull);gl.drawArrays(gl.TRIANGLE_STRIP,0,4)}
/* the ferries the ice has caught */
const STUCK=[];function drawStuck(){for(const v of STUCK)hull(v)}
function drawDoom(){if(DID==='freeze')return drawFrost();if(!pDoom||DID==='virus'||""")
    R("for(const e of crossings)if(ety[e]===3){span(e)}ribbons();" if not ny else "shapes();bake('decks',()=>{","drawStuck();shapes();for(const e of crossings)if(ety[e]===3){span(e)}ribbons();" if not ny else "drawStuck();shapes();bake('decks',()=>{")
    R(" ufos:{start(){DD=",""" freeze:{start(){if(!BED.V)seabed();
    /* the cold rolls in from one side. Ground and shelves freeze quickly, deep water holds out longest */
    const q=3,w=Math.ceil(BED.w/q),h=Math.ceil(BED.h/q),st=BED.st*q,N=hill(Math.random()*1e6|0),T=new Float32Array(w*h),C=new Float32Array(w*h),a=MR(0,TAU),ux=Math.cos(a),uy=Math.sin(a),cx=(XL+XH)/2,cy=(LO+HI)/2,L=BIG?1.25:1;let far=-1e9;const at_=(x,y)=>clamp((y-DB[1])/st|0,0,h-1)*w+clamp((x-DB[0])/st|0,0,w-1);
    for(const b of homes)far=Math.max(far,(b.c[0]-cx)*ux+(b.c[1]-cy)*uy);for(let y=0,i=0;y<h;y++)for(let x=0;x<w;x++,i++){const X=DB[0]+(x+.5)*st,Y=DB[1]+(y+.5)*st,k=Math.min(y*q,BED.h-1)*BED.w+Math.min(x*q,BED.w-1),d=BED.D[k];T[i]=(X-cx)*ux+(Y-cy)*uy>far+34?0:1e8;C[i]=(BED.L[k]?1.25:.75+d*.022)*Math.exp(.5*N(X/30*L,Y/30*L))}
    climb(T,C,w,h,st);let lo=1e9,hi=0;for(const b of homes){const t=T[at_(...b.c)];lo=Math.min(lo,t);hi=Math.max(hi,t)}
    /* in seconds of a five minute game: the sea starts to go at once, the first block at 0:55 or so, the last one just before the end */
    const A=(x,y)=>{const t=T[at_(x,y)];return t<lo?6+49*t/lo:55+(t-lo)/(hi-lo||1)*232},V=BED.V,smooth=(x,y)=>{const u=(x-DB[0])/st-.5,v=(y-DB[1])/st-.5,i=clamp(Math.floor(u),0,w-2),j=clamp(Math.floor(v),0,h-2),f=clamp(u-i,0,1),g=clamp(v-j,0,1),F=k=>{const t=T[k];return t<lo?6+49*t/lo:55+(t-lo)/(hi-lo||1)*232},k=j*w+i;return(F(k)*(1-f)+F(k+1)*f)*(1-g)+(F(k+w)*(1-f)+F(k+w+1)*f)*g};
    for(let y=0,i=0;y<BED.h;y++)for(let x=0;x<BED.w;x++,i++)V[i*4+2]=Math.max(0,smooth(DB[0]+(x+.5)*BED.st,DB[1]+(y+.5)*BED.st)-(BED.L[i]?0:16*Math.exp(-BED.D[i]/5)))/300;chart();
    for(let i=0;i<GW*GH;i++){const[x,y]=cxy(i);doom[i]=(A(x,y)+7)*TS}doomNew=true;const A2=(a+Math.PI*2)%TAU;DD={from:['east','southeast','south','southwest','west','northwest','north','northeast'][Math.round(A2/(Math.PI/4))%8],said:0};DI.sea=`A deadly cold is coming from the ${DD.from}.`},
   frozen(x,y){const i=clamp((x-DB[0])/BED.st|0,0,BED.w-1),j=clamp((y-DB[1])/BED.st|0,0,BED.h-1);return BED.V[(j*BED.w+i)*4+2]*300*TS},
   tick(){for(const v of craft.slice()){if(v.kind!=='boat'||v.st==='sink'||this.frozen(v.x,v.y)+6*TS>evT)continue;const S=Object.assign({},v,{st:'ice',riders:[],v:0,low:true});STUCK.push(S);const n=v.pick.node,over=v.to==='b'&&v.leg&&v.st!=='load'&&v.s>v.leg.len*.5,k=v.riders.length;
     v.riders.forEach((p,i)=>{p.x=v.x;p.y=v.y;p.e=undefined;if(over||v.to==='b'&&v.st==='load'){p.x=v.B[0];p.y=v.B[1];p.bw=null;freed(p,v.kind);p.lw=.3+.16*i}else{p.st='off';p.go=1;p.walks=1;p.path=null;p.n=n;p.bw={P:[],i:0,w:.3+.25*i,end:[NX[n],NY[n]]}}});v.riders=[];v.st='sink';v.w=-1;redo=true;say(k?over?'A ferry is locked in the ice. The people walked the rest of the way.':'A ferry is locked in the ice. The people are walking back.':'A ferry is locked in the ice.',4)}}},
 ufos:{start(){DD=""")
    R("nuke:' from the bomb',","nuke:' from the bomb',freeze:' from the cold',",2)
    open(F,'w').write(s);print('freeze',ny)

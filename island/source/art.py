# one sheet of paper under everything. Ink is flat and see-through; the paper stays put, breaks every edge and is lit from one side.
# Runs after paint.py, on both games.
import re
PAPERJS=r'''
/* the paper: a height field of soft lumps and short fibres. rg = which way it leans (its normal), ba = how far it pushes ink about */
let pT=null;{const n=512,H=new Float32Array(n*n),cell=(c)=>{const g=new Float32Array(c*c);for(let i=0;i<c*c;i++)g[i]=rnd()*2-1;return(x,y)=>{x*=c/n;y*=c/n;const i=x|0,j=y|0;let f=x-i,h=y-j;f=f*f*(3-2*f);h=h*h*(3-2*h);const a=g[j%c*c+i%c],b=g[j%c*c+(i+1)%c],d=g[(j+1)%c*c+i%c],e=g[(j+1)%c*c+(i+1)%c];return a+(b-a)*f+(d-a)*h+(a-b-d+e)*f*h}};
 const l1=cell(34),l2=cell(74),l3=cell(150),dir=cell(9);for(let y=0;y<n;y++)for(let x=0;x<n;x++)H[y*n+x]=l1(x,y)*1.5+l2(x,y)*.95+l3(x,y)*.42;
 for(let k=0;k<5200;k++){const x=rnd()*n,y=rnd()*n,a=(dir(x,y)>0?0:1.57)+(rnd()-.5)*.9,L=7+rnd()*20,h=(rnd()<.5?-1:1)*(.25+rnd()*.5),c=Math.cos(a),s=Math.sin(a);for(let t=0;t<L;t++){const X=x+c*t,Y=y+s*t,w=h*Math.sin(Math.PI*t/L);for(let j=-1;j<=1;j++)for(let i=-1;i<=1;i++)H[((Y+j|0)+n)%n*n+((X+i|0)+n)%n]+=w*(i||j?.3:.7)}}
 const dx=[cell(58),cell(118)],dy=[cell(61),cell(113)],o=new Uint8Array(n*n*4),b=v=>clamp(v*127+128,0,255);
 for(let y=0;y<n;y++)for(let x=0;x<n;x++){const i=y*n+x,k=i*4,X=H[y*n+(x+1)%n]-H[y*n+(x+n-1)%n],Y=H[(y+1)%n*n+x]-H[(y+n-1)%n*n+x];o[k]=b(X*.42);o[k+1]=b(Y*.42);o[k+2]=b(dx[0](x,y)*.62+dx[1](x,y)*.55);o[k+3]=b(dy[0](x,y)*.62+dy[1](x,y)*.55)}
 pT=gl.createTexture();gl.activeTexture(gl.TEXTURE4);gl.bindTexture(gl.TEXTURE_2D,pT);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,n,n,0,gl.RGBA,gl.UNSIGNED_BYTE,o);gl.generateMipmap(gl.TEXTURE_2D);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR);gl.activeTexture(gl.TEXTURE0)}
const pPaper=prog(`in vec2 a;uniform vec2 half_;out vec2 w,v;void main(){v=vec2(a.x,-a.y);w=cam.xy+a*half_;gl_Position=vec4(v,0.,1.);}`,`in vec2 w,v;uniform sampler2D F,S;uniform float amt,push,lit,k0,mixk,blur,dp;void main(){
vec4 p=mix(texture(S,w*k0/384.),texture(S,w*k0/192.+.37),mixk)*2.-1.;p/=sqrt(mixk*mixk+(1.-mixk)*(1.-mixk));
float t=smoothstep(.40,1.05,abs(v.y-.06))*amt;vec2 sz=vec2(textureSize(F,0)),u=v*.5+.5+p.ba*push*(1.-.8*t)*dp*vec2(1.,-1.)/sz;vec3 c;
if(t<.02)c=textureLod(F,u,0.).rgb;else{float r=t*blur*dp,l=max(0.,log2(max(r*.42,1.)));c=textureLod(F,u,l).rgb*1.5;float n=1.5;for(int i=0;i<12;i++){float g=float(i)*2.39996,d=sqrt((float(i)+.5)/12.);c+=textureLod(F,u+vec2(cos(g),sin(g))*d*r/sz,l).rgb;n+=1.;}c/=n;}
float L=dot(p.rg,vec2(-.62,-.78));c*=1.+lit*(1.-.75*t)*L;O=vec4(c,1.);}`,['a']);
let fT=null,fW=0,fH=0;function paper(){const k=clamp((cam.z-1.5)/1.3,0,1),W1=cv.width,H1=cv.height;gl.activeTexture(gl.TEXTURE3);if(!fT||fW!==W1||fH!==H1){if(fT)gl.deleteTexture(fT);fT=gl.createTexture();fW=W1;fH=H1;gl.bindTexture(gl.TEXTURE_2D,fT);gl.texStorage2D(gl.TEXTURE_2D,5,gl.RGB8,W1,H1);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MAG_FILTER,gl.LINEAR);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE)}else gl.bindTexture(gl.TEXTURE_2D,fT);gl.copyTexSubImage2D(gl.TEXTURE_2D,0,0,0,0,0,W1,H1);if(k)gl.generateMipmap(gl.TEXTURE_2D);gl.activeTexture(gl.TEXTURE4);gl.bindTexture(gl.TEXTURE_2D,pT);
 const u=use(pPaper),l=Math.log2(cssu),f=Math.floor(l);gl.uniform1i(u.F,3);gl.uniform1i(u.S,4);gl.uniform4f(u.cam,cam.x+jx,cam.y+jy,1,1);gl.uniform2f(u.half_,cv.width/2/scale,cv.height/2/scale);gl.uniform1f(u.amt,k);gl.uniform1f(u.blur,9);gl.uniform1f(u.dp,dpr());gl.uniform1f(u.push,%PUSH%);gl.uniform1f(u.lit,PLIT);gl.uniform1f(u.k0,2**f);gl.uniform1f(u.mixk,l-f);
 gl.disable(gl.BLEND);gl.bindVertexArray(vFull);gl.drawArrays(gl.TRIANGLE_STRIP,0,4);gl.enable(gl.BLEND);OVER();gl.activeTexture(gl.TEXTURE0)}
const PLIT=.085;
'''
P0='[.945,.897,.80]';P1='[.925,.868,.770]'
def art(f,ny):
    s=open(f).read();assert 'one sheet of paper' not in s and 'function paper()' not in s
    def R(a,b,n=1):
        nonlocal s;assert s.count(a)==n,(f,s.count(a),a[:110]);s=s.replace(a,b)
    def cut(a,b,new,incl=True):
        nonlocal s;assert s.count(a)==1,(f,s.count(a),a[:90]);i=s.index(a);j=s.index(b,i)+(len(b) if incl else 0);s=s[:i]+new+s[j:]
    # ---- the sheet
    cut("\nconst pTilt=prog(","\nfunction draw(){",PAPERJS.replace('%PUSH%','.62+.88*clamp((cam.z-1)/3,0,1)')+"\nfunction draw(){")
    R("  tilt();gl.blendFunc","  paper();gl.blendFunc")
    # ---- flat ink. No blotches, no rims, no boiling edges of its own: a slow hand wobble only
    cut("float rag(vec2 w,float k){","}","float rag(vec2 w,float k){return nz(w*kz/190.).g*.8*k/kz;}")
    cut("vec3 wash(vec3 c,vec2 w,float grain){","(1.+.055*grain);}","vec3 wash(vec3 c,vec2 w,float grain){vec2 r=mat2(.8,.6,-.6,.8)*w;return PAPER*pow(clamp(c/PAPER,.02,1.),vec3(1.+clamp(c.g*1.7-.4,.1,1.)*(.15*nz(w/97.).b+.10*nz(r/41.+.37).b)));}")
    R("const vec3 PAPER=vec3(.945,.897,.800);","const vec3 PAPER=vec3(.925,.868,.770);");R(P0,P1)
    s,n=re.subn(r"PAPER\*\(\.975\+\.095\*h\+\.03\*nz\(q/420\.\)\.b\)","PAPER",s);assert n>=1
    R("vec3 c=C.rgb*(1.+.035*nz(w*kz/75.).b+.05*nz(w*kz/47.).a);","vec3 c=C.rgb;");R("(C.a>.95?1.:1.+.07*nz(w*kz/60.).b)","1.")
    R("*(.75+.6*nz(w/11.).b+.3*nz(w*kz/40.).r)","*(.8+.45*nz(w/17.).b)")
    cut("float r=abs(A.x)/A.z,t=.90","O=vec4(mix(vec3(1.),c,k),1.);return;","O=vec4(mix(vec3(1.),C.rgb,k),1.);return;")
    cut("vec2 q=w*kz;float t=.94","O=vec4(mix(vec3(1.),pow(max(C.rgb,.02),vec3(t)),k),1.);return;","O=vec4(mix(vec3(1.),C.rgb,k),1.);return;")
    cut("vec2 q=w*kz;float m=min(h.x,h.y)*kz;O=vec4(clamp(","0.,1.),k);","O=vec4(C.rgb,k);")
    # an outline instead of a filled shape: alpha 2 and up
    R("float k=ink(d)*C.a;if(mul>.5)","float k=ink(d)*C.a;if(C.a>1.5)k=ink(d)*ink(min(h.x,h.y)*.27-d)*(C.a-2.);if(mul>.5)")
    # dots: solid little lumps, no halo
    cut("float s=ink(d),b=smoothstep(-m*.55","return;","float a=ink(d)*C.a;O=mul>.5?vec4(mix(vec3(1.),C.rgb,a),1.):vec4(C.rgb,a);return;")
    R("+floor(boil*.25)*.0013","");R("+boil*.0017","");R("INK.dot,.97)","INK.dot,.95)")
    # ---- colours
    s,n=re.subn(r"clamp\(\.5\+nz\(t/83\.\)\.b\*\.5\+nz\(w/31\.\+\.6\)\.b\*\.3,0\.,1\.\)","clamp(.5+nz(t/83.).b*.16,0.,1.)",s);assert n==1
    R("vec3 c=vec3(.690,.800,.735);","vec3 c=vec3(.675,.775,.715);")
    R("vec3(.55,.735,.895),vec3(.68,.825,.93)","vec3(.555,.735,.905),vec3(.665,.805,.925)")
    R("smoothstep(-1.,.2,d)*.93","smoothstep(-1.,.2,d)*.80")
    if not ny:
        cut("for(const g of FAR){ribbon(g.o,px(20)","mark();","for(const g of FAR){if(g.or===undefined){let a=0;for(let i=0,o=g.o;i<o.length-1;i++)a+=o[i][0]*o[i+1][1]-o[i+1][0]*o[i][1];g.or=a>0?1:-1}ribbon(g.o,Math.min(px(34),2.3),[.62,.76,.77],-.85*g.or)}mark(3);")
        R("for(const g of FAR)ribbon(g.o,px(2.6),INK.shore,.75);ribbons();","for(const g of FAR)ribbon(g.o,px(1.3),[.60,.72,.70],.6);mark();")
        R("ribbon(b.o,px(5),INK.pool,.55*b.or)","ribbon(b.o,px(6),INK.pool,.5*b.or)")
    else:
        R("ribbon(g.o,px(13),INK.shore,.3);ribbon(g.o,px(7),INK.shore,.3)","ribbon(g.o,px(6),INK.shore,.28)");R("ribbon(g.o,px(1.8),INK.shore,.75)","ribbon(g.o,px(1.5),INK.shore,.5)")
    # the banks are drawn by hand: they wander a little
    R("const lv=flat(FAR)","{const k=%s;for(const g of FAR)g.p=g.p.map(([x,y])=>[x+k*(Math.sin(y*1.13+x*.61)+.7*Math.sin(y*2.41-x*1.7)),y+k*(Math.sin(x*1.21-y*.57)+.7*Math.sin(x*2.3+y*1.9))])}\nconst lv=flat(FAR)"%('.17' if not ny else '.05'))
    # ---- see-through things
    w='3' if not ny else '2.6'
    R("ribbon(eP[e],eh[e]*2+px(%s),INK.shore);ribbon(eP[e],eh[e]*2,INK.deck)"%w,"span(e)")
    R("\nfunction draw(){","""
/* a bridge: a pale wash you can see the water through, and a pen line down each side */
const rail2=[];function span(e){ribbon(eP[e],eh[e]*2,INK.deck,.74);let r=rail2[e];if(!r){r=rail2[e]=[];const P=eP[e];for(const g of[1,-1])r.push(P.map((p,i)=>{const a=P[Math.max(0,i-1)],b=P[Math.min(P.length-1,i+1)],m=hyp(b[0]-a[0],b[1]-a[1])||1;return[p[0]-(b[1]-a[1])/m*eh[e]*g,p[1]+(b[0]-a[0])/m*eh[e]*g]}))}for(const q of r)ribbon(q,px(1.7),INK.shore,.9)}
function draw(){""")
    R("for(const b of blocks)if(b.k%s)sign(b);"%("&&b.k!=='park'" if not ny else ""),"for(const b of blocks)if(b.k%s)sign(b);shapes();"%("&&b.k!=='park'" if not ny else ""))
    R("c.tone<.18?INK.red:INK.car,.95);shapes();","c.tone<.18?INK.red:INK.car,.82);shapes(1);")
    R("each(0);each(1);","each(1);")
    R("const tint=c=>","const TK={};const tint=c=>");i=s.index("\nfunction body(");j=s.index("\n",s.index("else{const t=boil*.92",i));b=s[i:j]
    b=b.replace("INK.boat","tk('boat')").replace("INK.heli","tk('heli')");s=s[:i]+"\nconst tk=k=>TK[k]||(TK[k]=tint(INK[k]));"+b[0:]+s[j:]
    R("v.st==='sink'?clamp(v.w/2,0,1):1);shapes();const S=","v.st==='sink'?clamp(v.w/2,0,1):1);shapes(1);const S=")
    cut("{const q=Z.heli*.5;for(const[k,a]of","}shapes()}","shapes()}")
    R("disc(x,y,s*1.12,INK.light,.95);","disc(x,y,s*1.12,INK.light,.62);")
    # stations: a pen ring with a thin veil inside, so the lines run on underneath
    i=s.index("for(let k=0;k<(n>1?2:1);k++)shape(s.x,s.y,1,0,w/2+r,r,");j=s.index("INK.light);",i)+len("INK.light);")
    s=s[:i]+"shape(s.x,s.y,1,0,w/2+r*.9,r*.9,n>1?1:0,r*.9,INK.light,.6);shape(s.x,s.y,1,0,w/2+r,r,n>1?1:0,r,INK.dot,2.95);"+s[j:]
    # ---- a stroke has to stop and start again somewhere: a round overlap, darker
    R("if(b-a<Z.line*.3)return;","if(b-a<Z.line*.3)return;if(live){if(!l.J){l.J=[];let j=5+3*((l.i*.37)%1);while(j<l.len){l.J.push(j);j+=11+9*((j*.618+l.i*.41)%1)}}for(const j0 of l.J){const j=j0+back*3.1;if(j>a+Z.line&&j<b-Z.line){const o=onTrack(l,j,off,q0);if(inView(o.x,o.y,1))shape(o.x,o.y,1,0,Z.line*.5*(l.thin||1),Z.line*.5*(l.thin||1),0,0,l.mk,1)}}}")
    R("l.mk=l.mk||tint(l.ink);drawLine(l)}mark();","l.mk=l.mk||tint(l.ink);drawLine(l)}mark();shapes(1);")
    # ---- doors on both sides: people leave by the side they are about to walk off on
    cut("function stepOff(t,k,r,st,n){","\n","""function stepOff(t,k,r,st,n){const N=st.node,c=t.cars[1],side=(x,y)=>(x-c.x)*-c.uy+(y-c.y)*c.ux;r.t=null;r.at=null;for(let i=0;i<5;i++){r.st='in';r.e=undefined;r.path=null;stroll(r,N);if(r.st==='walk')break;if(r.st==='wait'){r.at.q--;r.at=null}}
  if(r.st!=='walk'){const D=doorway(t,k,NX[N],NY[N],r);r.st='off';r.go=0;r.n=N;r.bw={P:[D],i:0,w:n*.1,end:[NX[N],NY[N]]};return}
  /* which side does the walk end up on? */
  let q=r.d?eb[r.e]:ea[r.e],g=side(NX[q],NY[q]);for(let i=r.pi;Math.abs(g)<1.1&&r.path&&i<r.path.length&&i<r.pi+6;i++){const e=r.path[i];q=ea[e]===q?eb[e]:ea[e];g=side(NX[q],NY[q])}
  const L=eL[r.e],clear=Z.tW*.5+Z.dot;let s0=Math.min(L*.45,Math.max(1.6,Z.tW*.9)),T1;const spot=d=>{at(r.e,r.d?s0:L-s0,tmp);const w=eh[r.e]*(.7+.25*r.lat)*d;return[tmp.x-tmp.uy*w,tmp.y+tmp.ux*w]};
  /* walk clear of the train on that side before setting off */
  for(let i=0;i<9;i++){const A=spot(1),B=spot(-1),a=side(...A)*Math.sign(g),b=side(...B)*Math.sign(g);if(Math.abs(a-b)>.5)r.side=a>b?1:-1;T1=r.side>0?A:B;if(Math.max(a,b)>=clear||s0>=L*.9)break;s0=Math.min(L*.9,s0+L*.12)}
  let h=side(...T1);if(Math.abs(h)<.4)h=g;const D=doorway(t,k,0,0,r,h<0?-1:1);r.s=s0;r.st='off';r.go=1;r.bw={P:[D],i:0,w:n*.1,end:T1}}
""",False)
    R("goInside(p,p.n,rand(.2,2));continue}","{if(!p.go)goInside(p,p.n,rand(.2,2));else if(evac||!p.path||p.e===undefined){p.st='mill';p.w=0;p.e=undefined}else{p.st='walk';p.fresh=0}}continue}")
    R("{const D=doorway" if False else "p.n=homes[rnd()*homes.length|0].node;p.bw={P:[],i:0,w:.2+.16*n++","p.go=0;p.n=homes[rnd()*homes.length|0].node;p.bw={P:[],i:0,w:.2+.16*n++")
    open(f,'w').write(s);print('art',f)
if __name__=='__main__':
    art('/home/claude/elasticlines/island/index.html',False);art('/home/claude/nyc2/out/index.html',True)

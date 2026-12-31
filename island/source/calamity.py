# the disasters, painted with her brushes. First water lifts what is underneath, then transparent pigment goes over it. Runs last.
import re
CODE=r'''/* ---------- drawing the disasters ---------- */
/* four of the brushes as single touches: 0 wet dab, 1 grainy blot, 2 streaky stroke, 3 broad streaky stroke */
{const t=gl.createTexture();gl.activeTexture(gl.TEXTURE0+10);gl.bindTexture(gl.TEXTURE_2D,t);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,1,1,0,gl.RGBA,gl.UNSIGNED_BYTE,new Uint8Array([120,0,255,255]));gl.activeTexture(gl.TEXTURE0);const i=new Image();i.onload=()=>{try{gl.activeTexture(gl.TEXTURE0+10);gl.bindTexture(gl.TEXTURE_2D,t);gl.pixelStorei(gl.UNPACK_COLORSPACE_CONVERSION_WEBGL,gl.NONE);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,i);gl.generateMipmap(gl.TEXTURE_2D);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR)}catch(e){}gl.activeTexture(gl.TEXTURE0);dirty=true};i.src='%ART%tips.jpg?v=1'}
const pTip=prog(`in vec2 k;in vec4 s;in vec4 h;in vec4 c;out vec2 w,q;flat out vec4 C;flat out float I,V;void main(){C=c;I=floor(h.z);V=fract(h.z);float f=V*4.;if(I>3.5)f=0.;vec2 p=(k*2.-1.);q=p*vec2(mod(floor(f),2.)<.5?1.:-1.,f<2.?1.:-1.);p*=h.xy*1.1;w=s.xy+vec2(s.z*p.x-s.w*p.y,s.w*p.x+s.z*p.y);gl_Position=P(w);}`,`in vec2 w,q;flat in vec4 C;flat in float I,V;uniform sampler2D tips;uniform float mul,wet;void main(){vec2 u=clamp(q*.5+.5+nz(w*kz/150.).rg*.012,.004,.996);vec4 t=texture(tips,vec2((u.x+min(I,3.))/4.,u.y));float m=mix(smoothstep(.25,.75,t.g),smoothstep(.05,1.,texture(tips,vec2((u.x+min(I,3.))/4.,u.y),4.).g),wet),d=t.r;if(t.b>.6){d=.4;m=smoothstep(1.,.86,length(q)+.12*nz(w/6.).r);}
if(I>3.5){float v=q.y*.5+.5,k=V*61.,n=dab(vec2(q.x*.10+V*7.,q.y*.22+V*3.)).r,b=dab(q*.21+V*9.).b,x=q.x-sin(v*4.6+k+boil*.55)*.30*(1.-v)-(V-.5)*.5*(1.-v)*(1.-v),W=1.5*pow(max(v,0.),.95)*sqrt(max(1.-v,0.))+.02,e=W-abs(x)+.16*b*v;m=smoothstep(0.,mix(.07,.22,wet),e)*smoothstep(1.,.72,v);d=clamp(.18+.55*exp(-max(e,0.)/.13)+.42*n+.25*b,0.,1.);}
m*=C.a;O=mul>.5?vec4(mix(vec3(1.),pow(max(C.rgb,.02),vec3(.45+1.35*d)),m),1.):vec4(C.rgb,m*(.62+.38*d));}`,['k','s','h','c']);
const stamp=(x,y,a,hw,hh,tip,c,al=1,sd=0)=>shape(x,y,Math.cos(a),Math.sin(a),hw,hh,tip+.96*(sd-Math.floor(sd)),0,c,al),MULT=()=>gl.blendFunc(gl.DST_COLOR,gl.ZERO);
function stamps(mul,wet=0){if(!sn)return;const u=use(pTip);gl.uniform1i(u.tips,10);gl.uniform1f(u.mul,mul);gl.uniform1f(u.wet,wet);if(mul)MULT();gl.bindBuffer(gl.ARRAY_BUFFER,sB);gl.bufferData(gl.ARRAY_BUFFER,sb.subarray(0,sn),gl.STREAM_DRAW);gl.bindVertexArray(vS);gl.drawArraysInstanced(gl.TRIANGLE_STRIP,0,4,sn/12);sn=0;if(mul)OVER()}
const hsh=(i,k=0)=>{const v=Math.sin(i*127.1+k*311.7)*43758.5453;return v-Math.floor(v)};
const pDoom=DID==='flood'?null:prog(`in vec2 a;uniform vec2 half_;out vec2 w;void main(){gl_Position=whole(a,half_,w);}`,`in vec2 w;uniform highp sampler2D D;uniform float now,kind,lift;uniform vec4 eye;uniform float grown;
float g(vec2 p){vec2 q=(p-vec2(${GX.toFixed(1)},${GY.toFixed(1)}))/${GS.toFixed(2)}-.5,f=fract(q);ivec2 i=ivec2(floor(q));
#define S(a,b) clamp(now-texelFetch(D,clamp(i+ivec2(a,b),ivec2(0),ivec2(${GW-1},${GH-1})),0).r,-6.,30.)
f=f*f*(3.-2.*f);return mix(mix(S(0,0),S(1,0),f.x),mix(S(0,1),S(1,1),f.x),f.y);}
void main(){vec2 r=vec2(nz(w/38.).r,nz(w/38.+.4).g)*2.0+vec2(dab(w/44.).b,dab(w/44.+.37).b)*.8;if(kind>2.5&&kind<3.5)r*=.5;float t=g(w+r);if(t<-5.9)discard;
float G=dab(w/21.).g,B=dab(w/58.).b,M=dab(w/23.+.3).b,R=dab(mat2(.5,.87,-.87,.5)*w/30.).r,A=0.;vec3 L=PAPER,c=vec3(1.);
if(kind<1.5){float k=floor(boil/5.),f=fract(boil/5.);vec2 o=fract(sin(vec2(k,k+7.)*12.99)*437.5),q=fract(sin(vec2(k+1.,k+8.)*12.99)*437.5);float F=mix(dab(w/24.+o).b,dab(w/24.+q).b,f)*1.5,x=t+M*1.8+2.2;
 float wet=smoothstep(0.,1.5,x),heat=1.-smoothstep(7.,13.,t+M*4.+G*1.6),e=exp(-max(x,0.)/1.1);
 vec3 fire=mix(vec3(1.,.83,.30),vec3(.98,.56,.16),smoothstep(-.35,.35,F+(t-4.)*.07));fire=mix(fire,vec3(.86,.26,.13),clamp(e+smoothstep(.35,.8,-F)*.8+smoothstep(5.,10.,t+M*4.)*.7,0.,1.));fire=pow(fire,vec3(.95+.45*G+.6*e+.25*R));
 float rim=exp(-abs(t+M*4.+G*1.6-12.)/1.3);vec3 ash=pow(vec3(.47,.40,.37),vec3(max(.95+.55*G+.62*B+.30*M+.7*rim-.25*smoothstep(14.,30.,t),.2)));
 A=wet*mix(.34,.86,heat);c=mix(vec3(1.),mix(ash,fire,heat),wet);}
else if(kind<2.5)c=tide(w,t+.5,L,A);
else if(kind>3.5){float x=t+M*2.4+G*.25+1.5,on=smoothstep(0.,.8,x),e=exp(-max(x,0.)/1.5);vec2 v=w+r*.6-eye.xy;float an=atan(v.y,v.x),q=length(v)*(1.+.07*sin(an*3.+eye.z)+.05*sin(an*7.+eye.w))/grown*4.+(M*.5+B*.25+G*.05)*min(1.,9./grown+.35);
 /* four rings, red in the middle, each one its own load of paint that dried with a dark rim and bled a little into the next */
 vec3 a=vec3(.93,.30,.17);float z=q;if(q>1.){a=vec3(.99,.60,.20);z=q-1.;}if(q>2.){a=vec3(1.,.88,.30);z=q-2.;}if(q>3.){a=vec3(.66,.84,.32);z=q-3.;}vec3 nx=q<1.?vec3(.99,.60,.20):q<2.?vec3(1.,.88,.30):vec3(.66,.84,.32);float o=min(z,1.),near=q>3.?0.:smoothstep(.80,1.,o);a=mix(a,nx,near*.5);
 float rim=(q>3.?0.:exp(-(1.-o)*grown*.25/.55))+.35*(q<1.?0.:exp(-o*grown*.25/.9));A=on*.50;c=mix(vec3(1.),pow(a,vec3(max(.80+.45*G+.36*M+.8*rim+1.1*e,.25))),on);}
else{float x=t+3.+M*1.2,on=smoothstep(0.,1.3,x)*(1.-.62*smoothstep(18.,29.,t)),e=exp(-max(x,0.)/1.6),y=smoothstep(8.,0.,t);vec3 a=mix(vec3(.60,.51,.44),vec3(.95,.50,.20),y*.75);A=on*.42;c=mix(vec3(1.),pow(a,vec3(max(1.+.75*G+.45*M+.9*e,.2))),on);}
if(lift>.5)O=vec4(L,A);else O=vec4(c,1.);}`,['a']);
let tD=null;function drawDoom(){if(!pDoom||DID==='virus'||DID==='nuke'&&!DD.off)return;gl.activeTexture(gl.TEXTURE2);if(!tD){tD=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,tD);for(const k of[gl.TEXTURE_MIN_FILTER,gl.TEXTURE_MAG_FILTER])gl.texParameteri(gl.TEXTURE_2D,k,gl.NEAREST);for(const k of[gl.TEXTURE_WRAP_S,gl.TEXTURE_WRAP_T])gl.texParameteri(gl.TEXTURE_2D,k,gl.CLAMP_TO_EDGE);doomNew=true}else gl.bindTexture(gl.TEXTURE_2D,tD);if(doomNew){doomNew=false;gl.texImage2D(gl.TEXTURE_2D,0,gl.R32F,GW,GH,0,gl.RED,gl.FLOAT,doom)}gl.activeTexture(gl.TEXTURE0);
  const u=use(pDoom);gl.uniform1i(u.D,2);gl.uniform1f(u.now,evT);gl.uniform1f(u.kind,DID==='fire'?1:DID==='waves'?2:DID==='nuke'?4:3);gl.uniform2f(u.half_,cv.width/2/scale,cv.height/2/scale);gl.uniform4f(u.cam,cam.x+jx,cam.y+jy,1,1);if(DID==='nuke'){const D=DD,R0=(HI-LO)*(BIG?.06:.085);if(!D.far)for(const b of blocks)D.far=Math.max(D.far||0,hyp(b.c[0]-D.x,b.c[1]-D.y));gl.uniform4f(u.eye,D.x,D.y,D.t,D.x);gl.uniform1f(u.grown,R0+(D.far*1.02-R0)*Math.pow(clamp((evT-D.off-2)/(K.time-8-D.off),0,1),1/1.12))}gl.bindVertexArray(vFull);gl.uniform1f(u.lift,1);gl.drawArrays(gl.TRIANGLE_STRIP,0,4);gl.uniform1f(u.lift,0);MULT();gl.drawArrays(gl.TRIANGLE_STRIP,0,4);OVER();if(DID==='fire')flames()}
/* paints: what is left of the paper's own light once the pigment is on it */
const FY=[1,.82,.22],FO=[.99,.55,.12],FR=[.88,.24,.12],WET=[.97,.92,.80],GLOW=[.99,.95,.82],SOOT=[.36,.31,.29];
const SICK=hex('#7CC62B'),KRK=tint(hex('#8A4CA6')),KRK2=tint(hex('#A874BE')),HOT=hex('#E4572E'),AMB=hex('#F0A020'),LEM=hex('#F2D13C');
/* every flame is one touch of a brush: a red one, and a wet yellow one inside it. A new touch a few times a second */
function flames(){const big=[],lo=[];for(let i=0;i<GW*GH;i++){const t=evT-doom[i];if(t<-1.5||t>22)continue;const h=hsh(i);if(h>(t>10?.025:.19))continue;const[x,y]=cxy(i);if(!inView(x,y,6))continue;const f=clamp((t+1.5)/11.5,0,1);if(t>10)lo.push([i,x,y]);else big.push([x+hsh(i,2)-.5,y,(1.8+2.8*hsh(i,1)**2)*(.3+.7*Math.sin(Math.PI*Math.pow(f,.6)))*(.88+.24*hsh(i,((boil+i)/5|0))),hsh(i,3),i])}
  big.sort((a,b)=>a[1]-b[1]);const lay=(k,c,al,m,w)=>{for(const[x,y,z,h,i]of big)stamp(x,y-z*k*.8+(1-k)*z*.15,(h-.5)*.5,z*.62*k,z*k,4,typeof c==='function'?c(i):c,al,hsh(i,4)+(k<.8?.31:0));stamps(m,w)};
  lay(1.06,WET,.55,0,1);lay(1,i=>hsh(i,5)<.4?FR:FO,.95,1,1);lay(.6,WET,.95,0,1);lay(.6,FY,1,1,0);
  for(const[i,x,y]of lo)stamp(x,y,hsh(i,6)*6,.5,.42,1,AMB,.45+.35*hsh(i,(boil/3|0)+i),hsh(i,7));stamps(0,1)}
const ringOf=(x,y,r,n=64)=>{const P=[];for(let i=0;i<=n;i++){const a=i/n*TAU;P.push([x+r*Math.cos(a),y+r*Math.sin(a)])}return P};
/* a burst: wet blooms dropped one inside the other, thin strokes flung out, spatter. k runs 0 to 1 */
function burst(x,y,r,k,sd,n=16,al=1-k*k*k){const q=1-(1-k)**3,R=r*(.5+.8*q),B=(z,c,a,g,w=.9)=>{stamp(x+(hsh(g,sd)-.5)*R*.12,y+(hsh(g,sd+1)-.5)*R*.12,sd*6+g*1.7,R*z,R*z,1,WET,a*w,sd+g*.23);stamps(0,1);if(c){stamp(x+(hsh(g,sd)-.5)*R*.12,y+(hsh(g,sd+1)-.5)*R*.12,sd*6+g*1.7,R*z,R*z,1,c,a,sd+g*.23);stamps(1,1)}};
  for(let i=0;i<n;i++){const a=(i+hsh(i,sd)*1.6)*TAU/n,L=R*(.10+.34*hsh(i,sd+1)**2),d=R*(.92+.5*q*hsh(i,sd+3));stamp(x+Math.cos(a)*d,y+Math.sin(a)*d,a+Math.PI/2,L*.13+R*.012,L,2,i%3?FO:FR,al*.9,hsh(i,sd+2))}stamps(1,1);
  B(1.12,FR,al,1);B(.92,FO,al,2);B(.68,FY,al,3);if(k<.6)B(.42*(1.2-k),0,al,4,1.1);
  for(let i=0;i<n*1.5;i++){const a=hsh(i,sd+4)*TAU,d=R*(1.05+.75*q*hsh(i,sd+5)),z=R*(.012+.04*hsh(i,sd+6)**2);stamp(x+Math.cos(a)*d,y+Math.sin(a)*d,a,z,z,1,i%3?FR:SOOT,al,hsh(i,sd+7))}stamps(1)}
/* sickness soaks out of a building and stains the pavement round it */
function stains(){if(DID!=='virus'||!evac||BIG)return;for(const b of homes){const g=green(b);if(g>1e3||!inView(b.c[0],b.c[1],9))continue;const f=clamp((b.y1-g)/(b.y1-b.y0+.6),0,1),W=(b.x1-b.x0)/2,H=(b.y1-b.y0)/2,s=hsh(b.c[0]*3.1+b.c[1]);stamp(b.c[0]+(s-.5)*W*.5,b.y1-H*f*.9,(s-.5)*.7,W*(.6+.75*f),H*(.35+1.0*f),1,[.78,.91,.48],.25+.4*f,s);if(s>.45)stamp(b.c[0]+(hsh(s,2)-.5)*W*2,b.c[1]+(hsh(s,3)-.5)*H*2,s*20,W*.5*f+.2,W*.45*f+.2,1,[.68,.86,.38],.5*f,s*7)}stamps(1,1)}
function drawDis(){
  if(DID==='kraken'&&evT>=DD.at){const k=DD,B=3.3*SZ,h=Math.atan2(k.uy,k.ux),arms=[],q0=seedL;for(let i=0;i<8;i++){const a=h+(i-3.5)*.78+.12*Math.sin(boil*.21+i),P=[],L=B*(2.6+.35*Math.sin(boil*.13+i*2.1));for(let s=0;s<=16;s++){const f=s/16,b=a+Math.sin(boil*.24+i*1.9-f*4.4)*.55*f;P.push([k.x+Math.cos(b)*L*(.16+.84*f),k.y+Math.sin(b)*L*(.16+.84*f)])}arms.push(P)}
    for(const P of arms){ribbon(P,B*.42,WET,.7);ribbon(P.slice(0,11),B*.64,WET,.7)}ribbons();
    arms.forEach((P,i)=>{seedL=.137*i+.06;ribbon(P,B*.40,KRK);seedL=.211*i+.4;ribbon(P.slice(0,11),B*.60,KRK2,.8)});mark();seedL=q0;
    arms.forEach((P,i)=>{for(let s=5;s<16;s+=2){const z=B*.085*(1.25-s/20);stamp(P[s][0],P[s][1],i+s,z,z,1,WET,.75,hsh(i,s))}});stamps(0);
    /* the head: lift the arms out from under it, then one loaded blot, pale in the middle, and a wet dab for the bulge */
    const hx=k.x-k.ux*B*.25,hy=k.y-k.uy*B*.25,br=1+.03*Math.sin(boil*.3);stamp(hx,hy,h,B*1.32*br,B*1.14,1,WET,.93,.1);stamps(0);stamp(hx,hy,h,B*1.32*br,B*1.14,1,KRK,1,.1);stamp(hx-k.ux*B*.3,hy-k.uy*B*.3,h+2.4,B*.8,B*.74,0,KRK2,.75,.3);for(let i=0;i<7;i++){const a=h+Math.PI+(i-3)*.42,d=B*(.45+.42*hsh(i,3)),z=B*(.07+.09*hsh(i,4));stamp(hx+Math.cos(a)*d,hy+Math.sin(a)*d,i,z,z,1,KRK,.7,hsh(i,5))}stamps(1);
    const ex=k.x+k.ux*B*.42,ey=k.y+k.uy*B*.42;for(const g of[-1,1]){const x=ex-k.uy*B*.40*g,y=ey+k.ux*B*.40*g;stamp(x,y,g,B*.31,B*.29,1,GLOW,1.4,.2+g*.1)}stamps(0);for(const g of[-1,1]){const x=ex-k.uy*B*.40*g,y=ey+k.ux*B*.40*g;stamp(x,y,g,B*.29,B*.27,1,FY,1,.2+g*.1);shape(x+k.ux*.12,y+k.uy*.12,k.ux,k.uy,B*.17,B*.085,0,0,tint(INK.black))}stamps_eye(ex,ey,k,B)}
  if(DID==='meteors')for(const m of DD.M){const sd=hsh(m.x,m.y);if(m.t>0){const f=clamp(1-m.t/6.5,0,1),R=m.r,q0=seedL;stamp(m.x,m.y,sd*6,R*1.1,R*1.1,1,[.93,.50,.46],.45+.55*f,sd);stamps(1);
        seedL=sd;ribbon(ringOf(m.x,m.y,R,44),px(3.4),m.t<2&&boil%4<2?tint(HOT):tint(INK.red),1);seedL=sd+.31;ribbon(ringOf(m.x,m.y,Math.max(.3,R*(1-f)),36),px(2.6),tint(INK.red),.9);mark();seedL=q0;
        if(m.t<1.1){const q=m.t/1.1,x=m.x+q*34,y=m.y-q*46,a=Math.atan2(-46,34)+Math.PI/2,ux=.594,uy=-.804;for(const[d,w,h]of[[8,1.9,8],[4.6,1.7,5]])stamp(x+ux*d,y+uy*d,a,w,h,2,WET,.85,sd);stamps(0);stamp(x+ux*8.4,y+uy*8.4,a,2,8.4,2,FY,1,sd);stamp(x+ux*5,y+uy*5,a,1.8,5.4,3,FO,1,sd+.3);stamp(x+ux*2.4,y+uy*2.4,a,1.6,3,2,FR,1,sd+.6);stamp(x,y,sd*5,1.7,1.6,1,SOOT,1,sd);stamps(1)}}
      else burst(m.x,m.y,m.r*1.15,clamp(-m.t/1.4,0,1),sd,16)}
  if(DID==='nuke'&&DD.off){const D=DD,r=px(13),b=evT-D.off;if(b<3){const f=b/3,G=(HI-LO)*.42;burst(D.x,D.y,G/1.3,f,.37,30)}
    stamp(D.x,D.y,.6,r*1.25,r*1.2,1,WET,1.3,.2);stamps(0);stamp(D.x,D.y,.6,r*1.25,r*1.2,1,FY,1,.2);stamps(1);const K=tint(INK.black);for(let i=0;i<3;i++){const a=i*TAU/3-Math.PI/2;shape(D.x+Math.cos(a)*r*.55,D.y+Math.sin(a)*r*.55,Math.cos(a),Math.sin(a),r*.33,r*.34,3+.13*i,0,K,.92)}disc(D.x,D.y,r*.16,K);shapes(1)}
  if(DID==='ufos'){for(const b of DD.B){const f=b.t/.22,sd=hsh(b.x,b.y);if(f<1.6){const X=b.o.x,Y=b.o.y-6,L=hyp(b.x-X,b.y-Y)/2,a=Math.atan2(b.y-Y,b.x-X)+Math.PI/2,x=(X+b.x)/2,y=(Y+b.y)/2;stamp(x,y,a,.75*SZ,L,2,GLOW,1,sd);stamps(0);stamp(x,y,a,.7*SZ,L,3,FO,1,sd);stamp(x,y,a,.4*SZ,L,2,FR,.8,sd+.3);stamps(1)}if(f>=1)burst(b.x,b.y,b.r*1.15,clamp((b.t-.22)/.58,0,1),sd,11)}
    const HU=tint(hex('#6C8093')),GL=[.55,.90,.84];for(const s of DD.S){const x=s.x,y=s.y-7+.3*Math.sin(boil*.5+s.v),R=5*SZ;stamp(x,y,0,R*1.08,R*.5,1,WET,1.15,.1);stamp(x,y-R*.26,0,R*.52,R*.42,1,GLOW,1.2,.3);stamps(0);stamp(x,y,.04,R*1.08,R*.5,1,HU,1,.1);stamp(x,y+R*.08,Math.PI/2,R*.30,R*1.0,3,HU,.7,.6);stamp(x,y-R*.26,0,R*.5,R*.4,1,GL,1,.3);stamp(x-R*.1,y-R*.3,.3,R*.36,R*.26,0,GL,.8,.8);stamps(1);for(let i=-2;i<=2;i++){const on=(boil>>1)%5===i+2,z=R*(on?.15:.11);stamp(x+i*R*.36,y+R*(.2-.03*i*i),i,z,z,1,on?GLOW:AMB,1.4,i*.17+.5)}stamps(0)}}}
'''
CODE=CODE.replace("shape(x+k.ux*.12,y+k.uy*.12,k.ux,k.uy,B*.17,B*.085,0,0,tint(INK.black))}stamps_eye(ex,ey,k,B)}","}stamps(1);for(const g of[-1,1])shape(ex-k.uy*B*.40*g+k.ux*.12,ey+k.ux*B*.40*g+k.uy*.12,k.ux,k.uy,B*.17,B*.085,0,0,tint(INK.black));shapes(1)}")
TIDE=r'''/* rising water creeps over the paper like ink: four washes, palest in front, each dried with a dark scalloped rim. d is how far behind the front we are, L what the paper is lifted to, A how much */
vec3 tide(vec2 w,float d,out vec3 L,out float A){float G=dab(w/21.).g,B=dab(w/58.).b,M=dab(w/23.+.3).b,N=nz(w/52.).b,e=N*2.6+M*3.2+B*1.6+G*.35;
 float x=d+M*1.6+B*.8+G*.25+.8,on=smoothstep(0.,.45,x);vec3 a=vec3(.68,.90,.87),n=vec3(.44,.77,.79);float z=x,o=6.+e-x;
 if(o<0.){a=n;n=vec3(.33,.62,.75);z=-o;o=15.+e*1.5-x;if(o<0.){a=n;n=vec3(.27,.47,.65);z=-o;o=27.+e*1.8-x;if(o<0.){a=n;z=-o;o=99.;}}}
 a=mix(a,n,.55*smoothstep(1.1,0.,o));float rim=.85*exp(-o/.42)+.30*exp(-z/.9)+.35*exp(-o/2.6);
 float fr=1.0*exp(-max(x,0.)/.55)+.45*exp(-max(x,0.)/2.4);
 L=PAPER;A=on*.46;return mix(vec3(1.),pow(a,vec3(max(.80+(.40*G+.36*M)*mix(1.,.5,smoothstep(8.,30.,x))+.2*B+rim+fr,.22))),on);}
`;
const FS='''
for F,ny in(('/home/claude/elasticlines/island/index.html',0),('/home/claude/nyc2/out/index.html',1)):
    s=open(F).read()
    def R(a,b,n=1):
        global s
        assert s.count(a)==n,(F,a[:70],s.count(a));s=s.replace(a,b)
    i=s.index('/* ---------- drawing the disasters ---------- */');j=s.index('/* the paper: a height field');s=s[:i]+CODE.replace('%ART%','../island/art/' if ny else 'art/')+s[j:]
    R('`;\nconst FS=',TIDE)
    i=s.index('else{float d=front-r;if(d<-1.)discard;');j=s.index("}}`,['a']);",i)
    s=s[:i]+"else{vec3 L;float A;vec3 c2=tide(w,front-"+("Y" if ny else "w.y")+"+dab(w/62.+.2).b*4.5+dab(w/27.+.6).b*2.2+nz(w/24.).g*1.4,L,A);if(A<.003)discard;O=mode<1.5?vec4(L,A):vec4(c2,1.);}"+s[j+1:]
    R('front>-5)sea(1);','front>-5){sea(1);MULT();sea(2);OVER()}')
    if not ny:R("INK.pool,.5*b.or)}mark(3);","INK.pool,.5*b.or)}mark(3);stains();")
    else:
        R("INK.deck)});\n  if(evac)for(const e of crossings)","INK.deck)});stains();\n  if(evac)for(const e of crossings)")
    open(F,'w').write(s)
print('calamities painted')

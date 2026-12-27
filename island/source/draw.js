/* ---------- drawing ---------- */
const gl=cv.getContext('webgl2',{antialias:false,alpha:false,stencil:true,preserveDrawingBuffer:true});
if(!gl){$('load').style.display='none';$('err').style.display='grid';throw Error('no webgl2')}
const NOISE=`uniform sampler2D N;uniform float boil,px,kz;vec4 nz(vec2 p){return texture(N,p)*2.-1.;}
float rag(vec2 w,float k){vec2 q=w*kz,o=vec2(fract(boil*.3719),fract(boil*.7313));return(nz(q/34.+o).r*.55+nz(q/90.+o.yx).g*.75)*k/kz;}
float ink(float d){return smoothstep(-px*.8,px*.8,d);}`;
const FS=`#version 300 es
precision highp float;out vec4 O;`+NOISE,VH=`#version 300 es
precision highp float;uniform vec4 cam;vec4 P(vec2 w){return vec4((w-cam.xy)*cam.zw,0.,1.);}`;
function prog(vs,fs,at){const p=gl.createProgram();for(const[t,s]of[[gl.VERTEX_SHADER,VH+vs],[gl.FRAGMENT_SHADER,FS+fs]]){const h=gl.createShader(t);gl.shaderSource(h,s);gl.compileShader(h);if(!gl.getShaderParameter(h,gl.COMPILE_STATUS))throw Error(gl.getShaderInfoLog(h)+s);gl.attachShader(p,h)}at.forEach((a,i)=>gl.bindAttribLocation(p,i,a));gl.linkProgram(p);if(!gl.getProgramParameter(p,gl.LINK_STATUS))throw Error(gl.getProgramInfoLog(p));const u={};for(let i=0,n=gl.getProgramParameter(p,gl.ACTIVE_UNIFORMS);i<n;i++){const a=gl.getActiveUniform(p,i).name;u[a]=gl.getUniformLocation(p,a)}return{p,u}}
{const n=512,out=new Uint8Array(n*n*4),oct=c=>{const g=new Float32Array(c*c);for(let i=0;i<c*c;i++)g[i]=rnd()*2-1;return(x,y)=>{x*=c/n;y*=c/n;const i=x|0,j=y|0;let f=x-i,h=y-j;f=f*f*(3-2*f);h=h*h*(3-2*h);const a=g[j%c*c+i%c],b=g[j%c*c+(i+1)%c],d=g[(j+1)%c*c+i%c],e=g[(j+1)%c*c+(i+1)%c];return a+(b-a)*f+(d-a)*h+(a-b-d+e)*f*h}};
 const f1=oct(32),f2=oct(64),m1=oct(20),m2=oct(43),c1=oct(5),c2=oct(11),c3=oct(24),p1=oct(256),p2=oct(110),p3=oct(38),ph=new Float32Array(n*n);for(let y=0;y<n;y++)for(let x=0;x<n;x++)ph[y*n+x]=p1(x,y)*.5+p2(x,y)*.9+p3(x,y)*1.1;const b=v=>clamp(v*127+128,0,255);
 for(let y=0;y<n;y++)for(let x=0;x<n;x++){const i=y*n+x,k=i*4;out[k]=b(f1(x,y)*.7+f2(x,y)*.6);out[k+1]=b(m1(x,y)*.7+m2(x,y)*.5);out[k+2]=b((c1(x,y)*.6+c2(x,y)*.45+c3(x,y)*.25)*1.1);out[k+3]=b((ph[i]-ph[((y+n-2)%n)*n+(x+n-2)%n])*.55)}
 gl.bindTexture(gl.TEXTURE_2D,gl.createTexture());gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,n,n,0,gl.RGBA,gl.UNSIGNED_BYTE,out);gl.generateMipmap(gl.TEXTURE_2D);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR)}
/* the sea: calm wash, or black weather rolling down from the north. mode 1 is the flood over the city */
const pSea=prog(`in vec2 a;uniform vec2 half_;out vec2 w;void main(){w=cam.xy+a*half_;gl_Position=vec4(a.x,-a.y,0.,1.);}`,`in vec2 w;uniform float mode,storm,front;void main(){vec2 q=w*kz;float h=nz(q/150.).a*.75+nz(q/47.).a*.35;vec3 c=vec3(.655,.775,.735);
float s=storm*smoothstep(95.,0.,w.y-storm*60.+nz(w/60.).b*22.);c=mix(c,vec3(.22,.34,.37),s*.85);vec2 t=mat2(.8,.6,-.6,.8)*w;c*=(1.+.07*h)*(1.+.11*nz(w/88.).b+.09*nz(t/37.+.3).b+.05*nz(q/70.).g);
float r=w.y+nz(w/40.+boil*.004).g*5.+nz(w/14.+vec2(boil*.013,0.)).r*2.2;
if(mode<.5){float wv=abs(fract((r-boil*.05*(1.+storm*3.))/7.)-.5);float ln=smoothstep(.055,.02,wv-.0)*smoothstep(.05,.35,nz(w/26.+vec2(boil*.002,.3)).g+.25)*smoothstep(46.,8.,w.y);c=mix(c,vec3(.93,.95,.90),ln*(.28+.5*storm));O=vec4(c,1.);}
else{float d=front-r;if(d<-1.)discard;float foam=smoothstep(-1.,-.1,d)*smoothstep(2.6,.4,d+nz(w/5.+boil*.02).r*1.3),in2=smoothstep(7.5,6.6,abs(mod(d+boil*.12,9.)-4.5)+4.)*0.;c=mix(vec3(.20,.36,.40),vec3(.33,.52,.54),clamp(.5+nz(t/83.).b*.5+nz(w/31.+.6).b*.3,0.,1.))*(1.+.05*h);O=vec4(mix(c,vec3(.95,.95,.90),clamp(foam,0.,1.)),smoothstep(-1.,.2,d)*.93);}}`,['a']);
const pLand=prog(`in vec2 a;out vec2 w;void main(){w=a;gl_Position=P(w);}`,`in vec2 w;void main(){vec2 q=w*kz;float h=nz(q/150.).a*.75+nz(q/47.).a*.35;O=vec4(vec3(.915,.862,.762)*(1.+.085*h+.025*nz(q/420.).b),1.);}`,['a']);
/* a block is red while people are inside and drains to blue from the top */
const pBlock=prog(`in vec2 a;in vec4 b;in vec3 d;out vec2 w;flat out vec4 B;flat out vec3 E;void main(){w=a;B=b;E=d;gl_Position=P(w);}`,`in vec2 w;flat in vec4 B;flat in vec3 E;uniform float hot,front;void main(){vec2 q=w*kz;float h=nz(q/150.).a*.75+nz(q/47.).a*.35,cl=nz(q/95.).b*.6+nz(q/30.).g*.3;vec3 blue=mix(vec3(.56,.755,.895),vec3(.70,.845,.94),B.x),c=blue;
if(B.y>.5)c=mix(vec3(.66,.775,.60),vec3(.72,.82,.65),B.x);else{vec3 red=mix(vec3(.80,.27,.25),vec3(.90,.42,.36),B.x);float k=ink(w.y-B.z+rag(w,1.6))*hot;c=mix(c,red,k);float u=ink(distance(w,E.xy)-E.z+rag(w,4.)+nz(q/18.).r*2.5/kz);if(E.z<900.)c=mix(c,mix(vec3(.52,.40,.67),vec3(.64,.52,.77),B.x),u);}c*=1.+.085*cl+.05*h;O=vec4(c,1.);}`,['a','b','d']);
const pShape=prog(`in vec2 k;in vec4 s;in vec4 h;in vec4 c;uniform float px;out vec2 w,p;flat out vec4 H,C;void main(){H=h;C=c;p=(k*2.-1.)*(h.xy*1.12+px*2.);w=s.xy+vec2(s.z*p.x-s.w*p.y,s.w*p.x+s.z*p.y);gl_Position=P(w);}`,`in vec2 w,p;flat in vec4 H,C;
float box(vec2 p,vec2 b,float r){vec2 q=abs(p)-b+r;return r-length(max(q,0.))-min(max(q.x,q.y),0.);}
void main(){vec2 h=H.xy;float d;if(H.z<.5)d=min(h.x,h.y)*(1.-length(p/h));else if(H.z<1.5)d=box(p,h,H.w);else if(H.z<2.5){float f=clamp((p.x-h.x*.3)/(h.x*.7),0.,1.);d=min(h.y*(1.-f*f)-abs(p.y),min(h.x-p.x,p.x+h.x));}else{float f=(p.x+h.x)/(2.*h.x);d=min(mix(h.y*.28,h.y,f)-abs(p.y),min(h.x-p.x,p.x+h.x));}
d+=rag(w,min(.8,min(h.x,h.y)*kz*(H.z<.5?.42:.24)));O=vec4(C.rgb,ink(d)*C.a);}`,['k','s','h','c']);
const pRib=prog(`in vec4 a;in vec4 b;in vec4 c;out vec2 w;flat out vec4 C;out vec4 A;void main(){w=a.xy;A=vec4(a.zw,b.xy);C=c;gl_Position=P(w);}`,`in vec2 w;flat in vec4 C;in vec4 A;uniform float mode;void main(){float e=max(max(-A.y,A.y-A.w),0.);float d=A.z-length(vec2(e,A.x))+rag(w,min(.7,A.z*kz*.32));float k=clamp(ink(d)*C.a*(1.+.07*nz(w*kz/60.).b),0.,1.);vec3 c=C.rgb*(1.+.10*nz(w*kz/75.).b);if(mode>1.5){if(k<.5)discard;}O=mode>.5&&mode<1.5?vec4(mix(vec3(1.),c,k),1.):vec4(c,k);}`,['a','b','c']);
const pVig=prog(`in vec2 a;out vec2 w;void main(){w=a;gl_Position=vec4(a,0.,1.);}`,`in vec2 w;uniform float red,storm;void main(){float r=dot(w*vec2(.62,.66),w*vec2(.62,.66)),v=pow(min(r,1.3),1.5);O=vec4(mix(vec3(1.-.14*v),vec3(1.,.45,.40),clamp(red*(.12+v*.9),0.,1.))*mix(vec3(1.),vec3(.86,.88,.92),storm*.7),1.);}`,['a']);
const buf=(d,t=gl.ARRAY_BUFFER,u=gl.STATIC_DRAW)=>{const b=gl.createBuffer();gl.bindBuffer(t,b);gl.bufferData(t,d,u);return b},vao=f=>{const v=gl.createVertexArray();gl.bindVertexArray(v);f();gl.bindVertexArray(null);return v};
const quad=buf(new Float32Array([0,0,1,0,0,1,1,1])),full=buf(new Float32Array([-1,-1,1,-1,-1,1,1,1]));
const vFull=vao(()=>{gl.bindBuffer(gl.ARRAY_BUFFER,full);gl.enableVertexAttribArray(0);gl.vertexAttribPointer(0,2,gl.FLOAT,false,0,0)});
const flat=G=>{const v=[];for(const g of G)for(const i of g.t)v.push(g.p[i][0],g.p[i][1]);return new Float32Array(v)};
const lv=flat(MAP.land),vLand=vao(()=>{buf(lv);gl.enableVertexAttribArray(0);gl.vertexAttribPointer(0,2,gl.FLOAT,false,0,0)});
const bv=flat(blocks),bd=new Float32Array(bv.length*2),bo=[];{let o=0;for(const b of blocks){bo.push([o,b.t.length]);for(let i=0;i<b.t.length;i++){bd[(o+i)*4]=b.shade;bd[(o+i)*4+1]=b.k==='park'?1:0}o+=b.t.length}}
const dd=new Float32Array(bv.length/2*3);let bB,dB;const vBlk=vao(()=>{buf(bv);gl.enableVertexAttribArray(0);gl.vertexAttribPointer(0,2,gl.FLOAT,false,0,0);bB=buf(bd,gl.ARRAY_BUFFER,gl.DYNAMIC_DRAW);gl.enableVertexAttribArray(1);gl.vertexAttribPointer(1,4,gl.FLOAT,false,0,0);dB=buf(dd,gl.ARRAY_BUFFER,gl.DYNAMIC_DRAW);gl.enableVertexAttribArray(2);gl.vertexAttribPointer(2,3,gl.FLOAT,false,0,0)});
let view=[0,0,0,0],jx=0,jy=0;
function use(P){gl.useProgram(P.p);const u=P.u;if(u.cam)gl.uniform4f(u.cam,cam.x+jx,cam.y+jy,2*scale/cv.width,-2*scale/cv.height);if(u.boil)gl.uniform1f(u.boil,boil);if(u.px)gl.uniform1f(u.px,1/scale);if(u.kz)gl.uniform1f(u.kz,2**Math.round(Math.log2(cssu)));return u}
let sb=new Float32Array(12*9000),sn=0;const sB=gl.createBuffer(),vS=vao(()=>{gl.bindBuffer(gl.ARRAY_BUFFER,quad);gl.enableVertexAttribArray(0);gl.vertexAttribPointer(0,2,gl.FLOAT,false,0,0);gl.bindBuffer(gl.ARRAY_BUFFER,sB);for(let i=0;i<3;i++){gl.enableVertexAttribArray(i+1);gl.vertexAttribPointer(i+1,4,gl.FLOAT,false,48,i*16);gl.vertexAttribDivisor(i+1,1)}});
const inView=(x,y,m)=>x>view[0]-m&&x<view[2]+m&&y>view[1]-m&&y<view[3]+m;
function shape(x,y,ax,ay,hw,hh,kind,r,c,a=1){if(sn+12>sb.length){const n=new Float32Array(sb.length*2);n.set(sb);sb=n}sb[sn++]=x;sb[sn++]=y;sb[sn++]=ax;sb[sn++]=ay;sb[sn++]=hw;sb[sn++]=hh;sb[sn++]=kind;sb[sn++]=r;sb[sn++]=c[0];sb[sn++]=c[1];sb[sn++]=c[2];sb[sn++]=a}
function shapes(){if(!sn)return;use(pShape);gl.bindBuffer(gl.ARRAY_BUFFER,sB);gl.bufferData(gl.ARRAY_BUFFER,sb.subarray(0,sn),gl.STREAM_DRAW);gl.bindVertexArray(vS);gl.drawArraysInstanced(gl.TRIANGLE_STRIP,0,4,sn/12);sn=0}
const disc=(x,y,r,c,a)=>shape(x,y,1,0,r,r,0,0,c,a);
let rb=new Float32Array(12*20000),rn=0;const rB=gl.createBuffer(),vR=vao(()=>{gl.bindBuffer(gl.ARRAY_BUFFER,rB);for(let i=0;i<3;i++){gl.enableVertexAttribArray(i);gl.vertexAttribPointer(i,4,gl.FLOAT,false,48,i*16)}});
function rv(x,y,a,s,h,L,c,al){if(rn+12>rb.length){const n=new Float32Array(rb.length*2);n.set(rb);rb=n}rb[rn++]=x;rb[rn++]=y;rb[rn++]=a;rb[rn++]=s;rb[rn++]=h;rb[rn++]=L;rb[rn++]=0;rb[rn++]=0;rb[rn++]=c[0];rb[rn++]=c[1];rb[rn++]=c[2];rb[rn++]=al}
function ribbon(P,w,c,al=1){const n=P.length;if(n<2)return;const h=w/2,pad=h*1.4+2/scale;let s=0;const S=[0];for(let i=1;i<n;i++)S.push(s+=hyp(P[i][0]-P[i-1][0],P[i][1]-P[i-1][1]));let a=null;
  const put=(x,y,nx,ny,q)=>{const b=[x+nx*pad,y+ny*pad,x-nx*pad,y-ny*pad,q];if(a){rv(a[0],a[1],pad,a[4],h,s,c,al);rv(a[2],a[3],-pad,a[4],h,s,c,al);rv(b[0],b[1],pad,q,h,s,c,al);rv(b[0],b[1],pad,q,h,s,c,al);rv(a[2],a[3],-pad,a[4],h,s,c,al);rv(b[2],b[3],-pad,q,h,s,c,al)}a=b};
  for(let i=0;i<n;i++){const p=P[Math.max(0,i-1)],q=P[Math.min(n-1,i+1)];let tx=q[0]-p[0],ty=q[1]-p[1];const m=hyp(tx,ty)||1;tx/=m;ty/=m;if(!i)put(P[0][0]-tx*pad,P[0][1]-ty*pad,-ty,tx,-pad);put(P[i][0],P[i][1],-ty,tx,S[i]);if(i===n-1)put(P[i][0]+tx*pad,P[i][1]+ty*pad,-ty,tx,s+pad)}}
function soak(first){if(!rn)return;const u=use(pRib);gl.bindBuffer(gl.ARRAY_BUFFER,rB);gl.bufferData(gl.ARRAY_BUFFER,rb.subarray(0,rn),gl.STREAM_DRAW);gl.bindVertexArray(vR);const n=rn/12;rn=0;gl.stencilOp(gl.KEEP,gl.KEEP,gl.KEEP);
  if(!first){gl.stencilFunc(gl.EQUAL,1,1);gl.blendFunc(gl.DST_COLOR,gl.ZERO);gl.uniform1f(u.mode,1);gl.drawArrays(gl.TRIANGLES,0,n)}
  gl.stencilFunc(gl.EQUAL,0,1);OVER();gl.uniform1f(u.mode,0);gl.drawArrays(gl.TRIANGLES,0,n);
  gl.stencilFunc(gl.ALWAYS,1,1);gl.stencilOp(gl.KEEP,gl.KEEP,gl.REPLACE);gl.colorMask(false,false,false,false);gl.uniform1f(u.mode,2);gl.drawArrays(gl.TRIANGLES,0,n);gl.colorMask(true,true,true,true);gl.uniform1f(u.mode,0)}
function ribbons(){if(!rn)return;gl.uniform1f(use(pRib).mode,0);gl.bindBuffer(gl.ARRAY_BUFFER,rB);gl.bufferData(gl.ARRAY_BUFFER,rb.subarray(0,rn),gl.STREAM_DRAW);gl.bindVertexArray(vR);gl.drawArrays(gl.TRIANGLES,0,rn/12);rn=0}
const OVER=()=>gl.blendFunc(gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA);
function dashed(P,w,c,a,on=px(6),off=px(5)){let cur=[],s=0,draw=true;for(let i=0;i<P.length-1;i++){const x0=P[i][0],y0=P[i][1],dx=P[i+1][0]-x0,dy=P[i+1][1]-y0,L=hyp(dx,dy)||1e-6;let d=0;if(draw&&!cur.length)cur.push([x0,y0]);while(d<L){const need=(draw?on:off)-s,st=Math.min(need,L-d);d+=st;s+=st;const p=[x0+dx*d/L,y0+dy*d/L];if(draw)cur.push(p);if(s>=(draw?on:off)-1e-6){s=0;if(draw&&cur.length>1)ribbon(cur,w,c,a);cur=[];draw=!draw;if(draw)cur=[p]}}}if(draw&&cur.length>1)ribbon(cur,w,c,a)}
function drawLine(l){const len=trainLen(),st0=Math.max(.5,px(3)),live=elastic||l.S.some(q=>q.on);for(const back of[0,1]){const off=track(back),cuts=[];
    for(const t of l.trains){const p=tpos(t);if((p.d<0)!==!!back)continue;const a=p.s,b=p.s-p.d*len,m=Z.line*.6+px(1.6);cuts.push([Math.min(a,b)-m,Math.max(a,b)+m])}
    for(const x of l.X)if(x.gap>.01)cuts.push([x.s-x.gap,x.s+x.gap]);cuts.sort((a,b)=>a[0]-b[0]);let s=0;
    const run=(a,b)=>{if(b-a<Z.line*.3)return;let P=[];for(let q=a;;){const o=onTrack(l,q,off,q0);P.push([o.x,o.y]);if(q>=b)break;let st=st0;for(const x of l.X)if(x.live&&Math.abs(x.s-q)<Z.tW*8){st=Math.min(st,Z.tW*.7);break}q=Math.min(b,q+st)}if(P.length>1)ribbon(P,Z.line*(live?1:.62)*(l.thin||1),l.ink,live?1:.8)};
    for(const[a,b]of cuts){if(a>s)run(s,Math.min(a,l.len));s=Math.max(s,b);if(s>=l.len)break}if(s<l.len)run(s,l.len)}}
function drawFence(f){const w=px(3.6),h=Math.max(eh[f.e]*1.15,px(6));at(f.e,f.s,tmp);const{x,y}=tmp,nx=-tmp.uy,ny=tmp.ux,P=[[x-nx*h,y-ny*h],[x+nx*h,y+ny*h]];
  if(f.type==='close'){ribbon(P,w*1.6,INK.black);ribbons();for(const k of[-.6,0,.6])shape(x+nx*h*k,y+ny*h*k,nx,ny,h*.15,w*.34,1,0,INK.light);shapes()}
  else if(f.type==='gate'){const o=gateOpen(f),c=o?INK.open:INK.gate;if(!o)ribbon(P,w,c);ribbons();for(const p of P)disc(p[0],p[1],w*1.05,c);shapes()}
  else{for(let k=-1;k<=1.01;k+=.5)f.type==='nocars'?disc(x+nx*h*k,y+ny*h*k,w*.72,INK.bus):shape(x+nx*h*k,y+ny*h*k,nx,ny,w*.6,w*.6,1,.01,INK.heli);shapes()}}
/* what a block is: a steeple, an H, a flag */
function sign(b){const s=clamp(Math.min(b.x1-b.x0,b.y1-b.y0)*.36,1.35,2.6),[x,y]=b.c,D=(dx,dy,w,h,c,a=1)=>shape(x+dx*s,y+dy*s,1,0,w*s,h*s,1,0,c,a);disc(x,y,s*1.12,INK.light,.95);
  if(b.k==='hospital'){D(-.42,0,.13,.6,INK.red);D(.42,0,.13,.6,INK.red);D(0,0,.4,.12,INK.red)}
  else if(b.k==='church'){D(0,.05,.12,.74,INK.black);D(0,-.22,.44,.12,INK.black)}
  else{D(-.38,.05,.09,.72,INK.black);D(.1,-.34,.46,.27,INK.gate);D(-.38,.72,.3,.08,INK.black)}}
function drawStations(){for(const s of stations){const L=s.L,n=Math.max(1,L.length),r=Z.st*(pull&&pull.snap===s?1.5:1),w=(n-1)*r*.95;for(let k=0;k<(n>1?2:1);k++)shape(s.x,s.y,1,0,w/2+r,r,n>1?1:0,r,INK.black);shape(s.x,s.y,1,0,w/2+r*.76,r*.76,n>1?1:0,r*.76,INK.light);
    if(!L.length)disc(s.x,s.y,r*.3,pull&&pull.snap===s?pull.l.ink:INK.black);L.forEach((q,i)=>{const x=s.x-w/2+i*r*.95,k=r*.42;if(q.on)disc(x,s.y,k,q.l.ink);else for(const g of[1,-1])shape(x,s.y,.707,.707*g,k*1.05,r*.09,1,0,INK.wreck)})}shapes()}
function seat(p,x,y,r){const f=p.bt===undefined?1:clamp((T-p.bt)/.6,0,1);x=p.bx===undefined?x:p.bx+(x-p.bx)*f;y=p.by===undefined?y:p.by+(y-p.by)*f;disc(x,y,r*1.32,INK.black);disc(x,y,r,p.grp?p.grp.ink:INK.light)}
function body(v,x,y,ux,uy,a,full2){const L=Z[v.kind]*v.big/2;if(v.kind==='boat'){shape(x,y,ux,uy,L,L*.46,2,0,INK.boat,a);if(full2)v.riders.forEach((p,k)=>{const f=((k>>1)-1.75)*L*.33,b=(k&1?.19:-.19)*L;seat(p,x+ux*f-uy*b,y+uy*f+ux*b,L*.13)})}
  else{const t=boil*.92;shape(x-ux*L*.78,y-uy*L*.78,ux,uy,L*.5,L*.14,3,0,INK.heli,a);shape(x-ux*L*1.24,y-uy*L*1.24,ux,uy,L*.07,L*.24,1,.01,INK.heli,a);for(const k of[0,Math.PI/2])shape(x,y,Math.cos(t+k),Math.sin(t+k),L*1.08,L*.045,1,.01,INK.black,.8*a);shape(x,y,ux,uy,L*.86,L*.44,0,0,INK.heli,a);if(full2)v.riders.forEach((p,k)=>{const f=(1-k)*L*.5;seat(p,x+ux*f,y+uy*f,L*.2)})}}
let tool=null,drawing=null,sel=null,held=null,pull=null;const fences=[];
function drawRoutes(){for(const v of craft){if(v.st==='sink')continue;const c=INK[v.kind],on=sel===v,S=v.show;if(on)ribbon(S,px(7),INK.light,.75);ribbons();dashed(S,px(on?2.6:1.7),c,on?1:.62,px(7),px(5));ribbons();

    const A=S[0],B=S[S.length-1],r=px(on?7.5:6),big0=v.big;v.big=v.kind==='boat'?2:1.6;const g=held&&held.v===v?held:null;if(v.ghostA||g&&g.part==='a'){const n=S[3];turnTmp(n[0]-A[0],n[1]-A[1]);body(v,A[0],A[1],tmp.a,tmp.b,.5)}if(v.ghostB||g&&g.part==='b'){const n=S[S.length-4];turnTmp(B[0]-n[0],B[1]-n[1]);body(v,B[0],B[1],tmp.a,tmp.b,.5)}shapes();v.big=big0;
    disc(A[0],A[1],r,c);disc(A[0],A[1],r*.66,INK.light);disc(A[0],A[1],r*.32,INK.black);shape(B[0],B[1],.707,.707,r*.86,r*.86,1,r*.1,c);shape(B[0],B[1],.707,.707,r*.4,r*.4,1,r*.05,INK.light);shapes();
    shapes()}}
function turnTmp(x,y){const m=hyp(x,y)||1;tmp.a=x/m;tmp.b=y/m}
const nextInk=()=>{const u=new Set(groups.map(g=>g.c));let k=0;while(k<GCOL.length-1&&u.has(k))k++;return GCOL[k]};
function drawGroups(){for(const g of groups){if(!g.go){ribbon(g.poly,px(g===active?7:5),INK.black,.85);ribbon(g.poly,px(g===active?4:2.6),g.ink);ribbons();continue}let x=0,y=0,n=0;for(const p of people)if(p.grp===g&&(p.st==='walk'||p.st==='stand'||p.st==='wait')){x+=p.x;y+=p.y;n++}const X=g.x,Y=g.y,r=px(8+(boil%6<3?1:0));if(n){dashed([[x/n,y/n],[X,Y]],px(3.4),INK.black,.5,px(7),px(6));dashed([[x/n,y/n],[X,Y]],px(2),g.ink,1,px(7),px(6));ribbons();disc(X,Y,r*1.25,INK.black);disc(X,Y,r,g.ink);disc(X,Y,r*.42,INK.black);shapes()}}}
const DEAD=hex('#E0142C');
function drawPeople(){for(const p of people){if(p.st==='in'||p.st==='fly'||p.st==='ride'||p.st==='gone'||p.st==='swim'||!inView(p.x,p.y,1))continue;const a=p.k0*TAU,r=Z.dot*p.r*(p.kid?.78:1);if(p.grp){disc(p.x,p.y,r*1.3,INK.black);disc(p.x,p.y,r*.98,p.grp.ink)}else if(p.slow){disc(p.x,p.y,r*1.25,INK.black);disc(p.x,p.y,r*.82,INK.light)}else shape(p.x,p.y,Math.cos(a),Math.sin(a),r*1.08,r*.94,0,0,INK.black,.97)}shapes()}
function draw(){sizes();gl.viewport(0,0,cv.width,cv.height);const hw=cv.width/2/scale,hh=cv.height/2/scale,q=shake*shake*px(7);jx=q?Math.sin(boil*2.7)*q:0;jy=q?Math.cos(boil*3.9)*q:0;view=[cam.x-hw,cam.y-hh,cam.x+hw,cam.y+hh];gl.enable(gl.BLEND);gl.disable(gl.DEPTH_TEST);OVER();
  const storm=evac?clamp(evT/40,0,1)*.65+clamp((K.flood+20-left)/60,0,1)*.35:0;
  const sea=m=>{const u=use(pSea);gl.uniform2f(u.half_,hw,hh);gl.uniform2f;gl.uniform1f(u.mode,m);gl.uniform1f(u.storm,storm);gl.uniform1f(u.front,front);gl.uniform4f(u.cam,cam.x+jx,cam.y+jy,1,1);gl.bindVertexArray(vFull);gl.drawArrays(gl.TRIANGLE_STRIP,0,4)};sea(0);
  for(const g of MAP.land)if(!g.o){const n=g.p.length;g.o=g.p.map(p=>p).concat([g.p[0]])}
  for(const g of MAP.land){ribbon(g.o,px(17),INK.shore,.3);ribbon(g.o,px(9),INK.shore,.3)}
  for(const e of crossings)if(ety[e]===4){ribbon(eP[e],eh[e]*2,INK.lane,.22);dashed(eP[e],px(1.6),INK.lane,.8,px(5),px(4));}ribbons();
  use(pLand);gl.bindVertexArray(vLand);gl.drawArrays(gl.TRIANGLES,0,lv.length/2);for(const g of MAP.land)ribbon(g.o,px(2.6),INK.shore,.75);ribbons();
  for(let i=0;i<blocks.length;i++){const b=blocks[i],[o,n]=bo[i];if(b.dl===b.line)continue;b.dl=b.line;for(let k=0;k<n;k++)bd[(o+k)*4+2]=b.line-.3}gl.bindBuffer(gl.ARRAY_BUFFER,bB);gl.bufferSubData(gl.ARRAY_BUFFER,0,bd);
  {let ch=false;for(let i=0;i<blocks.length;i++){const b=blocks[i];if(!b.held&&b.tr<900){b.tr+=1.5;if(b.tr>16)b.tr=1e3}if(b.dt===b.tr)continue;b.dt=b.tr;ch=true;const[o,n]=bo[i];for(let k=0;k<n;k++){dd[(o+k)*3]=b.tx;dd[(o+k)*3+1]=b.ty;dd[(o+k)*3+2]=b.tr}}if(ch){gl.bindBuffer(gl.ARRAY_BUFFER,dB);gl.bufferSubData(gl.ARRAY_BUFFER,0,dd)}}
  {const u=use(pBlock);gl.uniform1f(u.hot,evac?1:0);gl.bindVertexArray(vBlk);gl.drawArrays(gl.TRIANGLES,0,bv.length/2)}
  for(const b of blocks){if(!b.o)b.o=b.p.concat([b.p[0]]);ribbon(b.o,px(1),INK.wall,.55)}
  for(let e=0;e<ne;e++)if(ety[e]===2)ribbon(eP[e],eh[e]*1.25,INK.road,.6);
  if(evac)for(const e of crossings)if(!wet[e]){const jam=flow[e]>1.2,busy=cntP[e]+cntC[e]>2;if(jam||busy)ribbon(eP[e],eh[e]*2+px(jam?9+2*(boil&1):7),jam?INK.red:INK.open,jam?.75:.6)}
  for(const e of crossings)if(ety[e]===3){ribbon(eP[e],eh[e]*2+px(3),INK.shore);ribbon(eP[e],eh[e]*2,INK.deck)}ribbons();
  for(const e of crossings)if(ety[e]===4)for(const n of[ea[e],eb[e]]){at(e,n===ea[e]?.6:eL[e]-.6,tmp);shape(tmp.x,tmp.y,tmp.ux,tmp.uy,px(3),eh[e]*1.25,1,px(2),INK.lane)}
  for(const b of blocks)if(b.k&&b.k!=='park')sign(b);
  for(const c of cars)shape(c.x,c.y,c.ux,c.uy,Z.carL*(c.bus?1.65:1)/2,Z.carW*(c.bus?1.2:1)/2,1,Z.carW*.2,c.st==='wreck'||c.st==='lost'?INK.wreck:c.bus?INK.bus:c.tone>.82?INK.gate:c.tone<.18?INK.red:INK.car,.95);shapes();
  gl.enable(gl.STENCIL_TEST);gl.clearStencil(0);gl.clear(gl.STENCIL_BUFFER_BIT);lines.forEach((l,i)=>{drawLine(l);soak(!i)});gl.disable(gl.STENCIL_TEST);
  drawPeople();for(const[x,y,hot]of trouble)disc(x,y,px(hot?15+3*(boil&1):12),INK.red,hot?.5:.28);shapes();drawStations();
  for(const t of trains)t.cars.forEach((c,k)=>{const a=.055*Math.sin(boil*2.1+k*2.6+t.u);shape(c.x,c.y,c.ux-c.uy*a,c.uy+c.ux*a,Z.tL/2,Z.tW/2,1,Z.tW*.24,t.lost?INK.wreck:t.dark||(t.dark=t.l.ink.map(k=>k*.84)),1)});shapes();
  for(const p of people)if(p.st==='ride'){disc(p.x,p.y,Z.tW*.26,INK.black,1);if(p.grp)disc(p.x,p.y,Z.tW*.2,p.grp.ink,1)};for(const t of trains)for(const[k,g]of[[0,1],[CARS-1,-1]]){const c=t.cars[k],d=g*Z.tL*.38;shape(c.x+c.ux*d,c.y+c.uy*d,c.ux,c.uy,Z.tL*.035,Z.tW*.3,1,0,INK.light)}shapes();
  if(evac)for(const e of crossings)if(!wet[e]&&flow[e]>1.2){at(e,eL[e]*.55,tmp);const u=px(1),y=tmp.y-px(17);disc(tmp.x,y,u*10,INK.red);shape(tmp.x,y-u*2,1,0,u*1.5,u*4,1,u,INK.light);disc(tmp.x,y+u*5,u*1.7,INK.light)}shapes();
  for(const f of fences)drawFence(f);if(evac&&front>-5)sea(1);
  for(const p of people)if(p.st==='swim'){const r=Z.dot*(.6+.4*clamp(p.w/3,0,1));const a=clamp(p.w/2,0,1);disc(p.x,p.y,r*1.55,INK.light,.8*a);disc(p.x,p.y,r*1.15,DEAD,a)}shapes();
  if(drawing&&drawing.length>1){ribbon(drawing,px(4),tool==='close'?INK.black:tool==='nocars'?INK.bus:tool==='nowalk'?INK.heli:tool==='circle'?nextInk():INK.gate,tool==='circle'?.95:.6);ribbons()}
  drawGroups();if(pull&&pull.moved&&!pull.snap){disc(pull.x,pull.y,px(7),INK.black);disc(pull.x,pull.y,px(4.6),pull.l.ink);shapes()}
  drawRoutes();
  for(const v of craft){const L=Z[v.kind]*v.big/2;if(v.kind==='boat'){if(v.v>1)for(const g of[-1,1])ribbon([[v.x-v.ux*L*1.05-v.uy*L*.3*g,v.y-v.uy*L*1.05+v.ux*L*.3*g],[v.x-v.ux*L*1.9-v.uy*L*.7*g,v.y-v.uy*L*1.9+v.ux*L*.7*g]],px(1.3),INK.light,.8);ribbons()}else{disc(v.x+px(3),v.y+px(5),L*.8,INK.car,.16);shapes()}body(v,v.x,v.y,v.ux,v.uy,v.st==='sink'?clamp(v.w/2,0,1):1,true);shapes()}
  gl.blendFunc(gl.DST_COLOR,gl.ZERO);const u=use(pVig);gl.uniform1f(u.red,evac?alarm*(.55+.45*Math.sin(boil*.9)):0);gl.uniform1f(u.storm,storm);gl.bindVertexArray(vFull);gl.drawArrays(gl.TRIANGLE_STRIP,0,4);OVER()}

/* ---------- camera and touch ---------- */
for(const n of['gesturestart','gesturechange','dblclick'])document.addEventListener(n,e=>e.preventDefault(),{passive:false});document.addEventListener('touchmove',e=>{if(!e.target.closest||!e.target.closest('#help'))e.preventDefault()},{passive:false});addEventListener('scroll',()=>scrollTo(0,0));
let sheetX=0,dirty=true;
function setCam(){const s0=Math.max(cv.width/W,cv.height/H);scale=(cv.width/cv.height<W/H?cv.height/H:cv.height/H)*cam.z;if(cv.width/scale*cam.z>W*1.36)scale=cv.width/(W*1.36)*cam.z;cssu=scale/dpr();const hw=cv.width/2/scale,hh=cv.height/2/scale;if(cam.z<1.02){cam.x=W/2;cam.y=H/2}else{cam.x=clamp(cam.x,-20+hw,120-hw);cam.y=clamp(cam.y,hh,Math.max(hh,H-hh+30))}}
function resize(){const d=Math.min(devicePixelRatio||1,3),w=Math.min(innerWidth,Math.round(innerHeight*.62));cv.style.width=w+'px';cv.style.height=innerHeight+'px';cv.style.left=(sheetX=(innerWidth-w)/2)+'px';$('ui').style.cssText=`left:${sheetX}px;width:${w}px`;cv.width=Math.round(w*d);cv.height=Math.round(innerHeight*d);setCam();draw()}
const world=e=>[cam.x+((e.clientX-sheetX)*dpr()-cv.width/2)/scale,cam.y+(e.clientY*dpr()-cv.height/2)/scale];
const touches=new Map();let gest=null,tapStart=null;const P2=e=>({x:(e.clientX-sheetX)*dpr(),y:e.clientY*dpr()});
function grab(){const a=[...touches.values()];if(!a.length){gest=null;return}gest={x:a.reduce((s,p)=>s+p.x,0)/a.length,y:a.reduce((s,p)=>s+p.y,0)/a.length,d:a.length>1?hyp(a[0].x-a[1].x,a[0].y-a[1].y):0,cx:cam.x,cy:cam.y,z:cam.z,s:scale}}
/* what is under the finger: an end of a route, the vehicle, a bend, or the line itself */
function under(x,y){let b=px(22),r=null;for(const v of craft){if(v.st==='sink')continue;const k=sel===v?.7:1;for(const[part,p]of[['a',v.A],['b',v.B]]){const d=hyp(p[0]-x,p[1]-y)*k;if(d<b){b=d;r={v,part}}}}
  let c=px(18);for(const v of craft){if(v.st==='sink')continue;const d=hyp(v.x-x,v.y-y);if(d<c&&d<b*.8){c=d;r={v,part:'craft'}}}
  return r}
function take(h,x,y){held=h;const v=h.v;sel=v;h.x0=x;h.y0=y;h.moved=false;h.save=[v.A,v.B,v.via.map(p=>p.slice())];h.part0=h.part}
function carry(e){const[x,y]=world(e),h=held,v=h.v;if(!h.moved){if(hyp(x-h.x0,y-h.y0)<px(6))return;h.moved=true;if(h.part==='craft')h.part='a';if(h.part==='line'){/* bend here */const t=h.i;let k=0;for(const q of v.via){let b=1e9,bi=0;v.path.forEach((p,i)=>{const d=hyp(p[0]-q[0],p[1]-q[1]);if(d<b){b=d;bi=i}});if(bi<t)k++}if(v.via.length>=3){v.via.splice(Math.min(k,2),1);k=Math.min(k,2)}v.via.splice(k,0,[x,y]);h.part='via';h.i=k}}
  if(h.part==='a')v.A=v.kind==='boat'?nearCoast(0,x,y):[NX[nearNode(x,y)],NY[nearNode(x,y)]];
  else if(h.part==='b')v.B=v.kind==='boat'?nearCoast(1,x,y):landing(x,y);
  else if(h.part==='via')v.via[h.i]=v.kind==='boat'?cxy(nearSea(x,y)):[clamp(x,-14,114),clamp(y,4,200)];
  const now=performance.now();if(!h.t||now-h.t>45){h.t=now;v.path=routeOf(v,[v.A,...v.via,v.B])}dirty=true}
const landing=(x,y)=>{x=clamp(x,-14,114);y=clamp(y,40,190);if(onLand(x,y)>1)return[x,y];let b=1e9,r=[x,y];for(let i=0;i<GW*GH;i+=2)if(ground[i]>1){const[a,d]=cxy(i);if(a<-14||a>114||d>190)continue;const m=(a-x)**2+(d-y)**2;if(m<b){b=m;r=[a,d]}}return r};
function letGo(){const h=held,v=h.v;held=null;if(!h.moved)return;const old=v.pick.node;
  /* a bend pulled back straight goes away */
  if(h.part==='via'){const p=v.via[h.i],R=v.via.slice();R.splice(h.i,1);const q=routeOf(v,[v.A,...R,v.B]);let b=1e9;for(const s of q)b=Math.min(b,hyp(s[0]-p[0],s[1]-p[1]));if(b<1.7)v.via=R}
  lay(v);v.told=0;v.rush=0;if(h.part==='a'&&v.pick.node!==old){v.pick.q=0;for(const p of people)if(p.at&&p.at.board&&!craft.some(c=>c.pick===p.at)){if(p.st==='wait'){const c=craft.find(c=>c.pick.node===p.at.node);if(c){p.at=c.pick;c.pick.q++}else{p.at=null;p.e=undefined;p.st='mill';p.w=rand(0,1.2)}}else p.at=null}}
  redo=true;if(h.part==='a')v.ghostA=1;if(h.part==='b')v.ghostB=1;
  if(v.st==='load'&&(h.part==='a')===(v.to==='a')&&h.part!=='via')send(v,v.riders.length?'b':v.to);else if(v.st==='go')send(v,v.riders.length?'b':v.to);
  const w=v.kind==='boat'?'ferry':'helicopter';say(h.part==='a'?`The ${w} is on its way to the new pickup.`:h.part==='b'?`The ${w} will drop people on the ${v.B[0]<50?'west':'east'} shore.`:`The ${w} has a new route.`,3)}
/* taking hold of a line: at a hooked station you lift that hook, anywhere else you pull a new bend */
function gripLine(x,y){let g=null,b=px(12);for(const l of lines){for(let i=0;i<=EM;i++){if(l.x[i]<2||l.x[i]>98)continue;const d=hyp(l.x[i]-x,l.y[i]-y);if(d<b-.01){b=d;g={l,i}}}}
  let s=null,m=px(12);for(const l of lines)l.knots.forEach((k,i)=>{if(k.st===undefined)return;const d=hyp(k.p[0]-x,k.p[1]-y);if(d<m){m=d;s={l,pin:i}}});if(s)return s;return g&&{l:g.l,at:g.l.knots.filter(k=>k.i<g.i).length}}
function pullTo(x,y){const p=pull,l=p.l;if(!p.moved){p.moved=true;p.was=p.pin!==undefined?l.knots[p.pin].st:undefined;const c=openAt(l,p.at,p.pin),B=[...c.left,...c.span,...c.right];l.knots=B;p.cut=p.main=c;
    /* it may also hook on just past the next stop either way, if that is the shorter road */
    let q=c.left.length-1;while(q>0&&B[q].st===undefined)q--;let r=c.left.length+c.span.length;while(r<B.length-1&&B[r].st===undefined)r++;p.cuts=[c];if(q>0)p.cuts.push(openAt(l,q));if(r<B.length-1)p.cuts.push(openAt(l,r+1))}
  const has=new Set([...p.main.left,...p.main.right].map(k=>k.st));let b=px(19),s=null;for(const o of stations){if(has.has(o.i))continue;const d=hyp(o.x-x,o.y-y);if(d<b){b=d;s=o}}p.snap=s;p.x=s?s.x:x;p.y=s?s.y:y;p.cut=p.main;if(s){let m=1e9;for(const c of p.cuts){const Q=[...c.left,{p:[s.x,s.y]},...c.right];let L=c===p.main?-2:0;for(let i=1;i<Q.length;i++)L+=hyp(Q[i].p[0]-Q[i-1].p[0],Q[i].p[1]-Q[i-1].p[1]);if(L<m){m=L;p.cut=c}}}restring(l,[...p.cut.left,{p:[p.x,p.y]},...p.cut.right],[p.x,p.y]);dirty=true}
function letLine(){const p=pull,l=p.l,c=p.cut;pull=null;if(p.snap){restring(l,[...c.left,{p:[p.snap.x,p.snap.y],st:p.snap.i,gone:c.span},...c.right]);say(`${l.n} line hooked. Its trains stop here now.`,3)}else{restring(l,[...c.left,...c.span,...c.right]);say(p.was!==undefined?`${l.n} line let go of that station.`:'Let go on a station to hook the line there.',3)}redo=true;legend();dirty=true}
/* rubbing out the shelter colour */
let rubbing=null;const covered=(x,y)=>homes.find(b=>b.held&&pip(b.p,x,y));
function rub(x0,y0,x1,y1){const r=px(12),n=Math.ceil(hyp(x1-x0,y1-y0)/px(6))||1;for(let i=0;i<=n;i++){const x=x0+(x1-x0)*i/n,y=y0+(y1-y0)*i/n;for(const b of homes)if(b.held&&x>b.x0-r&&x<b.x1+r&&y>b.y0-r&&y<b.y1+r&&toPoly(b.p,x,y)<r)release(b,x,y)}if(shelter&&!homes.some(b=>b.held)){shelter=false;shelterBtn()}dirty=true}
cv.addEventListener('pointerdown',e=>{cv.setPointerCapture(e.pointerId);const[x,y]=world(e);dirty=true;
  if(elastic&&!tool&&!held&&!rubbing&&!pull&&!touches.size){const h=under(x,y);if(!h||h.part==='line'){const g=gripLine(x,y);if(g){pull={...g,id:e.pointerId,x,y,cx:e.clientX,cy:e.clientY,moved:false,snap:null};return}}}
  if(pull)return;
  if(shelter&&!tool&&!held){if(touches.size)rubbing=null;else if(covered(x,y)||cam.z<1.05&&!under(x,y)){rubbing={x,y,cx:e.clientX,cy:e.clientY,moved:false};touches.set(e.pointerId,P2(e));grab();return}}
  if(tool&&!touches.size){drawing=[[x,y]];tapStart={x:e.clientX,y:e.clientY};touches.set(e.pointerId,P2(e));grab();return}if(drawing)drawing=null;if(held)return;
  if(!touches.size){const h=under(x,y);if(h){h.id=e.pointerId;take(h,x,y);cv.style.cursor='grabbing';return}}
  tapStart=touches.size?null:{x:e.clientX,y:e.clientY};touches.set(e.pointerId,P2(e));grab()});
cv.addEventListener('pointermove',e=>{if(pull){if(pull.id!==e.pointerId)return;if(!pull.moved&&hyp(e.clientX-pull.cx,e.clientY-pull.cy)<7)return;const q=world(e);return pullTo(q[0],q[1])}if(held&&held.id===e.pointerId)return carry(e);if(!touches.size&&e.pointerType==='mouse'&&!tool)cv.style.cursor=under(...world(e))?'grab':'';if(!touches.has(e.pointerId))return;touches.set(e.pointerId,P2(e));
  if(rubbing&&touches.size===1){if(!rubbing.moved&&hyp(e.clientX-rubbing.cx,e.clientY-rubbing.cy)<6)return;const q=world(e);rubbing.moved=true;rub(rubbing.x,rubbing.y,q[0],q[1]);rubbing.x=q[0];rubbing.y=q[1];return}
  if(drawing&&touches.size===1){const q=world(e),l=drawing[drawing.length-1];if((hyp(e.clientX-tapStart.x,e.clientY-tapStart.y)>9||drawing.length>1)&&hyp(q[0]-l[0],q[1]-l[1])>px(4)){drawing.push(q);dirty=true}return}
  if(tapStart&&touches.size===1&&hyp(e.clientX-tapStart.x,e.clientY-tapStart.y)<9)return;if(tapStart){tapStart=null;grab()}
  const g=gest,a=[...touches.values()],x=a.reduce((s,p)=>s+p.x,0)/a.length,y=a.reduce((s,p)=>s+p.y,0)/a.length,z=a.length>1&&g.d?clamp(g.z*hyp(a[0].x-a[1].x,a[0].y-a[1].y)/g.d,1,6):g.z,s1=g.s/g.z*z;cam.z=z;cam.x=g.cx+(g.x-cv.width/2)/g.s-(x-cv.width/2)/s1;cam.y=g.cy+(g.y-cv.height/2)/g.s-(y-cv.height/2)/s1;setCam();zoomed();dirty=true});
for(const n of['pointerup','pointercancel'])cv.addEventListener(n,e=>{if(pull&&pull.id===e.pointerId){if(pull.moved)letLine();else{pull=null;const q=world(e);if(n==='pointerup'){const s=stations.some(s=>hyp(Math.max(0,Math.abs(s.x-q[0])-(s.L.length-1)*Z.st*.47),s.y-q[1])<px(12));if(s||!shelter||!covered(q[0],q[1]))tap(q[0],q[1]);else rub(q[0],q[1],q[0],q[1])}}dirty=true;return}if(held&&held.id===e.pointerId){const h=held;if(h.moved)letGo();else{held=null;if(h.part0==='line'||h.part0==='via'||1){say(h.v.kind==='boat'?'Drag the circle to move its pickup, the diamond to move its drop-off.':'Drag the circle for pickup, the diamond for drop-off.',5)}}cv.style.cursor='';dirty=true;return}
  const only=touches.size===1&&touches.has(e.pointerId);if(n==='pointerup'&&only){const[x,y]=world(e);if(rubbing){if(!rubbing.moved){const s=stations.some(s=>hyp(Math.max(0,Math.abs(s.x-x)-(s.L.length-1)*Z.st*.47),s.y-y)<px(9));if(covered(x,y)&&!s)rub(x,y,x,y);else tap(x,y)}}else if(drawing)tool==='circle'?lasso(drawing,x,y):place(drawing,x,y);else if(tapStart)tap(x,y)}drawing=null;rubbing=null;tapStart=null;touches.delete(e.pointerId);grab();dirty=true});
cv.addEventListener('wheel',e=>{e.preventDefault();const x=(e.clientX-sheetX)*dpr()-cv.width/2,y=e.clientY*dpr()-cv.height/2,s0=scale,z0=cam.z;cam.z=clamp(cam.z*Math.exp(-e.deltaY*.002),1,6);const s1=s0/z0*cam.z;cam.x+=x/s0-x/s1;cam.y+=y/s0-y/s1;setCam();zoomed();dirty=true},{passive:false});

/* ---------- controls ---------- */
let hintT=0;function say(t,s=5){$('hint').textContent=t;$('hint').classList.toggle('on',!!t);hintT=s}
const zoomed=()=>{$('whole').hidden=cam.z<1.05};$('whole').onclick=()=>{cam.z=1;setCam();zoomed();dirty=true};
const TOOLS={close:'Tap a street, a bridge or a tunnel to close it. Drag to close several.',nocars:'Police line: people walk through, cars turn back.',nowalk:'Cars drive through, people find another way.',gate:'Opens for 5 seconds, then shuts for 5.',circle:'Draw a circle around people, then tap where they should go.'};
function pick(t){tool=tool===t?null:t;sel=null;for(const b of document.querySelectorAll('[data-tool]'))b.setAttribute('aria-pressed',b.dataset.tool===tool);cv.style.cursor=tool?'crosshair':'';say(tool?TOOLS[tool]:'',tool?60:0);dirty=true}
for(const b of document.querySelectorAll('[data-tool]'))b.onclick=()=>pick(b.dataset.tool);
function setMode(on,quiet){setElastic(on);for(const b of document.querySelectorAll('[data-mode]'))b.setAttribute('aria-pressed',(b.dataset.mode==='elastic')===on);sel=null;legend();try{localStorage.setItem('evac-island-mode',on?'elastic':'fixed')}catch(e){}if(!quiet)say(on?'Pull any line onto another station and let go. It hooks there.':'The lines stay where they are.',on?7:3);dirty=true}
for(const b of document.querySelectorAll('[data-mode]'))b.onclick=()=>setMode(b.dataset.mode==='elastic');
/* how it ended */
let over=false;function finish(){over=true;lost+=leftIn();showClock();setSpeed(0);const f=n=>(n*K.each).toLocaleString('en-US'),p=Math.round(100*safe/goal0);$('pct').textContent=`You saved ${p}% of the city`;$('rSafe').textContent=f(safe);$('rLost').textContent=f(goal0-safe);$('rAll').textContent=f(goal0);$('bar').style.width=p+'%';$('hint').classList.remove('on');$('result').hidden=false}
$('replay').onclick=()=>location.reload();$('look').onclick=()=>{$('result').hidden=true};
const shelterBtn=()=>{$('shelter').setAttribute('aria-pressed',shelter)};
$('shelter').onclick=()=>{setShelter(!shelter);shelterBtn();if(tool)pick(tool);say(shelter?'Everyone stays home. Rub the purple off a block to let its people go.':'Everyone is free to go.',shelter?7:3);dirty=true};
/* a circle picks people, a tap sends them */
function lasso(P,x,y){let L=0;for(let i=1;i<P.length;i++)L+=hyp(P[i][0]-P[i-1][0],P[i][1]-P[i-1][1]);
  if(P.length>4&&L>px(45)){const n=circle(P);return say(n?`${(n*K.each).toLocaleString('en-US')} people picked. Tap where they should go, or circle more.`:'Nobody is inside that circle.',n?8:3)}
  /* tapping a waiting circle picks it again */
  const g=groups.find(g=>!g.go&&g!==active&&pip(g.poly,x,y));if(g){active=g;dirty=true;return say('Now tap where this crowd should go.',5)}if(!active)return say('Draw a circle around people first.',3);
  /* right on a ferry, a helicopter or a station counts as it. Everywhere else, the crowd goes to the exact spot */
  let kind='spot',node=-1,name='that spot',b=px(13),X=x,Y=y;for(const v of craft){if(v.st==='sink')continue;for(const[a,c]of[v.A,[v.x,v.y]]){const d=hyp(a-x,c-y);if(d<b){b=d;kind='pier';node=v.pick.node;X=NX[node];Y=NY[node];name=v.kind==='boat'?'the ferry':'the helicopter'}}}
  if(node<0){b=px(9);for(const s of stations){const d=hyp(Math.max(0,Math.abs(s.x-x)-(s.L.length-1)*Z.st*.47),s.y-y);if(d<b){b=d;kind='station';node=s.node;X=s.x;Y=s.y;name='the station'}}}
  if(node<0){let e=nearEdge(x,y,px(11),isX);e=e&&onLand(x,y)!==1?e.e:-1;if(e<0&&onLand(x,y)>1){let m=1e9;for(const k of crossings){const d=hyp(NX[eb[k]]-x,NY[eb[k]]-y);if(d<m){m=d;e=k}}}if(e>=0){kind='crossing';node=eb[e];X=NX[node];Y=NY[node];name='the '+en[e].toLowerCase()}}
  if(node<0){if(!onLand(x,y))[X,Y]=nearCoast(0,x,y);node=nearNode(X,Y,i=>adj[i].some(e=>!wet[e]))}const n=sendGroup(active,kind,node,X,Y);dirty=true;say(`${(n*K.each).toLocaleString('en-US')} people are going to ${name}.`,4)}
function relay(){redo=true;shut.fill(0);gateOf.clear();for(const f of fences){if(f.type==='gate')gateOf.set(f.e,f);else shut[f.e]|=FK[f.type]}for(const p of people)if(p.st==='mill')p.w=0;dirty=true}
function fence(type,e){const o=fences.find(f=>f.e===e);if(o){fences.splice(fences.indexOf(o),1);if(o.type===type){relay();return'open'}}fences.push({type,e,s:isX(e)?1.6:eL[e]/2,t0:-T%10});relay();return'done'}
const DONE={close:'closed to everyone',nocars:'closed to cars',nowalk:'closed to walkers',gate:'on a timed gate'},title=e=>isX(e)?'The '+en[e].toLowerCase():'This street';
function place(P,x,y){if(P.length<3){const q=nearEdge(x,y,px(15),isX)||nearEdge(x,y,px(18));if(!q)return say('Tap a street, a bridge or a tunnel.',3);const r=fence(tool,q.e);return say(`${title(q.e)} is ${r==='open'?'open again':'now '+DONE[tool]}.`,3)}
  let n=0;for(let e=0;e<ne;e++){let hit=false;for(let i=1;i<P.length&&!hit;i++)for(let k=0;k<eP[e].length-1&&!hit;k++){const[A,B]=eP[e][k],a=P[i-1],b=P[i],rx=eP[e][k+1][0]-A,ry=eP[e][k+1][1]-B,sx=b[0]-a[0],sy=b[1]-a[1],z=rx*sy-ry*sx;if(!z)continue;const t=((a[0]-A)*sy-(a[1]-B)*sx)/z,w=((a[0]-A)*ry-(a[1]-B)*rx)/z;hit=t>=0&&t<=1&&w>=0&&w<=1}if(hit&&!fences.some(f=>f.e===e)){fence(tool,e);n++}}say(n?`${n} street${n>1?'s':''} now ${DONE[tool]}.`:'That line does not cross a street.',3)}
function tap(x,y){let b=px(17),s=null;for(const o of stations){const w=(o.L.length-1)*Z.st*.95/2,d=hyp(Math.max(0,Math.abs(o.x-x)-w),o.y-y);if(d<b){b=d;s=o}}
  for(const f of fences){at(f.e,f.s,tmp);if(hyp(tmp.x-x,tmp.y-y)<Math.min(b,px(13))){fences.splice(fences.indexOf(f),1);relay();return say(`${title(f.e)} is open again.`,3)}}
  if(s&&!s.L.length)return say('Pull a line here to hook it.',3);if(s){const on=!s.L.some(q=>q.on);for(const q of s.L)q.on=on;redo=true;legend();return say(on?'Trains stop here.':'Trains run straight past here.',3)}if(sel){sel=null;dirty=true}}
/* the legend: one switch per line */
function legend(){let any=false;for(const l of lines){const n=l.S.filter(q=>q.on).length,b=l.btn;any=any||n>0;b.setAttribute('aria-pressed',n>0);b.lastChild.textContent=n===l.S.length&&n&&!elastic?'All stops':n?`${n} stop${n>1?'s':''}`:'No stops'}const a=$('allLines');a.setAttribute('aria-pressed',any);a.textContent=any?'Stop none':'Stop all';dirty=true}
for(const l of lines){const b=document.createElement('button');b.innerHTML=`<svg width="26" height="14" viewBox="0 0 26 14" aria-hidden="true"><path d="M0 4h26M0 10h26" stroke="${l.hex}" stroke-width="2.4"/><rect x="6" y="2" width="14" height="10" rx="2" fill="${l.hex}"/></svg><span></span>`;b.setAttribute('aria-label',l.n+' line');b.onclick=()=>{if(!l.S.length)return say(`Pull the ${l.n.toLowerCase()} line onto a station first.`,3);const on=!l.S.some(q=>q.on);for(const q of l.S)q.on=on;redo=true;legend();say(`${l.n} line: ${on?'all stops.':'no stops.'}`,2.5)};l.btn=b;$('legend').append(b)}
$('allLines').onclick=()=>{const on=!lines.some(l=>l.S.some(q=>q.on));for(const l of lines)for(const q of l.S)q.on=on;redo=true;legend();say(on?'Every line makes all stops.':'No line stops. Now turn on the ones you want.',3.5)};legend();
/* the clock */
let audio=null,last=0,acc=0;const showClock=()=>{const t=Math.ceil(left);$('time').innerHTML=(t/60|0)+':'+String(t%60).padStart(2,'0')+`<small>${(leftIn()*K.each).toLocaleString('en-US')} left</small><i id="mood"><b style="width:${Math.round(100*panic)}%"></b><span>${panic<.3?'Calm':panic<.7?'Uneasy':'Panic'}</span></i>`};
let run=1;function setSpeed(k){if(over&&k)return;speed=k;if(k)run=k;$('pause').setAttribute('aria-pressed',!k);$('pause').setAttribute('aria-label',k?'Pause':'Play');$('pause').innerHTML=k?'<svg width="18" height="18" viewBox="0 0 18 18" fill="currentColor" aria-hidden="true"><path d="M3 2h4v14H3zM11 2h4v14h-4z"/></svg>':'<svg width="18" height="18" viewBox="0 0 18 18" fill="currentColor" aria-hidden="true"><path d="M4 2l12 7-12 7z"/></svg>';for(const b of document.querySelectorAll('[data-speed]'))b.setAttribute('aria-pressed',+b.dataset.speed===run);if(audio)k?audio.resume():audio.suspend()}
$('pause').onclick=()=>setSpeed(speed?0:run);for(const b of document.querySelectorAll('[data-speed]'))b.onclick=()=>setSpeed(+b.dataset.speed);
const help=on=>{$('help').hidden=!on;held2=on};let held2=false;$('how').onclick=()=>help(true);$('go').onclick=()=>{help(false);try{localStorage.setItem('evac-island-help','1')}catch(e){}};
/* siren, then the roar of the crowd and the sea */
function siren(){try{audio=audio||new(window.AudioContext||window.webkitAudioContext)();audio.resume();const t=audio.currentTime,f=audio.createBiquadFilter();f.type='lowpass';f.frequency.value=1500;f.connect(audio.destination);for(const st of[0,15,34,70]){const g=audio.createGain(),v=st?.07:.17;g.gain.setValueAtTime(0,t+st);g.gain.linearRampToValueAtTime(v,t+st+1);g.gain.setValueAtTime(v,t+st+9);g.gain.linearRampToValueAtTime(0,t+st+12);g.connect(f);for(const d of[1,1.189]){const o=audio.createOscillator();o.type='sawtooth';o.frequency.setValueAtTime(170*d,t+st);for(let k=0;k<4;k++){o.frequency.linearRampToValueAtTime(480*d,t+st+k*3+1.5);o.frequency.linearRampToValueAtTime(240*d,t+st+k*3+3)}const a=audio.createGain();a.gain.value=.5;o.connect(a);a.connect(g);o.start(t+st);o.stop(t+st+12.2)}}
  const n=audio.sampleRate*4,B=audio.createBuffer(1,n,audio.sampleRate),d=B.getChannelData(0);let b=0;for(let i=0;i<n;i++){b=.985*b+.05*(Math.random()*2-1);d[i]=b*2.2}const s=audio.createBufferSource(),bp=audio.createBiquadFilter(),g=audio.createGain();s.buffer=B;s.loop=true;bp.type='bandpass';bp.frequency.value=420;bp.Q.value=.6;g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(.16,t+6);g.gain.linearRampToValueAtTime(.34,t+K.time);s.connect(bp);bp.connect(g);g.connect(audio.destination);s.start(t)}catch(e){}}
$('evacuate').onclick=()=>{left=K.time;startEvac();if(tool)pick(tool);setSpeed(1);showClock();$('evacuate').hidden=true;$('mode').hidden=true;$('clock').hidden=false;$('warn').classList.add('on');setTimeout(()=>$('warn').classList.remove('on'),3500);say(shelter?'The sea is coming from the north. Rub off the purple to let people go.':'The sea is coming from the north. Get them to either shore.',8);siren()};
$('again').onclick=()=>location.reload();
addEventListener('keydown',e=>{if(e.key==='Escape'){sel=null;if(tool)pick(tool);dirty=true}if(e.key===' '&&evac&&e.target.tagName!=='BUTTON'){e.preventDefault();setSpeed(speed?0:run)}});
let warned=false;
function advance(dt){if(dt){sizes();const n=Math.max(1,Math.ceil(dt*24-.01));for(let i=0;i<n;i++){step(dt/n);if(evac&&left>0)left=Math.max(0,left-dt/n)}if(evac){showClock();if(!warned&&left<K.flood){warned=true;shake=.7;say('The water is over the north shore.',5)}if(!over&&(!left||!leftIn()))finish();}}boil++;draw()}
fillCity();sizes();for(const t of trains)placeTrain(t);resize();for(let i=0;i<24*12;i++)step(1/24);noodles(.1);addEventListener('resize',resize);draw();$('load').remove();
say('Try the controls while it is calm.',6);{let seen=true;try{seen=!!localStorage.getItem('evac-island-help')}catch(e){}if(!seen&&!new URLSearchParams(location.search).has('film'))help(true)}
{let m=null;try{m=localStorage.getItem('evac-island-mode')}catch(e){}setMode(m==='elastic',true)}
window.G={K,setMode,setElastic,restring,openAt,gripLine,get elastic(){return elastic},get over(){return over},cam,setCam,draw,advance,step,noodles,people,cars,trains,lines,stations,craft,fences,blocks,crossings,tally,sizes,Z,legend,fence,lay,send,nearCoast,shut,gateOf,gateOpen,area,cntP,cntC,dens,eL,eP,ea,eb,NX,NY,en,isX,at,wet,onLand,world,startEvac,relay,setSpeed,homes,groups,setShelter,release,circle,sendGroup,lasso,rub,pip,covered,get shelter(){return shelter},flow,mixed,nearEdge,set redo(v){redo=v},get T(){return T},get front(){return front},get panic(){return panic},get safe(){return safe},get lost(){return lost},get goal0(){return goal0},leftIn,get evac(){return evac},get left(){return left},set left(v){left=v},set sel(v){sel=v},get scale(){return scale},get cssu(){return cssu},get speed(){return speed},get boil(){return boil}};
if(!new URLSearchParams(location.search).has('film'))requestAnimationFrame(function f(now){const real=Math.min(.25,(now-last)/1000);last=now;acc+=real;if(hintT>0&&(hintT-=real)<=0)say('',0);if(noodles(Math.min(.05,real)))dirty=true;if(acc>=1/FPS){acc=Math.min(acc-1/FPS,1/FPS);advance(held2?0:speed/FPS);dirty=false}else if(dirty){draw();dirty=false}requestAnimationFrame(f)});
})().catch(e=>{const l=document.getElementById('load');if(l)l.textContent='The island could not load on this browser.';console.error(e);window.ERR=String(e&&e.stack||e)});

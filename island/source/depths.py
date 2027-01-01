# stepped water on any map: how deep it is everywhere, worked out from the coast alone. Both games
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:90],s.count(a));s=s.replace(a,b)
for F,ny in(('/home/claude/elasticlines/island/index.html',0),('/home/claude/nyc2/out/index.html',1)):
    s=open(F).read()
    R("uniform sampler2D brushes,pools;uniform vec4 pbox;","uniform sampler2D brushes,pools;uniform highp sampler2D deeps;uniform vec4 pbox,dbox;")
    i=s.index("/* water: deeper along the banks");j=s.index("/* rising water creeps")
    s=s[:i]+"""/* water in steps, like a lake chart: each depth is one more wash laid over the last, pale on the shelf and darkest in the holes. Every wash dries with its own soft edge */
vec4 sound(vec2 w){return texture(deeps,(w-dbox.xy)/dbox.zw);}
vec3 water(vec2 w,out float lev){vec4 q=sound(w);float G=dab(w/23.).g,M=dab(w/31.+.3).b,B=dab(w/67.+.6).b,sl=max(q.g,.22),d=q.r+min(sl,1.)*(M*.9+nz(w/46.).b*.7+G*.22+rag(w,2.)*.55);
 float E[8]=float[8](-9.,2.4,5.2,8.8,13.,18.,23.,99.);vec3 C[7]=vec3[7](vec3(.625,.835,.895),vec3(.490,.755,.880),vec3(.395,.670,.835),vec3(.300,.570,.785),vec3(.225,.465,.715),vec3(.170,.370,.625),vec3(.125,.285,.525));
 int i=0;for(int k=1;k<7;k++)if(d>E[k])i=k;lev=float(i);float z=(d-E[i])/sl,o=(E[i+1]-d)/sl;vec3 a=C[i];if(i>0)a=mix(C[i-1],a,smoothstep(0.,.20,z));else z=q.r/sl;
 vec2 u=w+float(i)*vec2(17.3,41.7);float g=dab(u/26.).g,m=dab(u/44.).b,n=dab(u/19.+.4).b;
 /* pigment gathers where a wash stopped, and thins out behind it */
 float rim=(.30*exp(-z/.38)+.22*exp(-z/2.2))*(.75+.5*n)+.10*exp(-o/1.3);if(i==0)rim*=.8;
 return PAPER*pow(clamp(a/PAPER,.02,1.),vec3(max(.86+rim+.20*g+.26*m+.10*n+.10*B,.3)));}
"""+s[j:]
    R("c=mix(c,vec3(.22,.34,.37),s*.85);vec2 t=mat2(.8,.6,-.6,.8)*w;c=water(c,w);","float lev;c=water(w,lev);c=mix(c,c*vec3(.60,.64,.66),s*.85);")
    R("gl.uniform2f(u.deep,...DEEP)}","gl.uniform2f(u.deep,...DEEP)}if(u.deeps){gl.uniform1i(u.deeps,11);gl.uniform4f(u.dbox,...DB)}")
    R("let poolT=null,pooled=0;","""let poolT=null,pooled=0;
/* ---------- how deep the water is ----------
   Works on any coast. The depth spreads out from the shore like a wave, but the ground is steep in some places and a long shelf in others, so the steps bunch up on one side and run wide on the other, and the deepest holes end up off centre */
const DB=[PB[0]-60,PB[1]-60,PB[2]+120,PB[3]+120],BED={};
const hill=(seed)=>{const h=(i,j)=>{let t=Math.imul(i,374761393)^Math.imul(j,668265263)^Math.imul(seed,1274126177);t=Math.imul(t^t>>>13,1274126177);return((t^t>>>16)>>>0)/2147483648-1};return(x,y)=>{const i=Math.floor(x),j=Math.floor(y);let f=x-i,g=y-j;f=f*f*f*(f*(f*6-15)+10);g=g*g*g*(g*(g*6-15)+10);const a=h(i,j),b=h(i+1,j),c=h(i,j+1),d=h(i+1,j+1);return a+(b-a)*f+(c-a)*g+(a-b-c+d)*f*g}};
/* spreads a cost outward from wherever T is 0. C is how fast it climbs there */
function climb(T,C,w,h,st,rounds=2){for(let r=0;r<rounds*4;r++){const X=r&1,Y=r&2;for(let b=0;b<h;b++){const y=Y?h-1-b:b;for(let a=0;a<w;a++){const x=X?w-1-a:a,i=y*w+x,t=T[i];if(!t)continue;const p=Math.min(x?T[i-1]:1e9,x<w-1?T[i+1]:1e9),q=Math.min(y?T[i-w]:1e9,y<h-1?T[i+w]:1e9),k=C[i]*st,m=p<q?p:q;if(m>=t)continue;const e=p-q,n=e>k||e<-k?m+k:(p+q+Math.sqrt(2*k*k-e*e))/2;if(n<t)T[i]=n}}}return T}
function soften(T,w,h,r){const o=new Float32Array(w*h),run=(S,D,n,m,a,b)=>{for(let j=0;j<m;j++){let v=0;const k=j*b;for(let i=-r;i<=r;i++)v+=S[k+Math.min(n-1,Math.max(0,i))*a];for(let i=0;i<n;i++){D[k+i*a]=v/(2*r+1);v+=S[k+Math.min(n-1,i+r+1)*a]-S[k+Math.max(0,i-r)*a]}}};run(T,o,w,h,1,w);run(o,T,h,w,w,1)}
function bathe(land,w,h,st){const n=w*h,seed=[...String(LEVEL.short||LEVEL.name||'x')].reduce((a,c)=>Math.imul(a,31)+c.charCodeAt(0)|0,7),A=hill(seed),B=hill(seed+1),H=hill(seed+2),T=new Float32Array(n),C=new Float32Array(n),K="""+("1" if not ny else "1.25")+""";
 for(let y=0,i=0;y<h;y++)for(let x=0;x<w;x++,i++){const X=x*st*K,Y=y*st*K;T[i]=land[i]?0:1e8;C[i]=K*.92*Math.exp(1.25*A(X/46,Y/46)+.55*B(X/19,Y/19))}
 climb(T,C,w,h,st);const S=T.slice(),r=Math.max(1,Math.round(1.6/K/st));soften(S,w,h,r);soften(S,w,h,r);
 const D=new Float32Array(n);for(let y=0,i=0;y<h;y++)for(let x=0;x<w;x++,i++){if(land[i])continue;const X=x*st*K,Y=y*st*K,f=Math.min(1,T[i]/7),t=T[i]+(S[i]-T[i])*f,q=Math.min(1,t/16);D[i]=Math.max(.02,30*(1-Math.exp(-t/22))+q*q*(5.5*H(X/33+9,Y/33)+2.2*B(X/15+40,Y/15)))}
 return{D,T,w,h,st}}
function seabed(){const st=.5,w=Math.round(DB[2]/st),h=Math.round(DB[3]/st),t=gl.createTexture(),fb=gl.createFramebuffer(),U=gl.TEXTURE0+11;gl.activeTexture(U);gl.bindTexture(gl.TEXTURE_2D,t);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,w,h,0,gl.RGBA,gl.UNSIGNED_BYTE,null);gl.bindFramebuffer(gl.FRAMEBUFFER,fb);gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.COLOR_ATTACHMENT0,gl.TEXTURE_2D,t,0);gl.viewport(0,0,w,h);gl.disable(gl.BLEND);gl.clearColor(0,0,0,0);gl.clear(gl.COLOR_BUFFER_BIT);
 const u=use(pLand);gl.uniform4f(u.cam,DB[0]+DB[2]/2,DB[1]+DB[3]/2,2/DB[2],2/DB[3]);gl.uniform2f(u.tl,0,1);gl.bindVertexArray(vLand);gl.drawArrays(gl.TRIANGLES,0,lv.length/2);const o=new Uint8Array(w*h*4),L=new Uint8Array(w*h);gl.readPixels(0,0,w,h,gl.RGBA,gl.UNSIGNED_BYTE,o);for(let i=0;i<L.length;i++)L[i]=o[i*4+3]>127?1:0;
 gl.bindFramebuffer(gl.FRAMEBUFFER,null);gl.deleteFramebuffer(fb);gl.deleteTexture(t);Object.assign(BED,bathe(L,w,h,st),{L,tex:gl.createTexture()});
 const D=BED.D,V=BED.V=new Float32Array(w*h*4);for(let y=0,i=0;y<h;y++)for(let x=0;x<w;x++,i++){const a=D[x?i-1:i],b=D[x<w-1?i+1:i],c=D[y?i-w:i],e=D[y<h-1?i+w:i];V[i*4]=D[i];V[i*4+1]=Math.hypot(b-a,e-c)/(2*st);V[i*4+2]=1e4}
 chart();gl.viewport(0,0,cv.width,cv.height);gl.enable(gl.BLEND);OVER()}
function chart(){gl.activeTexture(gl.TEXTURE0+11);gl.bindTexture(gl.TEXTURE_2D,BED.tex);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA16F,BED.w,BED.h,0,gl.RGBA,gl.FLOAT,BED.V);for(const k of[gl.TEXTURE_MIN_FILTER,gl.TEXTURE_MAG_FILTER])gl.texParameteri(gl.TEXTURE_2D,k,gl.LINEAR);for(const k of[gl.TEXTURE_WRAP_S,gl.TEXTURE_WRAP_T])gl.texParameteri(gl.TEXTURE_2D,k,gl.CLAMP_TO_EDGE);gl.activeTexture(gl.TEXTURE0)}""")
    R("function draw(){if(!pooled){const t0=performance.now();pools();","function draw(){if(!pooled){const t0=performance.now();seabed();window.BEDMS=performance.now()-t0;pools();")
    if not ny:R("ribbon(g.o,Math.min(px(34),2.3),[.62,.76,.77],-.85*g.or)}mark(3);","}mark(3);")
    open(F,'w').write(s);print('depths',ny)
